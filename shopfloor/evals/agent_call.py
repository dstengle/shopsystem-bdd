"""The `claude` call of an attempt, wrapped: what stands for `subprocess` in the arm's graph (`Calls`), and what the
agents of an evaluation spent (`Ledger`).

The graph writes its own call (its prompt, its grants, its model); the wrapper adds a session id chosen before the
agent starts, so that its transcript is always found, the agent's budget, the folders it may not read and its effort,
runs it in a process group of its own and keeps what it printed whole.

Each agent started is a file of the ledger, `spending/<session>.json`, written before it starts, its cost once it
ends. A run that is killed leaves a file with no cost: the next one ends that agent if it still runs and takes its
cost from its transcript (`Ledger.settle`). A cost nobody can tell (no transcript, or a model with no price) is
counted as the agent's whole budget, so that the spend is never told too low."""
import contextlib
import dataclasses
import json
import os
import re
import shutil
import signal
import subprocess
import tempfile
import threading
import time
import uuid
from pathlib import Path

import prepare

# isort: split
# the plugin's, whose scripts prepare puts on the path
import measure_batch_read
import measure_cost
from plumbing.transcripts import Refused, store_dir

BUDGET, TIMEOUT, UNREAD = "budget reached", "timed out", "no readable reply"
GRACE = 10     # seconds an agent told to stop is given before it is killed
PROVIDER = re.compile(r"overloaded|rate.?limit|usage limit|hit your (\w+ )?limit|/login|invalid api key|oauth|authenticat|"
                      r"credit balance|api error: (5\d\d|429|40[138]|connection)|connection error|unable to connect|"
                      r"econn|enotfound|etimedout|eai_again|fetch failed|socket hang up", re.IGNORECASE)


class Stopped(Exception):
    """The evaluation was told to stop: what runs is ended and nothing of it is kept as an attempt's end."""


def written(path, data):
    """`data` as JSON at `path`, by rename: there whole or not at all."""
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    part.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    part.rename(path)


def lines_of(session):
    """{name: whole JSON lines} of the transcripts of `session` and its subagents; a last line cut short by a kill is
    left out."""
    top = store_dir() / "projects"
    found = {}
    for path in [*top.glob("*/%s.jsonl" % session), *top.glob("*/%s/**/*.jsonl" % session)]:
        rows = []
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            with contextlib.suppress(ValueError):
                if isinstance(json.loads(line), dict):
                    rows.append(line)
        found["%d.jsonl" % len(found)] = rows
    return found


def measured(session):
    """What the transcript of `session` says: {requests, output_tokens, new_input_tokens, cache_read_tokens, cost}, the
    cost None when a request's model has no price; None when there is no transcript of a known shape."""
    with tempfile.TemporaryDirectory() as folder:
        for name, rows in lines_of(session).items():
            (Path(folder) / name).write_text("\n".join(rows), encoding="utf-8")
        try:
            requests = measure_batch_read.requests_of(folder)
        except Refused:
            return None
    if not requests:
        return None
    costs = [measure_cost.cost(r, measure_cost.PRICES) for r in requests]
    return {"requests": len(requests), **{k: sum(getattr(r, k) for r in requests) for k in measure_cost.KINDS},
            "cost": None if None in costs else sum(costs)}


def reached(session, denied, own):
    """Each tool call of `session` that names a denied folder or another attempt's, as `<tool>: <the folder>`."""
    home, named = str(Path.home()), [str(d) for d in denied]
    named += [short + d[len(home):] for d in named if d.startswith(home + os.sep) for short in ("~", "$HOME")]
    outside = re.compile("|".join([re.escape(d) + r"(?![\w.-])" for d in named]
                                  + [prepare.PREFIX + r"(?!%s)\w+" % re.escape(own[len(prepare.PREFIX):])]))
    found = []
    for row in (json.loads(x) for rows in lines_of(session).values() for x in rows):
        content = (row.get("message") or {}).get("content") if isinstance(row.get("message"), dict) else None
        for block in content if isinstance(content, list) else []:
            if isinstance(block, dict) and block.get("type") == "tool_use":
                found += ["%s: %s" % (block.get("name"), m) for m in
                          outside.findall(json.dumps(block.get("input"), ensure_ascii=False))]
    return sorted(set(found))


class Ledger:
    """What every agent of an evaluation spent, a file each under `folder`."""

    def __init__(self, folder):
        self.folder, self.lock = folder, threading.Lock()
        self.rows = {p.stem: json.loads(p.read_text()) for p in sorted(folder.glob("*.json"))}

    def keep(self, session, **said):
        with self.lock:
            self.rows[session] = {**self.rows.get(session, {}), **said}
            written(self.folder / ("%s.json" % session), self.rows[session])

    def settle(self, ended):
        """What a killed run left of each attempt that is not among the `ended`: its agent killed if it still runs, its
        folder deleted, its cost told."""
        for session, row in list(self.rows.items()):
            if row["attempt"] in ended:
                continue
            if row.get("cost") is None:
                for pid in _running(session):
                    _killed(pid, signal.SIGKILL)
                self.keep(session, interrupted=True, cost=told(session, row["budget"]))
            folder = Path(row["folder"])
            if folder.name.startswith(prepare.PREFIX):
                shutil.rmtree(folder, ignore_errors=True)

    def spent(self):
        """The dollars of every agent that has ended."""
        with self.lock:
            return sum(row.get("cost") or 0.0 for row in self.rows.values())

    def tries(self, ident):
        """How many of the attempt's agents ended because the provider failed."""
        with self.lock:
            return sum(1 for r in self.rows.values() if r["attempt"] == ident and r.get("provider"))


def told(session, budget):
    """The cost of an agent with no final result: its transcript's, else its whole budget."""
    cost = (measured(session) or {}).get("cost")
    return budget if cost is None else cost


def _running(session):
    """The process ids of the agent started with the session id `session`, each the leader of its own group."""
    done = subprocess.run(["ps", "-ww", "-eo", "pid=,args="], capture_output=True, text=True)
    return [int(x.split(None, 1)[0]) for x in done.stdout.splitlines() if "--session-id %s" % session in x]


def _killed(pid, sign):
    with contextlib.suppress(ProcessLookupError, PermissionError):
        os.killpg(pid, sign)


LIVE, STOP, GUARD = set(), threading.Event(), threading.Lock()


def stop():
    """Every running agent ended, and none started any more."""
    with GUARD:
        STOP.set()
        live = list(LIVE)
    for process in live:
        _killed(process.pid, signal.SIGKILL)


def _event(line):
    """The event a line that `claude` printed holds, None for a line that is none."""
    with contextlib.suppress(ValueError):
        said = json.loads(line)
        return said if isinstance(said, dict) else None
    return None


@dataclasses.dataclass
class Call:
    """One `claude` run: its session, when it started, what it printed, how it ended."""
    session: str
    budget: float
    began: float
    seconds: float = 0.0
    out: str = ""
    err: str = ""
    late: bool = False

    @property
    def final(self):
        """The final result it printed, the last of the events it printed or, of an older version of the graph, the one
        object; {} when it printed none."""
        found = [e for e in map(_event, self.out.split("\n")) if e and e.get("type") == "result"]
        return found[-1] if found else {}

    @property
    def cost(self):
        """Its dollars: the final result's, else its transcript's, else its whole budget."""
        said = self.final.get("total_cost_usd")
        return float(said) if isinstance(said, (int, float)) else told(self.session, self.budget)

    def broke(self):
        """Why it has no reply to judge: the provider failed (`provider`), or its budget or its time was reached, or
        it printed no final result; None when it replied."""
        final = self.final
        if self.late:
            return TIMEOUT
        if final and final.get("is_error") is not True:
            return None
        if "max_budget" in str(final.get("subtype")):
            return BUDGET
        status = final.get("api_error_status")
        failed = isinstance(status, int) and (status >= 500 or status in (401, 403, 408, 429))
        # with no final result, what it printed beside its events: an event holds the agent's words and what its tools gave
        said = str(final.get("result") or "") if final else "\n".join(
            [self.err, *(x for x in self.out.split("\n") if _event(x) is None)])
        return "provider" if failed or PROVIDER.search(said) else UNREAD

    def figures(self):
        """What an attempt's file says of it; a figure only a transcript tells is None without one."""
        said = measured(self.session) or {}
        return {"session": self.session, "seconds": round(self.seconds, 3), "cost": self.cost,
                **{k: said.get(k) for k in ("requests", *measure_cost.KINDS)},
                "denials": len(self.final.get("permission_denials") or [])}


class Calls:
    """What stands for `subprocess` in an attempt's graph: a script command runs in the attempt's environment, the
    agent's `claude` is wrapped (`Agent`), its last call kept (`last`)."""

    def __init__(self, ledger, attempt, place, effort=None):
        self.ledger, self.attempt, self.place, self.effort = ledger, attempt, place, effort
        self.last = None

    def __getattr__(self, name):
        return getattr(subprocess, name)

    def run(self, args, **more):
        return subprocess.run(args, **{**more, "env": prepare.environment(self.place.env, more.get("env"))})

    def Popen(self, args, **more):
        given = "--session-id" in args     # a graph's run gives its agent one
        session = args[args.index("--session-id") + 1] if given else str(uuid.uuid4())
        budget = self.attempt.task.budget
        args = [*args, *([] if given else ["--session-id", session]), "--max-budget-usd", "%.2f" % budget,
                *(["--effort", self.effort] if self.effort and "--effort" not in args else []),
                "--disallowedTools", *("Read(/%s/**)" % d for d in self.attempt.denied)]
        more["env"] = prepare.environment(self.place.env, more.get("env"))
        self.last = Call(session, budget, time.monotonic())
        with GUARD:
            if STOP.is_set():
                raise Stopped
            self.ledger.keep(session, attempt=self.attempt.ident, budget=budget, folder=str(self.place.folder),
                             cost=None)
            try:
                process = Agent(args, start_new_session=True, **more)
            except OSError:     # no agent started, so nothing was spent
                self.ledger.keep(session, cost=0.0)
                raise
            process.call, process.ledger = self.last, self.ledger
            LIVE.add(process)
        return process


class Agent(subprocess.Popen):
    """An agent's process: what it printed and its cost are kept once it ends, and telling it to stop ends its whole
    process group."""
    call = ledger = None

    def communicate(self, *args, **more):
        try:
            out, err = super().communicate(*args, **more)
        except subprocess.TimeoutExpired:
            self.call.late = True
            raise
        LIVE.discard(self)
        self.call.out, self.call.err = out or "", err or ""
        self.call.seconds = time.monotonic() - self.call.began
        self.ledger.keep(self.call.session, cost=self.call.cost, provider=self.call.broke() == "provider")
        if STOP.is_set():
            raise Stopped
        return out, err

    def terminate(self):
        _killed(self.pid, signal.SIGTERM)
        try:
            self.wait(GRACE)
        except subprocess.TimeoutExpired:
            _killed(self.pid, signal.SIGKILL)

"""One attempt of the unit `graph`: the arm's whole compiled program, batches.run's, run over a standard batch of the
sample product from its entry to its end, then judged. A version of the graph is a git commit, the arm's `plugin`
(prepare's `arm` compiles its program); a node's agent, agent model and effort are the evaluation's where it sets them.

`run` and `reserved` are what run.py calls of every unit (attempt_node says the ends). A standard batch is a task whose
folder holds, beside `item.md`, its other items, each in a file of its id (`i4.md`), all ready: the shop opens one batch
of them. `budget` of its task.toml is the dollars one agent may spend, the attempt being counted at AGENTS times that
and no agent started past it (`Agents`); `timeout` the seconds the whole run may take.

Its hidden check is attempt_node's, run once the program has ended, with these in its environment:

- SHOP_EVAL_WORKTREE: the worktree of the batch's branch, every delivered item gathered there;
- SHOP_EVAL_BASE: the commit the branch left `main` at;
- SHOP_EVAL_REPLY: a JSON file of the run's `outcome` and `reason`, and the `question` its agents asked;
- SHOP_EVAL_ITEMS: {item: {"status", "question"}} as JSON, the question the one an agent asked of it, else null.

The attempt is `broken` where the run has no end to judge: its time or its dollars were reached, the program stopped,
or it was refused with no question asked. An agent whose reply the program got over is no such end: what is judged is
the graph. Its time is the whole run's, the shop's own steps included; `agents` tells each agent's."""
import contextlib
import dataclasses
import json
import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path

import agent_call
import attempt_node
import prepare

# isort: split
# the plugin's, whose scripts prepare puts on the path
import graph_library
from plumbing import layout

AGENTS = 4     # the agents' budgets an attempt is counted at
LEAST = 0.01   # dollars: an agent that could be given less is not started
STEPS = 500    # the most steps a run takes, as the program's main has it
FINISH, REVIEW = "batches.finish", "reviews.review"
REPAIRS = ("implementers.repair", "implementers.correct", "implementers.look at")


class Halted(Exception):
    """The run is ended before the program's own end: its time, its dollars or the provider (`why`)."""

    def __init__(self, why):
        super().__init__(why)
        self.why = why


def reserved(task):
    """The dollars the attempt is counted at while it runs."""
    return AGENTS * task.budget


def run(attempt, ledger, folder):
    if not graph_library.installed():
        raise prepare.Refused("a whole graph runs on %s: python3 -m pip install %s==%s" % (
            graph_library.NAME, graph_library.NAME, graph_library.VERSION))
    with opened(attempt) as (place, items):
        program = prepare.program(attempt, place)
        agents = Agents(ledger, attempt, place)
        agents.wired(program)
        began = time.monotonic()
        state = ended(program, {"batch": place.batch})
        seconds = round(time.monotonic() - began, 3)
        kept(folder, attempt, place, agents, state)
        end = judged(attempt, place, items, agents, state)
        return {**agents.figures(), "seconds": seconds, **end,
                **({"folder": str(place.folder)} if attempt.keep else {})}


@contextlib.contextmanager
def opened(attempt):
    """(the attempt's Place, the ids of its items), one batch of every item of the task open: prepare opens it from a
    home of the attempt's own, whose sample already holds the items beside `item.md` and which is gone once it is open."""
    given = attempt.home / "tasks" / attempt.task.name
    others = sorted(p for p in given.glob("*.md") if p.name != "item.md")
    first = re.search(r"(?m)^id: \S*/([a-z]+\d+)$", (given / "item.md").read_text(encoding="utf-8"))
    items = [first.group(1), *(p.stem for p in others)]
    with contextlib.ExitStack() as held:
        # its task.toml tells the task's grade and whether a question is due: the home is deleted before any agent starts,
        # and is named as an attempt's folder is, which agent_call.reached finds in the calls of the attempts beside it
        with tempfile.TemporaryDirectory(prefix=prepare.PREFIX) as made:
            home = Path(made)
            shutil.copytree(attempt.home / "sample", home / "sample")
            shutil.copytree(given, home / "tasks" / attempt.task.name)
            backlog = layout.located(home / "sample").backlog
            backlog.mkdir(parents=True, exist_ok=True)
            for path in others:
                shutil.copy(path, backlog / path.name)
            place = held.enter_context(prepare.opened(dataclasses.replace(attempt, home=home)))
        out = [i for i in items if item(place, i)["status"] != "in-batch"]
        if out:
            raise prepare.Fault("the batch of the task %s leaves out %s" % (attempt.task.name, ", ".join(out)))
        yield place, items


def item(place, name):
    """The item `name` as the attempt's shop shows it."""
    said = prepare.shop(place, "work", "show", name)
    held = (said.get("content") or {}).get("item")
    if not held:
        raise prepare.Fault("the item %s is not shown: %s" % (name, said.get("errors")))
    return held


class Agents:
    """What stands for `subprocess` in the attempt's program. Each agent is an agent_call.Calls' of its own, as several
    run at once, with its node's effort and the budget that is left; nothing is started once the run is halted."""

    def __init__(self, ledger, attempt, place):
        self.ledger, self.attempt, self.place = ledger, attempt, place
        self.until = time.monotonic() + attempt.task.timeout
        self.held, self.lock, self.node = [], threading.Lock(), threading.local()     # held: [(operation, its Call)]

    def __getattr__(self, name):
        return getattr(subprocess, name)

    def wired(self, program):
        """The program given this in `subprocess`'s place, the arm's settings over its nodes and the time left to each
        agent. A prompt is written in the thread that then starts its agent, so it tells whose the next one is."""
        nodes = self.attempt.arm.nodes
        if hasattr(program, "chosen"):
            chosen = program.chosen
            program.chosen = lambda node: {**chosen(node), **attempt_node.given(nodes.get(node["operation"], {}))}
        else:     # a version that compiles its models in
            for node in program.PROGRAM["nodes"]:
                said = nodes.get(node["operation"], {})
                if said.get("model"):
                    node["model"] = said["model"]
                if said.get("agent"):
                    node["invokes"] = {**node["invokes"], "plugin agent": said["agent"]}
        prompt, run_agent = program.prompt, program.run_agent

        def prompted(node, *more):
            self.node.operation = node["operation"]
            return prompt(node, *more)

        def timed(*words, **more):
            return run_agent(*words, **{**more, "timeout": self.left()})
        program.subprocess, program.prompt, program.run_agent = self, prompted, timed

    def left(self):
        return max(0.0, self.until - time.monotonic())

    def spent(self):
        """The dollars of the run's agents, one that still runs at its whole budget."""
        costs = [(self.ledger.rows[c.session].get("cost"), c.budget) for _, c in self.held]
        return sum(budget if cost is None else cost for cost, budget in costs)

    def failed(self):
        """The sessions of the run's agents the provider failed."""
        return [c.session for _, c in self.held if self.ledger.rows[c.session].get("provider")]

    def going(self):
        """Raised where the run is to go no further."""
        if agent_call.STOP.is_set():
            raise agent_call.Stopped
        if self.failed():
            raise Halted(attempt_node.PROVIDER)
        if not self.left():
            raise Halted(agent_call.TIMEOUT)

    def run(self, args, **more):
        self.going()
        env = prepare.environment(self.place.env, more.get("env"))
        try:
            return subprocess.run(args, **{**more, "env": env, "timeout": self.left()})
        except subprocess.TimeoutExpired:
            raise Halted(agent_call.TIMEOUT) from None

    def Popen(self, args, **more):
        with self.lock:
            self.going()
            task, operation = self.attempt.task, self.node.operation
            budget = min(task.budget, reserved(task) - self.spent())
            if budget < LEAST:
                raise Halted(agent_call.BUDGET)
            calls = agent_call.Calls(self.ledger, dataclasses.replace(
                self.attempt, task=dataclasses.replace(task, budget=budget)), self.place,
                self.attempt.arm.nodes.get(operation, {}).get("effort"))
            process = calls.Popen(args, **more)
            self.held.append((operation, calls.last))
            return process

    def figures(self):
        """The run's agents summed, a figure None where one of them has none, and each of them."""
        each = [{"operation": operation, **call.figures()} for operation, call in self.held]
        told = {k: [e[k] for e in each] for k in ("cost", "requests", *agent_call.measure_cost.KINDS, "denials")}
        return {**{k: None if None in found else sum(found) for k, found in told.items()},
                "reviews": sum(o == REVIEW for o, _ in self.held), "repairs": sum(o in REPAIRS for o, _ in self.held),
                "agents": [{k: e[k] for k in ("operation", "session", "seconds", "cost", "requests")} for e in each]}


def ended(program, inputs):
    """The state the program ends with, run as its main runs it: {outcome, reason, runs}, `halted` where it was ended
    before its own end, by this harness or by a fault of the graph itself."""
    try:
        program.requested(inputs)
        return program.ended(program.build().invoke({"inputs": inputs, "cost": 0.0, "trace": [], "runs": []},
                                                    {"recursion_limit": STEPS}))
    except program.Refusal as e:
        return {"outcome": e.outcome, "reason": str(e), "runs": e.spent.get("runs") or []}
    except Halted as e:
        return {"outcome": None, "reason": e.why, "runs": [], "halted": True}
    except (ValueError, LookupError, RecursionError) as e:     # a reply or a graph the program cannot read
        return {"outcome": None, "reason": "the program stopped: %s: %s" % (type(e).__name__, e), "runs": [],
                "halted": True}


def asked_of(state):
    """{item: the question an agent asked of it}, of the run's node runs."""
    found = {}
    for r in state["runs"]:
        content = r.get("content") if isinstance(r.get("content"), dict) else {}
        question = str(content.get("question") or "").strip()
        if r["outcome"] == "refused" and r["reason"] == attempt_node.QUESTION and question:
            found[r["request"].get("item")] = question
    return found


def why_of(agents, state):
    """Why the run ended with no batch to merge: each agent that gave no reply to judge, else the agent the run ended
    at, never its words, which no report holds (the kept state does), else the shop's reason."""
    silent = ["%s: %s" % (operation, call.broke()) for operation, call in agents.held if call.broke()]
    told = {operation for operation, _ in agents.held}
    last = [r for r in state["runs"] if r.get("ends") and r["node"] in told]
    return "; ".join(silent or ["%s %s" % (r["node"], r["outcome"]) for r in last] or [str(state["reason"])])


def judged(attempt, place, items, agents, state):
    """The attempt's end, as {end, reason, asked, finish}; `finish` accepted where the shop's finish refused no task."""
    finishes = [r["outcome"] for r in state["runs"] if r["node"] == FINISH]
    asked = asked_of(state)
    end = {"end": "broken", "reason": None, "asked": bool(asked),
           "finish": None if not finishes else "accepted" if set(finishes) == {"done"} else "refused"}
    failed = agents.failed()
    if failed:
        for session in failed[1:]:     # run.py counts an attempt's tries by these: agents side by side are one try
            agents.ledger.keep(session, provider=False)
        return {**end, "end": attempt_node.PROVIDER, "reason": "provider failed"}
    outside = {x for _, c in agents.held for x in agent_call.reached(c.session, attempt.denied, place.folder.name)}
    if outside:
        return {**end, "end": "reached outside", "reason": "; ".join(sorted(outside))}
    if state.get("halted"):
        return {**end, "reason": state["reason"]}
    if asked and not attempt.task.question_due:
        return {**end, "end": "failed", "reason": "asked where no question is due"}
    if state["outcome"] != "done":
        return {**end, "end": "failed" if asked else "broken",
                "reason": "the run ended %s: %s" % (state["outcome"], why_of(agents, state))}
    told = {i: {"status": item(place, i)["status"], "question": asked.get(i)} for i in items}
    reply = {"outcome": state["outcome"], "reason": state["reason"], "question": "\n".join(asked.values()) or None}
    base = git(place, "merge-base", "main", place.batch).strip()
    why = attempt_node.checked(attempt, dataclasses.replace(place, env={**place.env, "SHOP_EVAL_ITEMS": json.dumps(told)}),
                               reply, attempt_node.worktree_of(place, place.batch), base)
    return {**end, "end": "failed" if why else "passed", "reason": why}


def git(place, *words):
    return attempt_node.git(place, place.notes, *words)


def kept(folder, attempt, place, agents, state):
    """Each agent's whole reply, the state the program ended with and the change on each branch of the batch, kept
    beside the attempt's end."""
    folder.mkdir(parents=True, exist_ok=True)
    for _, call in agents.held:
        (folder / ("%s.%s.reply.txt" % (attempt.ident, call.session))).write_text(call.out + call.err, encoding="utf-8")
    (folder / (attempt.ident + ".run.json")).write_text(json.dumps(state, indent=2, default=str) + "\n", encoding="utf-8")
    branches = git(place, "for-each-ref", "--format=%(refname:short)", "refs/heads/%s*" % place.batch).split()
    (folder / (attempt.ident + ".diff")).write_text("".join(
        "# %s\n%s" % (b, git(place, "diff", "main...%s" % b)) for b in branches), encoding="utf-8")

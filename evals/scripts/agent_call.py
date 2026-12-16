#!/usr/bin/env python3
"""Evals' own wrapper of the agent program, named `claude`: put first on the PATH of each attempt (`installed`), it
is what the shop program starts for every agent of the attempt, and it starts the agent program the attempt was
given (`SHOP_EVAL_CLAUDE`) with the attempt's

- budget: `--max-budget-usd`, in place of any the shop program gave;
- session: `--session-id`, the shop program's where it gave one or the one it resumes (`--resume`, no
  `--session-id` added), else one chosen here before the agent starts;
- denied folders: `--disallowedTools Read(/<folder>/**)` of each, all outside the attempt's checkout, the one folder
  it may read;
- time limit: the agent and every process it started are killed once it has run that many seconds.

Each agent started is a file of the attempt's `agents/` folder, `<session>.json` (`processes` reads them): its session,
budget, checkout, time limit and denied folders, written before it starts, `ending` `running` until it ends, then
`ended`, or `killed` where its time limit was reached or the wrapper was told to stop (the shop program ended). One
still `running` once the attempt has ended was killed with its shop program.

Standard library only: the attempt's folder holds a copy of it, run as a program."""
import contextlib
import json
import os
import shutil
import signal
import subprocess
import sys
import time
import uuid
from pathlib import Path

GRACE = 5      # seconds an agent told to stop is given before it is killed
SETTINGS = ("SHOP_EVAL_CLAUDE", "SHOP_EVAL_BUDGET", "SHOP_EVAL_TIME_LIMIT", "SHOP_EVAL_DENIED", "SHOP_EVAL_CHECKOUT",
            "SHOP_EVAL_AGENTS")


def environment(folder, budget, time_limit, denied, checkout):
    """What an attempt whose folder is `folder` is given of the wrapper: the PATH that puts it first, and what it is
    told: the agent program this process's PATH finds, the attempt's budget, time limit, denied folders, checkout and
    agents' folder."""
    path = os.environ.get("PATH", os.defpath)
    return {"PATH": os.pathsep.join([str(installed(folder)), path]),
            "SHOP_EVAL_CLAUDE": shutil.which("claude", path=path) or "", "SHOP_EVAL_BUDGET": "%.2f" % budget,
            "SHOP_EVAL_TIME_LIMIT": str(time_limit), "SHOP_EVAL_DENIED": json.dumps([str(d) for d in denied]),
            "SHOP_EVAL_CHECKOUT": str(checkout), "SHOP_EVAL_AGENTS": str(folder / "agents")}


def installed(folder):
    """The folder under `folder` holding the wrapper as `claude`, run by this interpreter."""
    bin_folder = folder / "bin"
    bin_folder.mkdir(parents=True, exist_ok=True)
    text = Path(__file__).read_text(encoding="utf-8").split("\n", 1)[1]
    wrapper = bin_folder / "claude"
    wrapper.write_text("#!%s\n%s" % (sys.executable, text), encoding="utf-8")
    wrapper.chmod(0o755)
    return bin_folder


def called(args, session, budget, denied):
    """The agent program's arguments: the shop program's, its budget replaced, the session and denied folders added."""
    kept, skip = [], False
    for a in args:
        if skip:
            skip = False
        elif a == "--max-budget-usd":
            skip = True
        elif not a.startswith("--max-budget-usd="):
            kept.append(a)
    return [*kept, *([] if given(kept) else ["--session-id", session]), "--max-budget-usd", budget,
            *(["--disallowedTools", *("Read(/%s/**)" % str(d).strip("/") for d in denied)] if denied else [])]


def given(args):
    """The session the shop program gave: `--session-id <id>`, or the one it resumes, `--resume <id>` or
    `--resume=<id>`; None where it gave none."""
    for i, a in enumerate(args):
        if a in ("--session-id", "--resume") and i + 1 < len(args):
            return args[i + 1]
        if a.startswith("--resume="):
            return a.split("=", 1)[1]
    return None


def session_of(args):
    return given(args) or str(uuid.uuid4())


def written(path, data):
    """`data` as JSON at `path`, by rename: there whole or not at all."""
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_name(path.name + ".part")
    part.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
    part.rename(path)


def processes(folder):
    """The agents an attempt started, from its `agents/` folder, in the order they started; one still `running` was
    killed with its shop program."""
    found = []
    for path in sorted((folder / "agents").glob("*.json")):
        with contextlib.suppress(OSError, ValueError):
            found.append(json.loads(path.read_text(encoding="utf-8")))
    return [{**p, "ending": "killed" if p.get("ending") == "running" else p.get("ending")}
            for p in sorted(found, key=lambda p: p.get("started") or 0)]


def _killed(process):
    """The agent and every process it started ended: told to stop, then killed past the grace."""
    for sign, wait in ((signal.SIGTERM, GRACE), (signal.SIGKILL, None)):
        with contextlib.suppress(ProcessLookupError, PermissionError):
            os.killpg(process.pid, sign)
        with contextlib.suppress(subprocess.TimeoutExpired):
            process.wait(wait)
            return


class Told(Exception):
    """The wrapper was told to stop."""


def _told(*_):
    raise Told


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    said = {k: os.environ.get(k) for k in SETTINGS}
    if not said["SHOP_EVAL_CLAUDE"]:
        print("claude: no agent program is given to evals' wrapper (SHOP_EVAL_CLAUDE)", file=sys.stderr)
        return 127
    session, limit = session_of(args), float(said["SHOP_EVAL_TIME_LIMIT"])
    denied = json.loads(said["SHOP_EVAL_DENIED"] or "[]")
    row = {"session": session, "budget": float(said["SHOP_EVAL_BUDGET"]), "checkout": said["SHOP_EVAL_CHECKOUT"],
           "time limit": limit, "denied": denied, "cwd": os.getcwd(), "started": time.time(), "ending": "running"}
    path = Path(said["SHOP_EVAL_AGENTS"]) / ("%s.json" % session)
    written(path, row)
    env = {k: v for k, v in os.environ.items() if k not in SETTINGS}
    process = None
    try:
        signal.signal(signal.SIGTERM, _told)
        signal.signal(signal.SIGINT, _told)
        process = subprocess.Popen([said["SHOP_EVAL_CLAUDE"], *called(args, session, said["SHOP_EVAL_BUDGET"], denied)],
                                   env=env, start_new_session=True)
        process.wait(max(0.0, limit - (time.time() - row["started"])))
        ending = "ended"
    except (subprocess.TimeoutExpired, Told):
        ending = "killed"
    except OSError as e:
        print("claude: %s" % e, file=sys.stderr)
        ending = "ended"
    finally:
        signal.signal(signal.SIGTERM, signal.SIG_IGN)
        signal.signal(signal.SIGINT, signal.SIG_IGN)
    if process is not None and process.returncode is None:
        _killed(process)
    code = 127 if process is None else process.returncode
    written(path, {**row, "ending": ending, "seconds": round(time.time() - row["started"], 3), "exit": code})
    if ending == "killed":
        print("claude: the agent was killed (its time limit is %g s)" % limit, file=sys.stderr)
        return 124
    return code if code >= 0 else 128 - code


if __name__ == "__main__":
    sys.exit(main())

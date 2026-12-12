"""Run an evaluation: a baseline and a variation of one node, over standard tasks, several attempts of each.

Run in shopfloor/, on a machine with `claude` logged in:

    python3 evals/run.py <name> [--attempts <n>] [--keep] [--new] [--home <folder>] [--store <folder>]

`<name>` is an evaluation of the home (`evaluations/<name>.toml`; the home is this folder unless `--home` names
another; prepare.py says what else it holds). `--attempts 1` runs the smoke, each task once in each arm; raising the
number keeps those attempts. Run again, it goes on with the newest folder of that name (`--new` starts another):
only attempts with no end are run, on the commits the first run resolved. An evaluation whose tasks, arms or sample
changed since is refused, as its attempts may not be pooled.

Attempts start in a kept order (`order`), `parallel` at once, each only if what is spent, what each running attempt is
counted at and its own budget stay within the limit (`Schedule.fits`); the rest are told as not started. An attempt
whose provider failed is tried once more, then told as not run. Ctrl-C ends the running agents; their spend counts.

The folder (`.shop/scratch/evals/<name>-<date>/`) keeps `plan.json`, `attempts/<task>.<arm>.<k>.json` (written once,
at the attempt's end), `spending/` (agent_call's ledger), `replies/`, `arms/` and `report.md`, the body to file with
`shop work record "<title>" --kind measurement --summary "<row>" --body <report.md>`. It ends with an `outcome:`
line, and exits 1 when it is refused, stopped or at fault."""
import argparse
import concurrent.futures
import datetime
import fcntl
import importlib
import json
import random
import secrets
import signal
import sys
import tomllib
from pathlib import Path

import agent_call
import prepare
import report

# isort: split
from plumbing import layout  # the plugin's, whose scripts prepare puts on the path

KEYS = {"tasks": list, "attempts": int, "spend_limit": (int, float), "parallel": int, "margin": (int, float),
        "baseline": dict, "variation": dict}
OPTIONAL = {"attempts": 5, "parallel": 4, "margin": 20}
SETTINGS = ("agent", "model", "effort")
TRIES = 2
MAY_CHANGE = ("attempts", "spend_limit", "parallel", "margin")     # of a plan, between two runs of it


def evaluation(home, name):
    """The evaluation `name` of the home, its defaults filled; refused, naming what is wrong in its file."""
    path = home / "evaluations" / (name + ".toml")
    try:
        held = {**OPTIONAL, **tomllib.loads(path.read_text(encoding="utf-8"))}
    except (OSError, tomllib.TOMLDecodeError) as e:
        raise prepare.Refused("%s: %s" % (path, e)) from None
    wrong = sorted(set(held) ^ set(KEYS)) or [k for k, kind in KEYS.items()
                                              if not isinstance(held[k], kind) or isinstance(held[k], bool)]
    wrong += [k for k in ("attempts", "parallel", "spend_limit", "margin") if not wrong and held[k] <= 0]
    if not wrong and (not held["tasks"] or len(set(held["tasks"])) != len(held["tasks"])):
        wrong.append("tasks")
    for arm in () if wrong else report.ARMS:
        nodes = held[arm].setdefault("nodes", {})
        if set(held[arm]) != {"plugin", "nodes"} or not isinstance(held[arm]["plugin"], str):
            wrong.append(arm)
        wrong += ["%s.nodes.%s" % (arm, n) for n, said in nodes.items()
                  if not isinstance(said, dict) or not all(k in SETTINGS and isinstance(v, str) for k, v in said.items())]
    if wrong:
        raise prepare.Refused("%s: %s is missing, unknown or out of form" % (path, ", ".join(wrong)))
    return held


def folder_of(store, name, new):
    """The evaluation's folder in the store: its newest one, or one of today's when it has none or `new` is said."""
    dated = sorted((p for p in store.glob("%s-????-??-??*" % name) if (p / "plan.json").is_file()),
                   key=lambda p: (p.name.partition(".")[0], int(p.name.partition(".")[2] or 1)))
    if dated and not new:
        return dated[-1]
    today = store / ("%s-%s" % (name, datetime.datetime.now(datetime.UTC).date()))
    k, folder = 1, today
    while folder.exists():
        k, folder = k + 1, store / ("%s.%d" % (today.name, k + 1))
    return folder


def planned(folder, home, name, held, tasks):
    """The plan `folder` keeps of the evaluation, written when it has none; refused when what it compares changed."""
    trees, path = prepare.hashes(home, held["tasks"]), folder / "plan.json"
    old = json.loads(path.read_text()) if path.is_file() else None
    words = {a: held[a]["plugin"] for a in report.ARMS}
    commits = {a: old["arms"][a]["commit"] if old and old["arms"][a]["plugin"] == words[a]
               else prepare.commit_of(words[a]) for a in report.ARMS}
    plan = {"evaluation": name, "seed": old["seed"] if old else secrets.randbelow(10 ** 9), "sample": trees["sample"],
            "tasks": {t: {**trees["tasks"][t], "question_due": tasks[t].question_due, "grade": tasks[t].grade,
                          "unit": tasks[t].unit, "timeout": tasks[t].timeout, "budget": tasks[t].budget}
                      for t in held["tasks"]},
            "arms": {a: {"plugin": words[a], "commit": commits[a], "nodes": held[a]["nodes"]} for a in report.ARMS},
            **{k: held[k] for k in MAY_CHANGE}}
    if old:
        changed = [k for k in plan if k not in MAY_CHANGE and plan[k] != old.get(k)]
        if changed:
            raise prepare.Refused("%s was begun with another %s: --new begins another" % (folder, ", ".join(changed)))
        plan["attempts"] = max(plan["attempts"], old["attempts"])     # an attempt once planned is always told
    agent_call.written(path, plan)
    return plan


def order(plan, attempts):
    """[(task, arm, number)] of every attempt up to `attempts`: round by round, the tasks shuffled and the arms in turn
    by the plan's seed, so that raising the number changes nothing of the rounds before."""
    out = []
    for k in range(1, attempts + 1):
        pick = random.Random("%d-%d" % (plan["seed"], k))
        tasks, arms = list(plan["tasks"]), list(report.ARMS)
        pick.shuffle(tasks)
        pick.shuffle(arms)
        out += [(t, a, k) for t in tasks for a in arms]
    return out


class Schedule:
    """The attempts of one run started within the limit, each end kept as it comes."""

    def __init__(self, folder, limit, parallel, ledger, units):
        self.folder, self.limit, self.parallel, self.ledger, self.units = folder, limit, parallel, ledger, units
        self.running = {}     # {future: (attempt, the dollars it is counted at)}

    def fits(self, budget):
        """Whether an attempt counted at `budget` may start: the spend never passes the limit (an agent told to stop
        at its budget may still end the request it is in)."""
        counted = self.ledger.spent() + sum(b for _, b in self.running.values())
        return counted + budget <= self.limit + 1e-9

    def run(self, queue):
        """Every attempt of `queue` run that the limit allows; the first fault, raised once what runs has ended."""
        queue, fault = list(queue), None
        with concurrent.futures.ThreadPoolExecutor(self.parallel) as pool:
            try:
                while True:
                    while queue and not fault and len(self.running) < self.parallel:
                        budget = self.units[queue[0].task.unit].reserved(queue[0].task)
                        if not self.fits(budget):
                            break
                        attempt = queue.pop(0)
                        self.running[pool.submit(self.once, attempt)] = (attempt, budget)
                    if not self.running:
                        break
                    done, _ = concurrent.futures.wait(self.running, return_when=concurrent.futures.FIRST_COMPLETED)
                    for future in done:
                        attempt, _ = self.running.pop(future)
                        if future.exception():
                            fault = fault or future.exception()
                        elif not future.result():
                            queue.append(attempt)
            except BaseException:
                agent_call.stop()
                raise
        if fault:
            raise fault

    def once(self, attempt):
        """One attempt run and its end kept; False when the provider failed and it is to be tried again."""
        said = self.units[attempt.task.unit].run(attempt, self.ledger, self.folder / "replies")
        if said["end"] == "provider failed":
            if self.ledger.tries(attempt.ident) < TRIES:
                return False
            said["end"], said["reason"] = report.NOT_RUN, "the provider failed %d times" % TRIES
        agent_call.written(self.folder / "attempts" / (attempt.ident + ".json"),
                           {"task": attempt.task.name, "arm": attempt.arm.name, "attempt": attempt.number, **said})
        print("%s: %s%s, $%.4f" % (attempt.ident, said["end"], " (%s)" % said["reason"] if said["reason"] else "",
                                   said["cost"]), flush=True)
        return True


def unit(name):
    """The module that runs an attempt of the unit `name`, `attempt_<name>.py`."""
    try:
        return importlib.import_module("attempt_" + name)
    except ModuleNotFoundError as e:
        if e.name != "attempt_" + name:
            raise
        raise prepare.Refused("no unit is called %s: there is no attempt_%s.py" % (name, name)) from None


def evaluate(args):
    """The evaluation run as far as its limit allows; its report."""
    home, name = args.home.resolve(), args.name
    held = evaluation(home, name)
    if args.attempts is not None:
        held["attempts"] = args.attempts
    tasks = {t: prepare.task(home, t) for t in held["tasks"]}
    units = {u: unit(u) for u in {t.unit for t in tasks.values()}}
    store = args.store.resolve()
    folder = folder_of(store, name, args.new)
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "lock").open("w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise prepare.Refused("%s is being run already" % folder) from None
        plan = planned(folder, home, name, held, tasks)
        arms = {a: prepare.arm(a, plan["arms"][a]["commit"], plan["arms"][a]["nodes"], folder / "arms")
                for a in report.ARMS}
        ledger = agent_call.Ledger(folder / "spending")
        ended = {p.stem for p in (folder / "attempts").glob("*.json")}
        ledger.settle(ended)
        denied = tuple(sorted({*prepare.repositories(), str(home), str(store)}))
        queue = [prepare.Attempt(tasks[t], arms[a], k, home, denied, args.keep)
                 for t, a, k in order(plan, held["attempts"])]
        try:
            Schedule(folder, held["spend_limit"], held["parallel"], ledger, units).run(
                a for a in queue if a.ident not in ended)
        finally:
            (folder / "report.md").write_text(report.record(*report.held(folder)), encoding="utf-8")
        return "%s\nkept in %s" % (report.text(*report.held(folder)), folder)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("name", help="the evaluation, evaluations/<name>.toml of the home")
    parser.add_argument("--attempts", type=int, help="attempts of each task in each arm (the evaluation's by default)")
    parser.add_argument("--keep", action="store_true", help="keep each attempt's folder")
    parser.add_argument("--new", action="store_true", help="begin another folder of this evaluation")
    parser.add_argument("--home", type=Path, default=prepare.EVALS, help="the folder of the sample, tasks and checks")
    parser.add_argument("--store", type=Path, default=layout.located(prepare.CONTEXT).scratch / "evals",
                        help="the folder results are kept under while running")
    args = parser.parse_args(argv)
    if args.attempts is not None and args.attempts < 1:
        parser.error("--attempts is 1 or more")
    agent_call.STOP.clear()
    try:
        print(evaluate(args))
    except prepare.Refused as why:
        return ended("refused", why)
    except prepare.Fault as why:
        return ended("failed", why)
    except KeyboardInterrupt:
        return ended("stopped", "the running agents are ended; run it again to go on")
    print("outcome: done")
    return 0


def ended(outcome, why):
    print("%s: %s" % (outcome, why), file=sys.stderr)
    print("outcome: %s" % outcome)
    return 1


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, signal.default_int_handler)     # told to stop, as by Ctrl-C
    sys.exit(main())

"""The fixture's stubs of the script commands batches.run runs (i1385, i1398): each advances the fixture batch of
batches_run_paths_testing's `World` as its command would, and refuses as it would. `work batch done` runs the check
the real one runs on the task's branch before any refusal the path queues, so a commit citing no item is refused
with the reason and names the shop gives.

A run can be stopped at a node (i1476): a `Stop` says which, how and whether once the node did its work, and the mixin
`Stops` finds the node run it names and stops it there, a killed one with what the fixture knew kept for the process
that outlives it (`left`).

The batch workflow then drives the batch on (`carried_on`): the advance's own commands stood in for by the same stubs
(`commands`), and each step it returns done as the workflow's agent would do it (`does`)."""
import json
import os
import signal
import subprocess
import sys
import time
from dataclasses import dataclass
from types import SimpleNamespace

import batch_advance
import batch_brief
import batch_broken
import batch_close
import batch_commits
import batch_findings
import batch_plan
import batch_queries
import batch_refusals
import batch_rerun
import batch_review
import batch_reviewed
import batch_tasks
from backlog_testing import git
from batch_route_review import BREAKING, CONFLICTING, UNCITED
from plumbing.shop_files import Refused

BATCH = "batch-1"
URL = "https://github.com/ex/ctx/pull/1"
STOPPED = "stopped by the test"      # the reason of a node run stopped refused: one no transition of the graph takes
NODES = {"batch resume": "batches.resume", "batch done": "batches.finish", "batch review": "batches.submit",
         "batch brief": "batches.brief", "batch reviewed": "reviews.conclude", "batch park": "batches.park",
         "batch abandon": "batches.abandon", "build": "implementers.build", "repair": "implementers.repair",
         "correct": "implementers.correct", "look at": "implementers.look at", "review": "reviews.review",
         "mend": "reviews.mend"}


@dataclass
class Stop:
    """Where a run of the graph stops: at the `nth` node run of `node`, of the task `task` where it names one, `how`
    (refused, broken, killed; an agent's failed, a command's bad usage, or killed leaving its agent running,
    orphaned), before the node did its work or, with `after`, once it did."""
    node: str
    how: str
    after: bool = False
    task: str = None
    nth: int = 1


class Stops:
    """The stopping of a run at its `stop`, a mixin of `World`: it gives `root`, `lock`, `stop`, `calls`, `batch()`."""
    stopped = None      # the call the run stopped at, as `calls` holds it
    orphan = None       # the process id of the agent a killed run left running
    KEPT = ("calls", "refusals", "reviews", "breaks", "unformed", "stopped", "orphan")      # what a killed run leaves the fixture

    def meets(self, name, tid):
        """Whether this node run is the one the run stops at; then the other tasks are waited for, so that where the
        run stops is one state, whichever task's chain ran first. Asked outside the lock."""
        stop = self.stop
        if stop is None or NODES.get(name) != stop.node or stop.task not in (None, tid):
            return False
        stop.nth -= 1
        for _ in range(3000 if stop.nth == 0 and tid else 0):
            with self.lock:
                if all(t.status == "done" for t in self.batch().tasks if t.task != tid):
                    break
            time.sleep(0.01)
        return stop.nth == 0

    def halted(self):
        """The way the run stops at the call last made: a killed run goes no further."""
        self.stopped = self.calls[-1]
        if self.stop.how == "orphaned":
            self.orphan = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(600)"],
                                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                           stderr=subprocess.DEVNULL).pid
        if self.stop.how in ("killed", "orphaned"):
            self.left().write_text(json.dumps({k: getattr(self, k) for k in self.KEPT}))
            os.kill(os.getpid(), signal.SIGKILL)
        return self.stop.how

    def left(self):
        return self.root / "run" / "left.json"

    def outlived(self):
        """What a killed run knew, read back."""
        for key, value in json.loads(self.left().read_text()).items():
            setattr(self, key, value)

    def refuse(self, words):
        """The command `words` refused for a reason of no transition's, counted where the command counts it."""
        name, args = " ".join(words[:2]), words[2:]
        key = {"batch done": "-".join(args[:2]), "batch review": batch_refusals.submit_key(args[0]),
               "batch reviewed": batch_refusals.conclude_key(args[0])}.get(name)
        if key:
            batch_refusals.count(self.root, key, STOPPED)
        return refused(STOPPED, [])


class Stubs:
    """The script commands' stubs, a mixin of `World`: it gives `root`, `refusals`, `breaks`, `reviews`, `rounds`,
    `batch()`, `save(batch)` and `set_item(item, status)`."""

    def command(self, words):
        name, args = " ".join(words[:2]), words[2:]
        if words[0] == "directives":
            return {"outcome": "done", "content": "", "errors": []}
        stub = {"batch resume": self.resume, "batch done": self.finish, "batch review": self.submit,
                "batch brief": self.brief, "batch reviewed": self.conclude, "batch park": self.park,
                "batch abandon": self.abandon}[name]
        return stub(*args)

    def resume(self, batch):
        held = self.batch()
        held.tasks = [batch_plan.Task(t.task, t.item, "running", t.branch) if t.status == "pending" else t
                      for t in held.tasks]
        self.save(held)
        return done("%s: building" % batch)

    def finish(self, batch, tid):
        """`work batch done`: a commit on the task's branch citing no item it may cite refused as the shop refuses it
        (batch_commits' `unmergeable`, r346), else the path's next queued refusal, each counted; else the task done."""
        key, held = "%s-%s" % (batch, tid), self.batch()
        task = batch_plan.task(held, tid)
        since = batch_tasks.lines_commit(self.root, held, task)
        bare = batch_commits.unmergeable(self.root, since, task.branch, batch_tasks.citable(self.root, held, task), held)
        if bare:
            batch_refusals.count(self.root, key, batch_tasks.UNCITED)
            return refused(batch_tasks.UNCITED, ["kept change:%s" % bare[0].split()[0]])
        queued = self.refusals.get(tid) or []
        if queued:
            reason, names = queued.pop(0)
            batch_refusals.count(self.root, key, reason)
            return refused(reason, names)
        batch_refusals.forget(self.root, key)
        held = self.batch()
        held.tasks = [batch_plan.Task(t.task, t.item, "done", t.branch) if t.task == tid else t for t in held.tasks]
        self.save(held)
        return done("%s done" % tid)

    def submit(self, batch):
        """`work batch review`'s checks as the queries read them: two conflicting tasks, else a kept change citing
        no item, refuse it, counted, and so does, `breaks` times, a scenario of no item's that breaks, kept as the
        shop keeps it; else the batch is in review with its pull request."""
        held = self.batch()
        tasks = batch_queries.tasks(self.root, held)
        clash, bare = batch_queries.conflict(self.root, tasks), batch_queries.uncited(self.root, held, tasks)
        key = batch_refusals.submit_key(batch)
        if clash or bare:
            reason = CONFLICTING if clash else UNCITED
            batch_refusals.count(self.root, key, reason)
            return refused(reason, ["file:%s" % f for f in clash[2]] if clash else ["kept change:%s" % bare[0][1]])
        batch_broken.submitted(self.root, held, tasks)
        batch_rerun.keep(self.root, batch, [self.broken] if self.breaks else [])
        if self.breaks:
            self.breaks -= 1
            batch_refusals.count(self.root, key, BREAKING)
            return refused(BREAKING, ["scenario:%s" % self.broken, "failure:E  assert False"])
        batch_refusals.forget(self.root, key)
        held.status, held.pull_request = "in-review", URL
        self.save(held)
        return done(URL)

    def brief(self, batch):
        scratch = batch_findings.scratch(self.root, batch, self.reviews + 1)
        scratch.mkdir(parents=True, exist_ok=True)
        findings = os.path.relpath(scratch / "findings.md", self.root)
        (scratch / "findings.md").unlink(missing_ok=True)
        (scratch / "brief.md").write_text("Review the pull request %s.\n\nHead: %s\nFindings file: %s\n" % (
            URL, git(self.root, "rev-parse", self.batch().branch).strip(), findings))
        return done("brief written\n%s\n" % os.path.relpath(scratch / "brief.md", self.root))

    def round(self, k):
        """(the fix-now findings of review round k, numbered after the earlier rounds', the earlier ones)."""
        before = sum(len(r) for r in self.rounds[:k - 1])
        found = [batch_findings.Finding("f%d" % (before + j), "Important", "fix now", "fix %s" % item, item,
                                        "src/%s.txt:1" % item, "The line is not met.")
                 for j, item in enumerate(self.rounds[k - 1] if k <= len(self.rounds) else [], 1)]
        return found, ["f%d" % j for j in range(1, before + 1)]

    def conclude(self, batch):
        """`work batch reviewed`: a reply with no findings refused, counted; else the review round kept, the batch
        building while a fix-now finding is open, else awaiting merge."""
        key = batch_refusals.conclude_key(batch)
        reply = batch_findings.scratch(self.root, batch, self.reviews + 1) / "findings.md"
        if "## Findings" not in reply.read_text():
            batch_refusals.count(self.root, key, batch_findings.OUTSIDE)
            return refused(batch_findings.OUTSIDE, ["slip:## Findings is missing"])
        batch_refusals.forget(self.root, key)
        self.reviews += 1
        held = self.batch()
        found, earlier = self.round(self.reviews)
        head = git(self.root, "rev-parse", held.tasks[0].branch).strip()
        ident = "review/ex.com/prod/ctx/%s/review-%d" % (batch, self.reviews)
        review = batch_findings.Review(self.reviews, batch, ident, URL, head, "%s..%s" % (held.forked_from, head),
                                       "fix-now" if found else "clean", "Reviewed.", found,
                                       {f: "fixed" for f in earlier})
        (self.root / batch_findings.rel_of(self.root, batch, self.reviews)).write_text(batch_findings.render(review))
        held.status = "building" if found else "awaiting-merge"
        self.save(held)
        return done("review %d: %s" % (self.reviews, review.result))

    def park(self, batch, item, *_question):
        self.set_item(item, "needs-input")
        return done("%s parked" % item)

    def abandon(self, batch):
        held = self.batch()
        held.status = "abandoned"
        self.save(held)
        return done("%s abandoned" % batch)


def done(content):
    return {"outcome": "done", "content": content, "errors": []}


def refused(reason, names):
    return {"outcome": "refused", "content": None, "errors": [{"reason": reason, "names": names}]}


def commands(world, monkeypatch):
    """The commands the advance takes stood in for by the world's stubs of them, a refusal raised as they raise it."""
    def ran(*words):
        world.calls.append(" ".join(("batch",) + words))
        said = world.command(["batch", *words])
        for e in said["errors"]:
            raise Refused(e["reason"], reason=e["reason"], names=e["names"])
        return said["content"]
    for module, name, stub in (
            (batch_tasks, "resume", lambda _root, batch: ran("resume", batch)),
            (batch_tasks, "done", lambda _root, batch, task: ran("done", batch, task)),
            (batch_tasks, "park", lambda _root, batch, item, asked: ran("park", batch, item, "--question", asked)),
            (batch_review, "review", lambda _root, batch: (ran("review", batch), [])),
            (batch_brief, "brief", lambda _root, batch: ran("brief", batch)),
            (batch_reviewed, "reviewed", lambda _root, batch: ran("reviewed", batch) and SimpleNamespace(unnamed=[])),
            (batch_close, "abandon", lambda _root, batch: ran("abandon", batch))):
        monkeypatch.setattr(module, name, stub)


def steps(step):
    return [t.partition(":")[0] for t in step["steps taken"]]


def does(world, step):
    """What the agent of the step does, as the batch workflow dispatches it: the questions it returns."""
    def commit(task, *more):
        world.calls.append("by the workflow: %s %s" % (step["instruction"], task["task"]))
        world.commit(task["branch"], task["item"], "%d\n" % len(world.calls), "Item: %s" % task["item"], *more)
    if step["instruction"] == "build task":
        for task in step["tasks"]:
            if task["item"] not in world.asks:
                commit(task)
        return [(t["task"], world.asks[t["item"]]) for t in step["tasks"] if t["item"] in world.asks]
    if step["instruction"] == "fix task":
        world.merge(step["task"]["branch"], step["merge branch"], step["task"]["item"])
    elif step["instruction"] == "review change":
        world.calls.append("by the workflow: review")
        with open(step["findings file"], "w", encoding="utf-8") as reply:
            reply.write(world.agent("pr-reviewer", ""))
    else:
        assert step["instruction"] in ("finish task", "look at failure", "fix finding"), step
        tasks = [vars(t) for t in world.batch().tasks]
        for found in step["findings to fix"] or [None]:
            about = found["item"] if found else step["task"]["item"] if step["task"] else tasks[0]["item"]
            commit(next(t for t in tasks if t["item"] == about), *(["Finding: %s" % found["finding"]] if found else []))
    return []


def carried_on(world, step):
    """The batch driven from `step` as the batch workflow drives it, until its advance says stop."""
    for _ in range(12):
        if step["instruction"] == "stop":
            return world.batch().status
        step = batch_advance.advance(world.root, BATCH, does(world, step))
    raise AssertionError("the batch is not carried on: %s" % step)

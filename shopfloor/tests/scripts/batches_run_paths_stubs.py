"""The fixture's stubs of the script commands batches.run runs (i1385, i1398): each advances the fixture batch of
batches_run_paths_testing's `World` as its command would, and refuses as it would. `work batch done` runs the check
the real one runs on the task's branch before any refusal the path queues, so a commit citing no item is refused
with the reason and names the shop gives."""
import os

import batch_findings
import batch_plan
import batch_queries
import batch_refusals
import batch_tasks
from backlog_testing import git
from batch_route_review import CONFLICTING, UNCITED

BATCH = "batch-1"
URL = "https://github.com/ex/ctx/pull/1"


class Stubs:
    """The script commands' stubs, a mixin of `World`: it gives `root`, `refusals`, `reviews`, `rounds`, `batch()`,
    `save(batch)` and `set_item(item, status)`."""

    def command(self, words):
        name, args = " ".join(words[:2]), words[2:]
        if words[0] == "directives":
            return {"outcome": "done", "content": "", "errors": []}
        stub = {"batch resume": self.resume, "batch done": self.finish, "batch review": self.submit,
                "batch brief": self.brief, "batch reviewed": self.conclude, "batch park": self.park,
                "batch abandon": self.abandon}[name]
        return stub(*args)

    def resume(self, batch):
        return done("%s: building" % batch)

    def finish(self, batch, tid):
        """`work batch done`: a commit on the task's branch citing no item it may cite refused as the shop refuses it
        (batch_tasks' `unmergeable`, r346), else the path's next queued refusal, each counted; else the task done."""
        key, held = "%s-%s" % (batch, tid), self.batch()
        task = batch_plan.task(held, tid)
        since = batch_tasks.lines_commit(self.root, held, task)
        bare = batch_tasks.unmergeable(self.root, since, task.branch, batch_tasks.citable(self.root, held, task), held)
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
        no item, refuse it, counted; else the batch is in review with its pull request."""
        held = self.batch()
        tasks = batch_queries.tasks(self.root, held)
        clash, bare = batch_queries.conflict(self.root, tasks), batch_queries.uncited(self.root, held, tasks)
        key = batch_refusals.submit_key(batch)
        if clash or bare:
            reason = CONFLICTING if clash else UNCITED
            batch_refusals.count(self.root, key, reason)
            return refused(reason, ["file:%s" % f for f in clash[2]] if clash else ["kept change:%s" % bare[0][1]])
        batch_refusals.forget(self.root, key)
        held.status, held.pull_request = "in-review", URL
        self.save(held)
        return done(URL)

    def brief(self, batch):
        scratch = batch_findings.scratch(self.root, batch, self.reviews + 1)
        scratch.mkdir(parents=True, exist_ok=True)
        findings = os.path.relpath(scratch / "findings.md", self.root)
        (scratch / "brief.md").write_text("Review the pull request %s.\n\nFindings file: %s\n" % (URL, findings))
        return done("brief written\n%s\n" % os.path.relpath(scratch / "brief.md", self.root))

    def round(self, k):
        """(the fix-now findings of review round k, numbered after the earlier rounds', the earlier ones)."""
        before = sum(len(r) for r in self.rounds[:k - 1])
        found = [batch_findings.Finding("f%d" % (before + j), "Important", "fix now", "fix %s" % item, item,
                                        "src/%s.txt:1" % item, "The line is not met.")
                 for j, item in enumerate(self.rounds[k - 1] if k <= len(self.rounds) else [], 1)]
        return found, ["f%d" % j for j in range(1, before + 1)]

    def conclude(self, batch):
        """`work batch reviewed`: the review round kept, the batch building while a fix-now finding is open, else
        awaiting merge."""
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

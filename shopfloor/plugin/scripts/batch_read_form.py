"""A batch's things in the read object form (batches r301-r309, i1333), which `work batch status --json` returns so
that a graph's read bindings name the shop's own command: each thing of the domain model a read of a graph takes, as
an object holding its id, its kind, each attribute the domain model gives its kind with its value, and each relation
of its kind in either direction under the word a line reads it by, with the ids of the things it relates.

A line reads "the batch has the task" as the task `of` the batch and "the batch holds the item" as the item `in` the
batch, so a relation `has` is given as `has` on the thing that has and `of` on the thing had, `holds` as `holds` and
`in`; `on`, `touches`, `cites`, `for` and `conflicts with` (both ways) on the thing the line's subject is. Only the
relations between the things the command returns are given, each word of them always, empty when it relates none:
the batch; its tasks and items; each task's workspace (the context folder in its worktree, `batch-<n>-t<k>`, while its
branch is there), the kept changes it holds (the commits on its branch after the commit that keeps its item applied),
the files they touch, relative to the context folder as git merge-tree gives them (i1376), and the kept changes of an
earlier task they conflict with (git merge-tree, batch_merge's `clashes`); the proposed
change (the pull request); its reviews and their review findings with their status; and each task's refused finishes
in a row with their reason (batch_refusals); and of a building batch, each task's agent time and the batch's cost so
far (batch_spend, r462). The ids: `batch-<n>`, `t<k>`, the item's, the worktree's name, the full commit hash, the
file's path, the pull request's URL, `review-<k>`, `f<m>`, `t<k>-refused-<j>`, the reason's text, `t<k>-agent-time`,
`batch-<n>-cost`."""
import posixpath

import backlog_items
import backlog_provenance
import batch_finding_status
import batch_findings
import batch_git
import batch_merge
import batch_refusals
import batch_spend
import batch_tasks
import measure_cost
from plumbing.shop_files import Refused

INVERSE = {"has": "of", "holds": "in"}
# {kind: (the reply's key, its attributes, the words of its relations)}
FORM = {"batch": (None, ("status",), ("holds", "has")),
        "task": ("tasks", ("status",), ("of", "has")),
        "item": ("items", ("status", "provenance", "value", "urgency", "size", "go-ahead"), ("in", "has")),
        "workspace": ("workspaces", (), ("of", "holds")),
        "kept change": ("kept changes", (), ("of", "in", "for", "touches", "cites", "conflicts with")),
        "file": ("files", (), ()),
        "proposed change": ("proposed changes", (), ("of", "holds", "has")),
        "review": ("reviews", (), ("of", "holds")),
        "review finding": ("review findings", ("grade", "triage", "status"), ("in", "on", "cites")),
        "refused finish": ("refused finishes", (), ("of", "has")),
        "reason": ("reasons", (), ("of",)),
        "agent time": ("agent times", (), ("of",)),
        "cost": ("costs", (), ("of",))}


class Things:
    """The things read, by kind and id, each with its attributes' values and its relations' ids, in the order met."""

    def __init__(self):
        self.found = {}

    def add(self, kind, ident, **values):
        held = self.found.setdefault((kind, ident), {"id": ident, "kind": kind,
                                                     **{w: [] for w in FORM[kind][2]}})
        held.update({a: values.get(a) for a in FORM[kind][1]})
        held.update({k: v for k, v in values.items() if k not in FORM[kind][1]})
        return held

    def relate(self, kind, ident, word, other_kind, other):
        """`<kind ident> <word> <other_kind other>`: `has` and `holds` read on the other as `of` and `in`."""
        mine = self.found[(kind, ident)].setdefault(word, [])
        if other not in mine:
            mine.append(other)
        if word in INVERSE:
            theirs = self.found[(other_kind, other)].setdefault(INVERSE[word], [])
            if ident not in theirs:
                theirs.append(ident)

    def of(self, kind):
        return [o for (k, _), o in self.found.items() if k == kind]


def _item(root, name):
    try:
        return backlog_items.find(root, name)
    except Refused:
        return None


def _value(root, item, attribute):
    """The item's value of an attribute of the form: its go-ahead `withheld` until it is granted (i1632), its provenance
    worked out from its origin (i1880)."""
    if attribute == "go-ahead":
        return item.go_ahead or "withheld"
    if attribute == "provenance":
        return backlog_provenance.of(root, item)
    return getattr(item, attribute)


def _kept(root, batch, task):
    """[(hash, cited items, cited findings, files)] of the task's commits after its lines commit, oldest first."""
    try:
        since = batch_tasks.lines_commit(root, batch, task)
        out = batch_git.git(root, "log", "--reverse", "--name-only", "--format=%x1e%H%x00"
                            "%(trailers:key=Item,valueonly,separator=%x2c)%x00"
                            "%(trailers:key=Finding,valueonly,separator=%x2c)", "%s..%s" % (since, task.branch)).stdout
    except Refused:
        return []
    found = []
    for entry in filter(str.strip, out.split("\x1e")):
        head, _, names = entry.partition("\n")
        sha, items, fids = head.split("\x00")
        found.append((sha, _split(items), _split(fids), [_here(root, n) for n in names.splitlines() if n.strip()]))
    return found


def _here(root, path):
    """The path `path`, which git gives relative to its repository's top level, relative to the context folder `root`
    (batch_git's `offset`): the same path where the context is the top level (i1376)."""
    return posixpath.relpath(path, batch_git.offset(root).as_posix())


def _split(said):
    return [s.strip() for s in said.split(",") if s.strip()]


def _tasks(root, batch, things):
    kept = {}
    for task in batch.tasks:
        item = _item(root, task.item)
        things.add("item", task.item, title=item.title if item else None, **({a: _value(root, item, a) for a in FORM[
            "item"][1]} if item else {}))
        things.relate("batch", batch.name, "holds", "item", task.item)
        things.add("task", task.task, task=task.task, item=task.item, status=task.status, branch=task.branch)
        things.relate("batch", batch.name, "has", "task", task.task)
        things.relate("item", task.item, "has", "task", task.task)
        if batch_git.has_branch(root, task.branch):
            kept[task.task] = _workspace(root, batch, task, things)
        _refused(root, batch, task, things)
    _conflicts(root, batch, kept, things)
    return kept


def _workspace(root, batch, task, things):
    """The task's workspace and the kept changes it holds: [(hash, files)]. Its worktree is the context folder in the
    task's worktree, at its place below the top level (i1376)."""
    name = "%s-%s" % (batch.name, task.task)
    tree = batch_git.trees_path(root).resolve() / name / batch_git.offset(root)
    things.add("workspace", name, branch=task.branch, worktree=str(tree) if tree.is_dir() else None)
    things.relate("task", task.task, "has", "workspace", name)
    things.relate("batch", batch.name, "has", "workspace", name)
    found = []
    for sha, items, fids, files in _kept(root, batch, task):
        things.add("kept change", sha)
        things.relate("workspace", name, "holds", "kept change", sha)
        things.relate("batch", batch.name, "has", "kept change", sha)
        for word, ids in (("cites", items), ("for", fids)):
            for i in ids:
                things.relate("kept change", sha, word, None, i)
        for path in files:
            things.add("file", path)
            things.relate("kept change", sha, "touches", "file", path)
        found.append((sha, files))
    return found


def _conflicts(root, batch, kept, things):
    """Each kept change of a later task that touches a file its branch conflicts in with an earlier task's, and each
    kept change of the earlier one that touches it, conflicting with each other."""
    tasks = [t for t in batch.tasks if t.task in kept]
    for j, later in enumerate(tasks):
        for earlier in tasks[:j]:
            for path in batch_merge.clashes(root, earlier.branch, later.branch):
                for a, files_a in kept[later.task]:
                    for b, files_b in kept[earlier.task]:
                        if path in files_a and path in files_b:
                            things.relate("kept change", a, "conflicts with", None, b)
                            things.relate("kept change", b, "conflicts with", None, a)


def _refused(root, batch, task, things):
    """The task's refused finishes in a row, each with the reason they share."""
    found = batch_refusals.kept(root, "%s-%s" % (batch.name, task.task))
    if found["reason"]:
        things.add("reason", found["reason"])
    for j in range(1, found["count"] + 1):
        ident = "%s-refused-%d" % (task.task, j)
        things.add("refused finish", ident)
        things.relate("task", task.task, "has", "refused finish", ident)
        if found["reason"]:
            things.relate("refused finish", ident, "has", "reason", found["reason"])


def _reviews(root, batch, kept, things):
    """The proposed change, holding every kept change, and the batch's reviews and their findings."""
    change = batch.pull_request
    if change:
        things.add("proposed change", change)
        things.relate("batch", batch.name, "has", "proposed change", change)
        for sha, _ in [k for found in kept.values() for k in found]:
            things.relate("proposed change", change, "holds", "kept change", sha)
    status = {s["finding"]: s["status"] for s in batch_finding_status.statuses(root, batch)}
    for review in batch_findings.reviews(root, batch.name):
        ident = "review-%d" % review.number
        things.add("review", ident, review=review.number, result=review.result,
                   findings=[f.fid for f in review.findings])
        things.relate("batch", batch.name, "has", "review", ident)
        if change:
            things.relate("proposed change", change, "has", "review", ident)
        for f in review.findings:
            things.add("review finding", f.fid, grade=f.grade, triage=f.triage, status=status.get(f.fid, "open"),
                       title=f.title)
            things.relate("review", ident, "holds", "review finding", f.fid)
            things.relate("review finding", f.fid, "on", None, review.pull_request)
            if f.item:
                things.relate("review finding", f.fid, "cites", None, f.item)


def review_findings(root, batch):
    """Every review finding of the batch's reviews in the read object form, each with its place (`- where:`) and its
    finding text beside, which `work batch status` leaves out (review-guarantees r25, r29, i1792)."""
    things = Things()
    things.add("batch", batch.name, status=batch.status)
    _reviews(root, batch, {}, things)
    held = {f.fid: f for review in batch_findings.reviews(root, batch.name) for f in review.findings}
    return [dict(o, **{"place": held[o["id"]].where, "finding text": held[o["id"]].body})
            for o in things.of("review finding")]


def _spent(root, batch, things):
    """A building batch's spend so far (batch_spend, r462): each task's agent time, `t<k>-agent-time`, and the batch's
    cost, `batch-<n>-cost`."""
    found = batch_spend.spent(root, batch)
    for task, seconds in found["agent time"].items():
        ident = "%s-agent-time" % task
        things.add("agent time", ident, seconds=seconds, duration=measure_cost.duration(seconds))
        things.relate("task", task, "has", "agent time", ident)
    ident = "%s-cost" % batch.name
    things.add("cost", ident, dollars=found["cost"])
    things.relate("batch", batch.name, "has", "cost", ident)


def monitored(root, batch, legacy):
    """The batch `batch` in the read object form, with `legacy`'s keys kept beside its own, and under each kind's key
    the objects of that kind it returns."""
    things = Things()
    things.add("batch", batch.name, status=batch.status, **{k: v for k, v in legacy.items() if k != "status"})
    kept = _tasks(root, batch, things)
    _reviews(root, batch, kept, things)
    if batch.status == "building":
        _spent(root, batch, things)
    out = dict(things.of("batch")[0])
    for kind, (key, _, _) in FORM.items():
        if key is not None:
            out[key] = things.of(kind)
    return out

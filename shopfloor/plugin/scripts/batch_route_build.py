"""The routing decisions of batches.run's entry, resume, build, repair, finish, park and abandon lines (decision 0193,
batches r261, r264, r271, r290, r325-r328, r330-r332, r337, r348, r354, r356-r358, r361-r366, r369, r370, r386, r394): one function a
transition line, registered with its requirement id (`decides`) on the graph node it leaves, the operation outcome it
holds and the refusal reason it holds, if any. Called by `work batch route` (batch_route) with the node run (`Run`): the
batch, the task or item it names and the node's reply. A function returns every next request its line makes, each
`request` naming every thing its operation takes, or None where its line's precondition does not hold; an exit line
returns the run's end (`ends`). A precondition reads the batch through batch_queries, the queries `work batch next`
shares."""
from dataclasses import dataclass, field

import backlog_chore
import batch_changelog
import batch_driver
import batch_git
import batch_queries
import batch_refusals
import batch_tasks

DECISIONS = []      # every Decision, in the order registered


@dataclass(frozen=True)
class Decision:
    node: str           # the graph node the transition leaves: its operation, `<service>.<operation>`
    outcome: str        # the operation outcome it holds (None: the run's entry, requested by the person)
    reason: str         # the refusal reason it holds, or None for any
    line: str           # the requirement id of its transition line
    reaches: str        # the operation of the graph node it reaches (None: an exit)
    precondition: bool  # whether its line holds a precondition (a While) the function reads
    decide: object = field(compare=False, default=None)
    exit: str = None    # of an exit line: the exit node, the outcome of batches.run it ends the run with


@dataclass
class Run:
    """A node run routed: its batch (batch_plan's), the task, item and finding it names, and its reply (`reply`)."""
    root: object
    batch: object
    task: object = None
    item: str = None
    finding: str = None
    reasons: list = field(default_factory=list)
    names: list = field(default_factory=list)
    text: str = ""
    reply: str = None   # the file holding the node's reply

    def kept_change(self, branch=None):
        """The kept change the reply names (`kept change:<sha>`), else the short sha of `branch`'s head, the change
        kept on it (None where git reads none)."""
        named = next((n.split(":", 1)[1].strip() for n in self.names if n.startswith("kept change:")), None)
        if named or not branch:
            return named
        try:
            return batch_git.git(self.root, "rev-parse", "--short", branch).stdout.strip() or None
        except batch_git.GitFailed:
            return None


def decides(node, outcome, line, reaches, reason=None, precondition=False, exit=None):
    """Register the function as the routing decision of the transition line `line` (of an exit line, `exit` its exit
    node: the outcome of batches.run it ends the run with)."""
    def mark(fn):
        DECISIONS.append(Decision(node, outcome, reason, line, reaches, precondition, fn, exit))
        return fn
    return mark


def request(operation, **things):
    """A next request of `operation` holding `things` (keyword `batch_brief` the thing `batch brief`)."""
    return {"operation": operation, **{k.replace("_", " "): v for k, v in things.items()}}


def ends(outcome, reason=None, names=()):
    """The run's end: its outcome, the reason it is refused with and, where it names any, what the refusal names
    (`scenario:<id>`, r372, r373)."""
    return {"ends": dict({"outcome": outcome, "reason": reason}, **({"names": list(names)} if names else {}))}


def repair(run, task, **things):
    """A request of implementers.repair of `task` holding `things`, and of what they leave out the things its operation
    takes (r361-r366): no scenario and no failure, the task's refused finishes in a row (the count `work batch done`
    keeps) and the batch brief, where `work batch start` writes it."""
    held = {"scenario": [], "failure": [], "batch_brief": str(batch_driver.path(run.root, run.batch.name)),
            "refused_finish": batch_refusals.kept(run.root, "%s-%s" % (run.batch.name, task.task))["count"]}
    return request("implementers.repair", batch=run.batch.name, task=task.task, item=task.item, **dict(held, **things))


def _task(run):
    return {"task": run.task.task, "item": run.task.item}


def question(run):
    """The question an open question asks: the reply's question, else its text."""
    return next((n.split(":", 1)[-1] for n in run.names if n.startswith("question:")), None) or run.text.strip()


def _park(run, asked):
    return [request("batches.park", batch=run.batch.name, item=run.task.item, question=asked)]


@decides("batches.run", None, "batches#r325", "batches.resume", precondition=True)
def entry_building(run):
    """r325: a building batch run resumes the batch."""
    return [request("batches.resume", batch=run.batch.name)] if run.batch.status == "building" else None


@decides("batches.run", None, "batches#r326", "batches.brief", precondition=True)
def entry_in_review(run):
    """r326: a batch run in review briefs the batch, the brief of its review."""
    return [request("batches.brief", batch=run.batch.name)] if run.batch.status == "in-review" else None


@decides("batches.run", None, "batches#r354", None, precondition=True, exit="done")
def entry_awaiting_merge(run):
    """r354: a batch run awaiting its merge, with its proposed change, ends the run done at once, naming the proposed
    change (`proposed change:<pull request>`)."""
    if run.batch.status != "awaiting-merge" or not run.batch.pull_request:
        return None
    return ends("done", names=["proposed change:%s" % run.batch.pull_request])


def _running(run):
    """The running tasks of the batch, while it is `building` (none otherwise)."""
    if run.batch.status != "building":
        return []
    return [t for t in batch_queries.tasks(run.root, run.batch) if t.status == "running"]


@decides("batches.resume", "done", "batches#r369", "implementers.build", precondition=True)
def build_running(run):
    """r369: a resumed building batch builds every running task whose item holds a requirement or a chore with the
    batch brief."""
    running = [t for t in _running(run) if not batch_queries.nothing_to_build(run.root, t)]
    if not running:
        return None
    brief = str(batch_driver.path(run.root, run.batch.name))
    return [request("implementers.build", batch=run.batch.name, task=t.task, item=t.item, branch=t.branch,
                    batch_brief=brief) for t in running]


@decides("batches.resume", "done", "batches#r370", "batches.finish", precondition=True)
def finish_unbuildable(run):
    """r370: a resumed building batch finishes every running task whose item holds no requirement and no chore (only
    model lines or terms, which the batch's opening already wrote), with no build asked, as `work batch advance` does
    (r368)."""
    nothing = [t for t in _running(run) if batch_queries.nothing_to_build(run.root, t)]
    return [request("batches.finish", batch=run.batch.name, task=t.task, item=t.item) for t in nothing] or None


@decides("batches.resume", "done", "batches#r394", "batches.submit", precondition=True)
def submit_resumed(run):
    """r394: a resumed building batch whose every task of an item still in it is done is submitted, none of its `fix
    now` findings open: one no commit cites is corrected first (batch_route_review, r395)."""
    return None if batch_queries.unfixed(run.root, run.batch) else _submit(run)


@decides("implementers.build", "done", "batches#r264", "batches.finish")
def finish_built(run):
    """r264: a task built is finished."""
    return [request("batches.finish", batch=run.batch.name, **_task(run))]


@decides("implementers.build", "refused", "batches#r330", "batches.park", reason="open question")
def park_unbuilt(run):
    """r330: the item of a task whose build is refused with an open question is parked with the question."""
    return _park(run, question(run))


@decides("implementers.repair", "done", "batches#r261", "batches.finish")
def finish_repaired(run):
    """r261: a task repaired is finished again."""
    return [request("batches.finish", batch=run.batch.name, **_task(run))]


@decides("implementers.repair", "refused", "batches#r331", "batches.park", reason="open question")
def park_unrepaired(run):
    """r331: the item of a task whose repair is refused with an open question is parked with the question."""
    return _park(run, question(run))


@decides("implementers.correct", "refused", "batches#r332", "batches.park", reason="open question")
def park_uncorrected(run):
    """r332: the item a review finding cites, whose correction is refused with an open question, is parked with the
    question."""
    return [request("batches.park", batch=run.batch.name, item=run.item, question=question(run))]


def _failed(run, names):
    """The run's end refused, with the agent's own reason, naming what its failed request was about (r356-r358)."""
    return ends("refused", "; ".join(run.reasons) or None, names)


@decides("implementers.build", "failed", "batches#r356", None, exit="refused")
def failed_build(run):
    """r356: a task whose build fails ends the run refused, naming the task."""
    return _failed(run, ["task:%s" % run.task.task])


@decides("implementers.repair", "failed", "batches#r357", None, exit="refused")
def failed_repair(run):
    """r357: a task whose repair fails ends the run refused, naming the task."""
    return _failed(run, ["task:%s" % run.task.task])


@decides("implementers.correct", "failed", "batches#r358", None, exit="refused")
def failed_correction(run):
    """r358: a review finding whose correction fails ends the run refused, naming the review finding."""
    return _failed(run, ["review finding:%s" % run.finding])


def _submit(run):
    """The join of r327, r328, r394: the batch submitted once it is `building`, holds an item still `in-batch` and
    every task of such an item is done; a parked item's tasks are not waited for."""
    if not batch_queries.all_done(run.batch, batch_queries.tasks(run.root, run.batch)):
        return None
    return [request("batches.submit", batch=run.batch.name)]


@decides("batches.finish", "done", "batches#r327", "batches.submit", precondition=True)
def submit_finished(run):
    """r327: a building batch whose every task of an item still in it is done when a task is finished is submitted."""
    return _submit(run)


def _refusals(run):
    return batch_refusals.kept(run.root, "%s-%s" % (run.batch.name, run.task.task))


REPAIRED = (("batches#r362", backlog_chore.BREAKING), ("batches#r363", backlog_chore.OUTSIDE),
            ("batches#r364", batch_tasks.TOUCHING), ("batches#r365", batch_tasks.LAID),
            ("batches#r366", batch_tasks.OVER), ("batches#r361", batch_tasks.BREAKING),
            ("batches#r386", batch_changelog.RETIRED))
NAMED = ("file:", "Python file:", "changelog entry:")     # a refusal's names of the files the repair takes
SCENARIO, FAILURE = "scenario:", "failure:"     # a refusal's names of a failed test and of its failure, in order


def _repairs(reason):
    """r361-r366, r386: a task whose finish is refused for its change, with `reason`, at most twice in a row (as `work
    batch done` keeps the count) is repaired, with the count, the batch brief, the files the refusal names (its
    changelog entry too, r386), each scenario that broke and its failure (a failed test never given as a file) and the
    task's branch; a refusal with another reason (bad usage, a broken command) takes none of these transitions."""
    def repaired(run):
        if _refusals(run)["count"] >= batch_refusals.PARK_AT:
            return None
        def named(prefixes):
            return [n.split(":", 1)[1].strip() for n in run.names if n.startswith(prefixes)]
        return [repair(run, run.task, file=named(NAMED), scenario=named(SCENARIO), failure=named(FAILURE),
                       branch=run.task.branch, kept_change=run.kept_change(run.task.branch))]
    repaired.__name__ = "repair_%s" % reason.replace(" ", "_")
    return repaired


for _line, _reason in REPAIRED:
    decides("batches.finish", "refused", _line, "implementers.repair", reason=_reason, precondition=True)(
        _repairs(_reason))


@decides("batches.finish", "refused", "batches#r348", "implementers.repair", reason=batch_tasks.UNCITED,
         precondition=True)
def repair_uncited(run):
    """r348: a task whose finish is refused for its own kept change citing no item, at most twice in a row, is
    repaired with that kept change, the first its branch's first-parent line holds (batch_queries' `uncited`), and its
    branch; none while its branch holds no such kept change."""
    if _refusals(run)["count"] >= batch_refusals.PARK_AT:
        return None
    bare = batch_queries.uncited(run.root, run.batch, [run.task])
    if not bare:
        return None
    return [repair(run, run.task, file=[], branch=run.task.branch, kept_change=bare[0][1].split()[0])]


@decides("batches.finish", "refused", "batches#r290", "batches.park", precondition=True)
def park_refused(run):
    """r290: the item of a task whose finish is refused a third time in a row is parked, its question the reason."""
    found = _refusals(run)
    if found["count"] < batch_refusals.PARK_AT:
        return None
    why = found["reason"] or "; ".join(run.reasons)
    return _park(run, batch_refusals.question(run.task.task, found["count"], why))


@decides("batches.park", "done", "batches#r271", "batches.abandon", precondition=True)
def abandon_parked(run):
    """r271: a building batch whose every item is parked is abandoned."""
    if run.batch.status != "building" or not batch_queries.parked(run.root, run.batch):
        return None
    return [request("batches.abandon", batch=run.batch.name)]


@decides("batches.park", "done", "batches#r328", "batches.submit", precondition=True)
def submit_parked(run):
    """r328: a building batch whose every task of an item still in it is done when an item is parked is submitted."""
    return _submit(run)


@decides("batches.abandon", "done", "batches#r337", None, exit="refused")
def abandoned(run):
    """r337: a batch abandoned ends its run refused, naming the `batch abandoned` reason."""
    return ends("refused", "batch abandoned")

"""The routing decisions of batches.run's submit, brief, review, conclude and correct lines (decision 0193, i1381,
batches r267, r269, r284, r285, r287, r311, r312, r334): one function a transition line, registered with
batch_route_build's `decides` beside the entry, build, repair, finish and park lines. A refused submit's repairs are the
ones `work batch next`'s `fix task` names, through the queries it shares (batch_queries): every task of the later of two
conflicting tasks' item, with the files and the earlier task's branch (r311), and every task whose branch holds a kept
change citing no item, with that kept change and its branch (r334). A concluded review's open `fix now` findings no
commit cites are corrected (r312); one that leaves none open ends the run done, its exit node (r287)."""
import batch_findings
import batch_queries
from batch_route_build import decides, ends, request

CONFLICTING, UNCITED = "conflicting kept change", "kept change citing no item"     # batch_review's refusals


@decides("batches.submit", "done", "batches#r284", "batches.brief")
def brief_submitted(run):
    """r284: a batch submitted, its proposed change opened, is briefed."""
    return [request("batches.brief", batch=run.batch.name)]


@decides("batches.brief", "done", "batches#r285", "reviews.review")
def review_briefed(run):
    """r285: a batch briefed has its proposed change, the batch's pull request, reviewed."""
    return [request("reviews.review", batch=run.batch.name, change=run.batch.pull_request or run.batch.branch)]


@decides("reviews.review", "done", "batches#r267", "reviews.conclude")
def conclude_reviewed(run):
    """r267: a review returned, the reviewer's reply, is concluded with its batch."""
    return [request("reviews.conclude", batch=run.batch.name, review=run.reply)]


@decides("reviews.conclude", "done", "batches#r312", "implementers.correct", precondition=True)
def correct_concluded(run):
    """r312: a concluded review whose batch has open `fix now` findings no commit cites corrects every one of them."""
    found = batch_queries.unfixed(run.root, run.batch) if run.batch.status == "building" else []
    if not found:
        return None
    return [request("implementers.correct", batch=run.batch.name, review_finding=f.fid, item=f.item,
                    branch=next((t.branch for t in run.batch.tasks if t.item == f.item), None)) for f in found]


@decides("reviews.conclude", "done", "batches#r287", None, precondition=True, exit="done")
def concluded(run):
    """r287: a concluded review that leaves its batch's proposed change with no open `fix now` finding ends the run
    done."""
    if not run.batch.pull_request or batch_findings.open_findings(run.root, run.batch.name):
        return None
    return ends("done")


@decides("implementers.correct", "done", "batches#r269", "batches.submit")
def submit_corrected(run):
    """r269: a review finding corrected has its batch submitted again."""
    return [request("batches.submit", batch=run.batch.name)]


@decides("batches.submit", "refused", "batches#r311", "implementers.repair", reason=CONFLICTING, precondition=True)
def repair_conflicting(run):
    """r311: every task of the later of two conflicting tasks' item is repaired with the files they conflict on and
    the earlier task's branch, its kept change the later task's branch's."""
    clash = batch_queries.conflict(run.root, batch_queries.tasks(run.root, run.batch))
    if clash is None:
        return None
    later, earlier, files = clash
    kept = run.kept_change(later.branch)
    return [request("implementers.repair", batch=run.batch.name, task=t.task, item=t.item, file=list(files),
                    branch=earlier.branch, kept_change=kept)
            for t in batch_queries.tasks(run.root, run.batch) if t.item == later.item]


@decides("batches.submit", "refused", "batches#r334", "implementers.repair", reason=UNCITED, precondition=True)
def repair_uncited(run):
    """r334: every task whose branch holds a kept change citing no item is repaired with that kept change, its short
    sha, and the task's branch."""
    bare = batch_queries.uncited(run.root, run.batch, batch_queries.tasks(run.root, run.batch))
    if not bare:
        return None
    return [request("implementers.repair", batch=run.batch.name, task=t.task, item=t.item, file=[], branch=t.branch,
                    kept_change=kept.split()[0]) for t, kept in bare]

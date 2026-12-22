"""The routing decisions of batches.run's submit, brief, review, conclude and correct lines (decision 0193,
i1381, i1820, batches r267, r284, r285, r287, r312, r339, r341-r344, r351, r359, r360, r373, r402-r404, r412, r460,
r461, r555, r570, i1361, i1397, i1403, i1417, i1483, i1486, i1490, i1560): one function a transition line,
registered with batch_route_build's `decides`. A refused submit's repairs are named through batch_queries: every task
of the later of two conflicting tasks' item, with the files and the earlier task's branch (r341), and only the task whose own kept change cites no item, with that kept change and its
branch (r342), or, when no task has it of its own, every task whose branch holds it: one whose own line merges
another task's branch with that branch, to merge it again as it now stands (r359), one whose line merges none with
its own (r360), while the batch's submit is refused at most twice in a row for one reason (`work batch review` keeps
the count, r511); at the third the item they name is parked, naming the reason (r343, r339, r351). A submit refused
for a breaking scenario repairs every task of each item whose scenario broke (batch_broken's `tasks_of`, r344); when
no item's scenario broke, it repairs, while the submit is refused at most once in a row, each task in whose own workspace
the scenario breaks, as `work batch review` ran it there (batch_broken's `alone`, r460), or, for one that breaks in no
task's own, the last task, with the batch's branch (r461), and the run ends refused, naming each scenario, at the second
refusal in a row (r373). A concluded review's open `fix now` findings no commit cites are corrected (r312), as a resumed
batch's are once its every task is done (r412), or the last task finished (r402) or an item parked (r403), but the ones whose correction is under way: every correction requested is kept (batch_corrections, r404), the one thing routing
writes. The end of one submits the batch (r555), or first finishes its item's task an amendment set running, once no
other correction of the item is under way (r570). A concluded review that leaves none open ends the run done (r287)."""
import batch_broken
import batch_corrections
import batch_findings
import batch_queries
import batch_refusals
from batch_route_build import decides, ends, repair, request

CONFLICTING, UNCITED = "conflicting kept change", "kept change citing no item"     # batch_review's refusals
BREAKING = "breaking scenario"
AGAIN = 2     # a breaking scenario of no item's refused submits in a row at which the run is refused (r373)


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
    return _corrections(run) if run.batch.status == "building" else None


@decides("batches.resume", "done", "batches#r412", "implementers.correct", precondition=True)
def correct_resumed(run):
    """r412: a resumed building batch whose every task of an item still in it is done and that has open `fix now`
    findings on such items no commit cites corrects every one of them; with none it is submitted (batch_route_build, r411)."""
    return _corrections(run) if _all_done(run) else None


@decides("batches.finish", "done", "batches#r402", "implementers.correct", precondition=True)
def correct_finished(run):
    """r402: a building batch whose every task of an item still in it is done when a task is finished corrects every
    open `fix now` finding no commit cites and with no correction under way."""
    return _corrections(run, again=False) if _all_done(run) else None


@decides("batches.park", "done", "batches#r403", "implementers.correct", precondition=True)
def correct_parked(run):
    """r403: one whose every task of an item still in it is done when an item is parked corrects them likewise."""
    return _corrections(run, again=False) if _all_done(run) else None


def _all_done(run):
    return batch_queries.all_done(run.batch, batch_queries.tasks(run.root, run.batch))


def _corrections(run, again=True):
    """A correction of every open `fix now` finding no commit cites, on its item's branch, or None (r312, r412), each
    kept as under way (r404); with `again` false, only of those with none kept yet (r402, r403)."""
    found = batch_queries.unfixed(run.root, run.batch)
    if not found:
        return None
    new = batch_corrections.claim(run.root, run.batch.name, [f.fid for f in found])
    return [request("implementers.correct", batch=run.batch.name, review_finding=f.fid, item=f.item,
                    branch=next((t.branch for t in run.batch.tasks if t.item == f.item), None), answer=None)
            for f in found if again or f.fid in new] or None


@decides("reviews.conclude", "done", "batches#r287", None, precondition=True, exit="done")
def concluded(run):
    """r287: a concluded review that leaves its batch's proposed change with no open `fix now` finding ends the run
    done."""
    if not run.batch.pull_request or batch_findings.open_findings(run.root, run.batch.name):
        return None
    return ends("done")


@decides("implementers.correct", "done", "batches#r555", "batches.submit", precondition=True)
def submit_corrected(run):
    """r555: a review finding corrected has its batch submitted again, the task of the item it cites `done`."""
    return [request("batches.submit", batch=run.batch.name)] if run.task.status == "done" else None


@decides("implementers.correct", "done", "batches#r570", "batches.finish", precondition=True)
def finish_corrected(run):
    """r570: one whose item's task an amendment set `running` has it finished, no other agent correcting in its tree."""
    if run.task.status != "running" or batch_queries.correcting(run.root, run.batch, run.task.item, run.finding):
        return None
    return [request("batches.finish", batch=run.batch.name, task=run.task.task, item=run.task.item)]


@decides("batches.submit", "refused", "batches#r511", None)
def kept_refused(run):
    """r511: the refused submit is kept by `work batch review` as it refuses; routing takes no request of it."""


def _refusals(run):
    """{"reason", "count"} of the batch's refused submits in a row, as `work batch review` keeps them (r511)."""
    return batch_refusals.kept(run.root, batch_refusals.submit_key(run.batch.name))


def repairing(run):
    """Whether the batch's submit is refused at most twice in a row (r341, r342): its repairs hold."""
    return _refusals(run)["count"] < batch_refusals.PARK_AT


def _conflict(run):
    """(the later task, the earlier one, the files) of the batch's first two conflicting tasks, or None."""
    return batch_queries.conflict(run.root, batch_queries.tasks(run.root, run.batch))


@decides("batches.submit", "refused", "batches#r341", "implementers.repair", reason=CONFLICTING, precondition=True)
def repair_conflicting(run):
    """r341: while the batch's submit is refused at most twice in a row, every task of the later of two conflicting
    tasks' item is repaired with the files they conflict on and the earlier task's branch, its kept change the later
    task's branch's."""
    clash = _conflict(run) if repairing(run) else None
    if clash is None:
        return None
    later, earlier, files = clash
    kept = run.kept_change(later.branch)
    return [repair(run, t, file=list(files), branch=earlier.branch, kept_change=kept)
            for t in batch_queries.tasks(run.root, run.batch) if t.item == later.item]


@decides("batches.submit", "refused", "batches#r342", "implementers.repair", reason=UNCITED, precondition=True)
def repair_uncited(run):
    """r342: while the batch's submit is refused at most twice in a row, only the task whose own kept change cites no
    item is repaired, with that kept change, its short sha, and the task's branch; a task whose branch merged it is
    not."""
    bare = batch_queries.uncited(run.root, run.batch, batch_queries.tasks(run.root, run.batch)) if repairing(
        run) else None
    if not bare:
        return None
    return [repair(run, t, file=[], branch=t.branch, kept_change=kept.split()[0]) for t, kept in bare]


def park(run, items):
    """The items `items` parked, each with the reason the batch's submit was refused three times in a row."""
    found = _refusals(run)
    why = found["reason"] or "; ".join(run.reasons)
    return [request("batches.park", batch=run.batch.name, item=item,
                    question=batch_refusals.question(run.batch.name, found["count"], why, "work batch review"))
            for item in dict.fromkeys(items)]


@decides("batches.submit", "refused", "batches#r343", "batches.park", reason=CONFLICTING, precondition=True)
def park_conflicting(run):
    """r343: the later of two conflicting tasks' item is parked, naming the reason, when the batch's submit is refused
    a third time in a row."""
    clash = None if repairing(run) else _conflict(run)
    return park(run, [clash[0].item]) if clash else None


@decides("batches.submit", "refused", "batches#r339", "batches.park", reason=UNCITED, precondition=True)
def park_uncited(run):
    """r339: the item of the task whose own kept change cites no item is parked, naming the reason, when the batch's
    submit is refused a third time in a row."""
    bare = None if repairing(run) else batch_queries.uncited(run.root, run.batch,
                                                                batch_queries.tasks(run.root, run.batch))
    return park(run, [t.item for t, _ in bare]) if bare else None


def _held(run):
    """Every task whose branch holds a kept change no task has of its own and citing no item of the batch (r359, r360)."""
    return batch_queries.held_uncited(run.root, run.batch, batch_queries.tasks(run.root, run.batch))


def _repairs(run, through):
    """The repairs of every task `_held` gives: `through`, of one whose own line merges another task's branch, with that
    branch (r359), else, of one whose line merges none, with its own (r360)."""
    bare = _held(run) if repairing(run) else None
    held = batch_queries.tasks(run.root, run.batch)
    found = []
    for t, kept in bare or []:
        other = batch_queries.merged_task(run.root, run.batch, t, held)
        if (other is not None) == through:
            found.append(repair(run, t, file=[], branch=other.branch if other else t.branch,
                                kept_change=kept.split()[0]))
    return found or None


@decides("batches.submit", "refused", "batches#r359", "implementers.repair", reason=UNCITED, precondition=True)
def repair_merged_uncited(run):
    """r359: while the batch's submit is refused at most twice in a row, a task whose branch holds a kept change that
    no task has of its own and that cites no item of the batch, and whose own line merges another task's branch, is
    repaired with that kept change and the other task's branch, to merge it again as it now stands."""
    return _repairs(run, True)


@decides("batches.submit", "refused", "batches#r360", "implementers.repair", reason=UNCITED, precondition=True)
def repair_held_uncited(run):
    """r360: while the batch's submit is refused at most twice in a row, every task whose branch holds a kept change
    that no task has of its own and that cites no item of the batch, and whose own line merges no task's branch, is
    repaired, with that kept change and its own branch."""
    return _repairs(run, False)


@decides("batches.submit", "refused", "batches#r351", "batches.park", reason=UNCITED, precondition=True)
def park_held_uncited(run):
    """r351: the item of every task whose branch holds a kept change that no task has of its own and that cites no
    item of the batch is parked, naming the reason, when the batch's submit is refused a third time in a row."""
    bare = None if repairing(run) else _held(run)
    return park(run, [t.item for t, _ in bare]) if bare else None


def _broken(run):
    """The scenarios the refused submit names (`scenario:<id>`), else the failed ids `work batch review` kept."""
    named = [n.split(":", 1)[1] for n in run.names if n.startswith("scenario:")]
    return named or batch_broken.failed(run.root, run.batch)


@decides("batches.submit", "refused", "batches#r344", "implementers.repair", reason=BREAKING, precondition=True)
def repair_breaking(run):
    """r344: while a scenario of an item in the batch breaks, every task of each such item is repaired, with the
    test files of the scenarios that broke and its own branch."""
    held = batch_queries.tasks(run.root, run.batch)
    items = {t.item for t in batch_broken.tasks_of(run.root, run.batch, held)}
    if not items:
        return None
    broke = _broken(run)
    files = list(dict.fromkeys(i.partition("::")[0] for i in broke))
    return [repair(run, t, file=files, scenario=broke, branch=t.branch, kept_change=run.kept_change(t.branch))
            for t in held if t.item in items]


def _no_item_broke(run):
    """Whether a scenario broke and no scenario of an item in the batch did (r373, r460, r461): the scenarios that broke."""
    if batch_broken.task_of(run.root, run.batch, batch_queries.tasks(run.root, run.batch)) is not None:
        return []
    return _broken(run)


def _breaking_again(run):
    """Whether the batch's submit is refused at least twice in a row (r373): the repair of its failure did not fix it."""
    return _refusals(run)["count"] >= AGAIN


def _repair_for(run, task, broke, branch):
    """A repair of `task` for the scenarios `broke`, each with its failure as the refusal names it, with `branch`."""
    failures = [n.split(":", 1)[1].strip() for n in run.names if n.startswith("failure:")]
    said = dict(zip(_broken(run), failures, strict=False))
    return repair(run, task, file=[], scenario=broke, failure=[said[i] for i in broke if i in said], branch=branch,
                  kept_change=run.kept_change(task.branch))


@decides("batches.submit", "refused", "batches#r461", "implementers.repair", reason=BREAKING, precondition=True)
def repair_together(run):
    """r461: while the batch's submit is refused at most once in a row and no scenario of an item in the batch breaks,
    the batch's last task is repaired for the scenarios that break in no task's own workspace, with the batch's branch.
    Registered before r460's, so that a last task both repair keeps the batch's branch (batch_route's `merged`)."""
    held, broke = batch_queries.tasks(run.root, run.batch), _no_item_broke(run)
    if not held or not broke or _breaking_again(run):
        return None
    own = {i for tests in batch_broken.alone(run.root, run.batch).values() for i in tests}
    together = [i for i in broke if i not in own]
    return [_repair_for(run, held[-1], together, run.batch.branch)] if together else None


@decides("batches.submit", "refused", "batches#r460", "implementers.repair", reason=BREAKING, precondition=True)
def repair_alone(run):
    """r460: while the batch's submit is refused at most once in a row and no scenario of an item in the batch breaks,
    each task in whose own workspace a scenario breaks, and no other, is repaired for it, with its own branch."""
    broke = _no_item_broke(run)
    if not broke or _breaking_again(run):
        return None
    own = batch_broken.alone(run.root, run.batch)
    mine = [(t, [i for i in broke if i in own.get(t.task, ())]) for t in batch_queries.tasks(run.root, run.batch)]
    return [_repair_for(run, t, tests, t.branch) for t, tests in mine if tests] or None


@decides("batches.submit", "refused", "batches#r373", None, reason=BREAKING, precondition=True, exit="refused")
def refuse_breaking(run):
    """r373: while the batch's submit is refused at least twice in a row and no scenario of an item in the batch
    breaks, the run ends refused, naming each scenario that broke."""
    broke = _no_item_broke(run)
    if not broke or not _breaking_again(run):
        return None
    return ends("refused", BREAKING, ["scenario:%s" % i for i in broke])

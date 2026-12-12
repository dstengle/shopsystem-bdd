"""`work batch advance <batch>` (b1002, b1005, batches r211-r222): the batches service's advance. Every step of a batch
that needs no subagent and no judgement is taken, one after another, through the batch's own commands, and the first
step that does is returned as `work batch next` returns it (batch_next's `poll`), so that a driver asks once where it
asked the poll and ran its command step by step.

The steps taken (`ACTIONS`): `prepare task` (`work batch resume`), `finish task` (`work batch done` of its task),
`submit batch` (`work batch review`), and `review change` with no brief at the batch branch's head, a branch moved since
its brief included (`work batch brief`, b1005), or with a reply that follows the brief at the head (`work batch
reviewed`): the reply is a transcript of pr-reviewer whose prompt names the brief, started after it and finished
(review_reply's `found`), or a findings file written after the brief that holds text. A step that needs a subagent
(`build task`, `review change` with its brief at the head written and no reply that follows it, `fix finding`) or a
judgement (`fix task`, `look at failure`, `park item`, `abandon batch`) or `stop` is returned. A command the service
runs that is refused is not run again: the step polled after it is returned with the refusal (`refused`), and of `finish
task` with the tests its refused run failed, kept by batch_rerun (`failed tests`), the scenario that breaks in the
task's workspace. Each step taken is returned under `steps taken`, as `<instruction>: <command>`.

An implementer that refuses to build or repair a task with an open question (batches r330, r331, i1243), or to correct a
review finding (r332, i1246), has the driver park the item: the question given (`--question <task or item> <text>`)
parks the task's item, or the finding's item, (`work batch park`) before any other step, taken as `park item`. A
task whose finish is refused for one reason a third time in a row (batches r289, r290, i1330), as `work batch done`
keeps the count (r291), has its item parked
by the advance, the reason its question (batch_refusals), taken as `park item`; before, the refusal is returned with
`refused finishes`, the count in a row, for the driver to repair the task. A
building batch every item of which is parked (`abandon batch`, r271) needs no judgement: the advance abandons it
(`work batch abandon`).

`work batch run <batch>` (batches.run, r337, r325, r326) is the advance whose response is the run's: returned with the batch
step while the batch builds or is in review, done once it stops `awaiting-merge` (its review concluded with no finding
to fix now), naming its proposed change (`proposed change:<pull request>`, r354), refused, `batch abandoned`, once it
stops abandoned. With `--program-driver` the run is batch_program's, but for a batch it has nothing to do on. The run
holds its batch by a driving run (batch_driving, r413-r417), which its content names (`driving run`) for the driver to
end once it stops."""

import batch_brief
import batch_driving
import batch_findings
import batch_next
import batch_plan
import batch_refusals
import batch_rerun
import review_reply
from batch_git import git
from plumbing.domain_envelope import Response, error
from plumbing.shop_files import Refused

LIMIT = 100        # steps taken at most in one advance: a batch of many tasks takes a few of each


def _folder(root, name):
    batch = batch_plan.find(root, name)
    return batch, batch_findings.scratch(root, batch.name, len(batch_findings.reviews(root, batch.name)) + 1)


def replied(root, name):
    """Whether the next review's brief has a reply that follows it: a findings file that holds text, written after the
    brief, or pr-reviewer's transcript naming the brief, started after it and finished (review_reply's `found`)."""
    _, where = _folder(root, name)
    brief, findings = where / "brief.md", where / "findings.md"
    if not brief.is_file():
        return False
    if findings.is_file() and findings.stat().st_mtime_ns >= brief.stat().st_mtime_ns and findings.read_text(
            encoding="utf-8", errors="replace").strip():
        return True
    return review_reply.found(root, brief) is not None


def briefed(root, name):
    """Whether the next review's brief is written at the batch branch's head."""
    batch, where = _folder(root, name)
    brief = where / "brief.md"
    if not brief.is_file():
        return False
    try:
        return batch_brief.head_of(brief) == git(root, "rev-parse", batch.branch).stdout.strip()
    except Refused:
        return False


def _resume(root, name, step):
    import batch_tasks
    batch_tasks.resume(root, name)
    return "shop work batch resume %s" % name


def _done(root, name, step):
    import batch_tasks
    task = step["task"]["task"]
    batch_tasks.done(root, name, task)        # its refused finishes forgotten by it (batch_refusals, r292)
    return "shop work batch done %s %s" % (name, task)


def _refused(root, name, step, refusal, taken, counted):
    """The refused finishes in a row of the step's task, which `work batch done` kept with their reason (r289-r291):
    at the third for one reason, the task's item parked with the reason, taken as `park item`, and None returned for
    the advance to go on; else the refusal, the task repaired by the driver."""
    if step["instruction"] != "finish task" or not step["task"]:
        return refusal
    key = "%s-%s" % (step["batch"], step["task"]["task"])
    found = batch_refusals.kept(root, key)
    why, n = found["reason"] or batch_refusals.reason(refusal, batch_rerun.kept(root, key)), found["count"]
    counted["refused finishes"] = n
    if n < batch_refusals.PARK_AT:
        return refusal
    try:
        taken.append("park item: %s" % _park(root, name, step["task"]["task"],
                                             batch_refusals.question(step["task"]["task"], n, why)))
    except Refused as cannot:
        return "%s\n%s" % (refusal, cannot)
    batch_refusals.forget(root, key)
    return None


def _review(root, name, step):
    import batch_review
    alone = batch_review.review(root, name)[1]
    return "shop work batch review %s%s" % (name, "".join("; succeeded alone: %s" % t for t in alone))


def _reviewed(root, name, step):
    import batch_reviewed
    review = batch_reviewed.reviewed(root, name)
    return "shop work batch reviewed %s%s" % (name, "".join("; %s" % n for n in batch_reviewed.notices(review)))


def _brief(root, name, step):
    batch_brief.brief(root, name)
    return "shop work batch brief %s" % name


def _abandon(root, name, step):
    import batch_close
    batch_close.abandon(root, name)
    return "shop work batch abandon %s" % name


def _park(root, name, task, question):
    """The item of the task `task` (a task's id, or an item of the batch: a finding's) parked with the question."""
    import batch_tasks
    batch = batch_plan.find(root, name)
    found = next((t for t in batch.tasks if task in (t.task, t.item)), None)
    if found is None:
        raise Refused("work batch advance: %s has no task or item %s" % (batch.name, task))
    batch_tasks.park(root, name, found.item, question)
    return "shop work batch park %s %s --question %s" % (name, found.item, question)


def action(root, name, step):
    """The command the service runs for the step, or None when the step needs a subagent or a judgement."""
    instruction = step["instruction"]
    if instruction == "review change":
        if not briefed(root, name):
            return _brief
        return _reviewed if replied(root, name) else None
    return {"prepare task": _resume, "finish task": _done, "submit batch": _review,
            "abandon batch": _abandon}.get(instruction)


def advance(root, name, questions=()):
    """The batch step of the batch `name` that needs a subagent or a judgement, as `poll` returns it, after every
    step before it taken, each item of a task of `questions` ((task, question)) parked first; with the steps taken and
    the refusal of the last command run, if it was refused."""
    taken, refused, counted = [], None, {}
    for task, question in questions:
        try:
            taken.append("park item: %s" % _park(root, name, task, question))
        except Refused as why:
            refused = str(why)
    for _ in range(LIMIT):
        step = batch_next.poll(root, name)
        act = None if refused else action(root, name, step)
        if act is None:
            break
        try:
            taken.append("%s: %s" % (step["instruction"], act(root, name, step)))
        except Refused as why:
            refused = _refused(root, name, step, str(why), taken, counted)
    else:                       # the limit reached: the step as it now stands
        step = batch_next.poll(root, name)
    step["steps taken"] = taken
    step["refused"] = refused
    step["refused finishes"] = counted.get("refused finishes") if refused else None
    if refused and step["instruction"] == "finish task" and step["task"]:
        step["failed tests"] = batch_rerun.kept(root, "%s-%s" % (step["batch"], step["task"]["task"])) or None
    return step


def text(step):
    lines = ["taken: %s" % t for t in step["steps taken"]]
    if step["refused"]:
        lines.append("refused: %s" % step["refused"])
    return "".join(line + "\n" for line in lines) + batch_next.text(step)


def cmd_advance(args):
    found = advance(args.root, args.batch, getattr(args, "question", None) or ())
    if not args.json:
        print(text(found), end="")
    return Response("returned", found)


def ended(step, pull_request=None):
    """The run's response of the step the advance returned (batches r282, r337): done once it stops awaiting merge,
    naming its proposed change, `proposed change:<pull request>` (r354), where the batch has one."""
    if step["instruction"] == "stop" and step["status"] == "awaiting-merge":
        if pull_request:
            step["names"] = ["proposed change:%s" % pull_request]
        return Response("done", step)
    if step["instruction"] == "stop" and step["status"] == "abandoned":
        return Response("refused", step, [error("batch abandoned", ["batch:%s" % step["batch"]])])
    return Response("returned", step)


def cmd_run(args):
    held = batch_driving.take(args.root, batch_plan.find(args.root, args.batch), batch_driving.WORKFLOW)
    try:
        found = advance(args.root, args.batch)
    except BaseException:       # the run is over, with no driver left to end it
        if held:
            batch_driving.end(args.root, held)
        raise
    if held and batch_driving.holder(args.root, found["batch"]):      # none once the batch was abandoned
        found["driving run"] = held
    response = ended(found, batch_plan.find(args.root, found["batch"]).pull_request)
    if not args.json:
        print(text(found), end="")
        print("".join("named: %s\n" % n for n in found.get("names", [])), end="")
        print("driving run: %s\n" % found["driving run"] if "driving run" in found else "", end="")
    return response

"""`work batch run <batch>` without the graph runner (batches.run, r325, r326, r337, r423, i1630): the run's own path,
with no advance behind it. A building batch is resumed (`work batch resume`, r325) and one in review has the brief of
its next review written at its branch's head (`work batch brief`, r326); then where the batch stands, read from its
status (`step`, i1637: the poll of `work batch next` is retired), is the run's response: done once the batch awaits its
merge, naming its proposed change (`proposed change:<pull request>`, r354), refused, `batch abandoned`, once it is
abandoned (r282, r337), returned otherwise. No graph run is kept (r423). The run holds its batch by a driving run
(batch_driving, r413-r417), which its content names (`driving run`) for the driver to end once it stops."""

import batch_brief
import batch_driver
import batch_driving
import batch_findings
import batch_plan
import batch_queries
from batch_git import git
from plumbing.domain_envelope import Response, error
from plumbing.shop_files import Refused


def briefed(root, name):
    """Whether the next review's brief is written at the batch branch's head."""
    batch = batch_plan.find(root, name)
    brief = batch_findings.scratch(root, batch.name, len(batch_findings.reviews(root, batch.name)) + 1) / "brief.md"
    if not brief.is_file():
        return False
    try:
        return batch_brief.head_of(brief) == git(root, "rev-parse", batch.branch).stdout.strip()
    except Refused:
        return False


def entered(root, name):
    """The batch resumed while it builds, or its review briefed while it is in review and not yet briefed."""
    status = batch_plan.find(root, name).status
    if status == "building":
        import batch_tasks
        batch_tasks.resume(root, name)
    elif status == "in-review" and not briefed(root, name):
        batch_brief.brief(root, name)
    return step(root, name)


def step(root, name):
    """Where the batch `name` stands, as a dict: its batch, status, what is left of it (`instruction`: `build task`
    while it builds, `review change` while in review, else `stop`), its tasks of in-batch items, and the batch brief or
    the next review's folder that goes with it."""
    batch = batch_plan.find(root, name)
    instruction = {"building": "build task", "in-review": "review change"}.get(batch.status, "stop")
    tasks = [{"task": t.task, "item": t.item, "status": t.status, "branch": t.branch}
             for t in batch_queries.tasks(root, batch)] if instruction == "build task" else []
    folder = None
    if instruction == "review change":
        folder = str(batch_findings.scratch(root, batch, len(batch_findings.reviews(root, batch)) + 1).resolve())
    return {"batch": batch.name, "status": batch.status, "instruction": instruction, "tasks": tasks,
            "task": tasks[0] if tasks else None,
            "batch brief": str(batch_driver.path(root, batch.name)) if instruction == "build task" else None,
            "review folder": folder}


def text(found):
    """The step as lines, one `task:` line a task."""
    lines = ["%s %s: %s" % (found["batch"], found["status"], found["instruction"])]
    lines += ["task: %s %s (%s), branch %s" % (t["task"], t["item"], t["status"], t["branch"]) for t in found["tasks"]]
    lines += ["%s: %s" % (key, found[key]) for key in ("batch brief", "review folder") if found.get(key)]
    return "\n".join(lines) + "\n"


def ended(step, pull_request=None):
    """The run's response of the step (batches r282, r337): done once it stops awaiting merge, naming its proposed
    change, `proposed change:<pull request>` (r354), where the batch has one."""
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
        found = entered(args.root, args.batch)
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

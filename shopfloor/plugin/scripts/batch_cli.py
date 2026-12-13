"""The batches' commands of `work` (capability batches): `work batch <command>`'s parsers, what each prints, and their
dispatch, so that scripts/work stays small. An item is named by its label, a batch as `batch-<n>`, a task as
`t<k> <item label>` (design goal 10)."""
import json

import backlog_items
import batch_plan
from plumbing.shop_files import Refused


def add_parsers(sub):
    p = sub.add_parser("batch", help="build ready items together in a batch: one branch, one task an item, one pull request")
    cmds = p.add_subparsers(dest="batch_cmd", required=True)
    cmds.add_parser("start", help="pick the ready, unblocked, passing items in rank order and start a batch of them")
    s = cmds.add_parser("status", help="where a batch stands (default: the open one): its items and its tasks")
    s.add_argument("batch", nargs="?")
    s.add_argument("--json", action="store_true", help="print one JSON object instead of lines")
    s = cmds.add_parser("resume", help="give each pending task its worktree and print what each running task builds")
    s.add_argument("batch")
    s = cmds.add_parser("done", help="set a running task done, once its ids are built and the tests its change "
                                     "reaches pass in its worktree")
    s.add_argument("batch")
    s.add_argument("task")
    s = cmds.add_parser("park", help="set an item of the batch needs-input with its question; the rest carries on")
    s.add_argument("batch")
    s.add_argument("item")
    s.add_argument("--question", required=True)
    s.add_argument("--discard", action="store_true", help="discard the uncommitted changes of the item's worktree")
    s = cmds.add_parser("amend", help="lay an in-batch item's lines again on its batch's branch and its task's "
                                      "branch, after work line changed them")
    s.add_argument("item")
    s.add_argument("--finding", help="the open review finding f<m> the amendment fixes, cited by its commits")
    cmds.add_parser("merged", help="record the merge of a batch's pull request: its in-batch items delivered"
                    ).add_argument("batch")
    s = cmds.add_parser("abandon", help="abandon a batch: its pull request closed, its in-batch items ready again")
    s.add_argument("batch")
    s.add_argument("--discard", action="store_true", help="discard the uncommitted changes of its task worktrees")
    s = cmds.add_parser("review", help="merge the in-batch items into the batch branch, test, push and publish its pull request")
    s.add_argument("batch")
    s = cmds.add_parser("reviewed", help="record pr-reviewer's reply, read from its transcript (else the findings "
                                         "file): back to building, or awaiting-merge")
    s.add_argument("batch")
    s.add_argument("--reply", help="the transcript of the pr-reviewer dispatch, whose last text is its reply (default: "
                                   "the newest of the session's store whose prompt names the brief)")
    cmds.add_parser("brief", help="write the brief of the next review of a batch's pull request, for pr-reviewer"
                    ).add_argument("batch")
    cmds.add_parser("next", help="the next step of a batch for its driver: its instruction and the task, brief, "
                                 "review folder or finding it is about").add_argument("batch")
    s = cmds.add_parser("advance", help="take every step of a batch that needs no subagent and no judgement (resume, "
                                        "done, review, brief, reviewed, abandon), then print the first step that does, as next does")
    s.add_argument("batch")
    s.add_argument("--question", nargs=2, action="append", default=[], metavar=("TASK", "QUESTION"),
                   help="an implementer's open question on its task (or on a finding's item): the item parked with it "
                        "first (repeatable)")
    s = cmds.add_parser("run", help="run a batch (batches.run): resume it and take every step that needs no subagent and "
                                   "no judgement, then print the first step that does, as work batch advance does; done once "
                                   "the batch awaits its merge, refused once it is abandoned")
    s.add_argument("batch", help="the batch to run, as batch-<n>")
    s.add_argument("--graph-runner", action="store_true", help="take the batch to its end with batches.run's own "
                   "graph, compiled for the batch's base revision, and reply with the outcome the graph ends with; "
                   "it needs LangGraph installed")
    cmds.add_parser("end", help="end a driving run, as work batch run names it, whatever it ended with, so that another "
                                "may drive its batch").add_argument("driving_run", metavar="driving-run")
    s = cmds.add_parser("reopen", help="take a batch awaiting its merge back to building with the person's findings "
                                       "file, kept as a review")
    s.add_argument("batch")
    s.add_argument("--finding", required=True, help="the findings file of the person's comment on the pull request")
    import batch_route
    batch_route.add_parser(cmds)


def _item(root, name):
    try:
        return backlog_items.find(root, name)
    except Refused:
        return None


def task_label(root, task):
    item = _item(root, task.item)
    return "%s %s" % (task.task, backlog_items.label(item) if item else "%s (missing)" % task.item)


def status_text(root, batch):
    import batch_reviewed
    out = ["%s %s, base %s, pull request %s" % (batch.name, batch.status, batch.base, batch.pull_request or "-"),
           "plan: %s" % batch_plan.rel_of(root, batch.name)]
    if batch.pull_request:      # a batch with no pull request has no review to show (plan 4's lines kept)
        out.append(batch_reviewed.status_line(root, batch))
    for task in batch.tasks:
        item = _item(root, task.item)
        out.append("  %s %s" % (backlog_items.label(item), item.status) if item else "  %s missing" % task.item)
    out += ["  %s: %s, branch %s" % (task_label(root, t), t.status, t.branch) for t in batch.tasks]
    return "\n".join(out)


def as_json(root, batch):
    """The batch and its things in the read object form (batch_read_form, r301-r309), its plan's fields beside."""
    import batch_read_form
    import batch_reviewed
    legacy = {"name": batch.name, "base": batch.base, "pull_request": batch.pull_request,
              "plan": batch_plan.rel_of(root, batch.name), **batch_reviewed.as_json(root, batch)}
    return {"batch": batch_read_form.monitored(root, batch, legacy)}


def status(args):
    if args.batch is not None:
        batch = batch_plan.find(args.root, args.batch)
    else:
        batch = batch_plan.open_batch(args.root) or next(iter(reversed(batch_plan.batches(args.root))), None)
    if batch is None:
        print(json.dumps({"batch": None}) if args.json else "there is no batch in %s/" % batch_plan.shown(args.root))
        return 0
    print(json.dumps(as_json(args.root, batch)) if args.json else status_text(args.root, batch))
    return 0


def start(args):
    import batch_start
    batch, pick = batch_start.start(args.root)
    print(batch_start.said(args.root, batch, pick))
    return 0


def resume(args):
    import batch_tasks
    batch, out = batch_tasks.resume(args.root, args.batch)
    print(batch_tasks.resume_said(args.root, batch, out))
    return 0


def done(args):
    import batch_tasks
    task = batch_tasks.done(args.root, args.batch, args.task)
    print("%s %s: done" % (args.batch, batch_tasks.task_label(args.root, task)))
    return 0


def park(args):
    import batch_tasks
    item = batch_tasks.park(args.root, args.batch, args.item, args.question, args.discard)
    print("%s %s -> needs-input: %s" % (args.batch, backlog_items.label(item), item.question))
    return 0


def amend(args):
    import batch_amend
    print(batch_amend.said(args.root, *batch_amend.amend(args.root, args.item, args.finding)))
    return 0


def review(args):
    import batch_review
    url, alone = batch_review.review(args.root, args.batch)
    for test in alone:      # failed in the whole run, passed run again alone (reviews r23)
        print("succeeded alone: %s" % test)
    print("next: shop work batch brief %s, the pr-reviewer on it, then shop work batch reviewed %s" % (args.batch, args.batch))
    print(url)
    return 0


def brief(args):
    import batch_brief
    path, removed = batch_brief.brief(args.root, args.batch)
    for name in removed:
        print("removed an old %s" % name)
    print(path)
    return 0


def reviewed(args):
    import batch_reviewed
    print(batch_reviewed.said(args.root, batch_reviewed.reviewed(args.root, args.batch, args.reply)))
    return 0


def reopen(args):
    import batch_reopen
    import batch_reviewed
    print(batch_reviewed.said(args.root, batch_reopen.reopen(args.root, args.batch, args.finding)))
    return 0


def merged(args):
    import batch_close
    batch, requests = batch_close.merged(args.root, args.batch)
    print("%s merged" % batch.name)
    for line in requests:
        print(line)
    import batch_reread
    for line in batch_reread.said(batch_reread.moved(args.root, batch)):     # the started epics it moved (b1212)
        print(line)
    import batch_summary
    print("\n".join(batch_summary.merged(args.root, batch.name)))
    return 0


def abandon(args):
    import batch_close
    batch = batch_close.abandon(args.root, args.batch, args.discard)
    print("%s abandoned" % batch.name)
    return 0


def next_step(args):
    import batch_next
    return batch_next.cmd_next(args)


def advance(args):
    import batch_advance
    return batch_advance.cmd_advance(args)


def run(args):
    """`work batch run <batch>`: the batch run's entry, whose first request resumes a building batch (batches r325) and briefs one in review (r326), done once
    the batch awaits its merge and refused once it is abandoned (r282, r337). With `--graph-runner`, batches.run's
    graph takes the batch to its end (r420-r422, r455-r457, batch_graph_run), but for a batch it has nothing to do on."""
    import batch_advance
    if args.graph_runner:
        import batch_graph_run
        found = batch_graph_run.cmd_run(args)
        if found is not None:
            return found
    return batch_advance.cmd_run(args)


def end(args):
    import batch_driving
    return batch_driving.cmd_end(args)


def route(args):
    import batch_route
    return batch_route.cmd_route(args)


def cmd_batch(args):
    return {"start": start, "status": status, "resume": resume, "done": done, "park": park, "amend": amend,
            "review": review, "brief": brief, "reviewed": reviewed, "reopen": reopen, "next": next_step,
            "advance": advance, "run": run, "route": route, "end": end, "merged": merged, "abandon": abandon}[args.batch_cmd](args)


COMMANDS = {"batch": cmd_batch}

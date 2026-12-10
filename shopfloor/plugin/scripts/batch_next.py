"""`work batch next <batch>` (b683, b692, b702, batches r141, r143, r144, r147, r148, r152, r153): the batches
service's poll, the next step of a batch said to its driver (whatever runs the batch: an agent from the batch brief, a
script, a headless runner), so that any driver loops on it and reports each step's result through the batch's other
operations.

A batch step is its instruction and the tasks it is about: `prepare task` (every pending task, reported through `work
batch resume`, which makes their worktrees), `build task` (every running task whose branch holds no commit citing its
item since the batch's lines commit, with the batch brief, so that the driver builds them side by side), `finish task`
(a running task whose branch holds one, or whose item holds no requirement and no chore, nothing to build, r368), `submit batch`, `review change` (the next review's folder and the findings
file in it, `findings.md`, where the reviewer's reply is saved for `work batch reviewed`), `fix finding` (every open `fix
now` finding no commit cites yet, r312), `park item` (a failed task), `fix task` (every task done, and the last whole-suite
run of `work batch review` failed: the task of the item whose change broke it, batch_broken, b696; or two tasks'
branches conflict in a file, which `work batch review` would refuse to merge: every task of the later item (r341), whose subagent
merges the earlier branch and settles it, the files, batch_merge's `clashes`, b710, and the earlier task's branch,
`merge branch`, i1239; or a kept change on a task's branch cites no item the task may cite, which `work batch review`
would refuse: every task whose own kept change it is, on its branch's first-parent line, each with that kept change,
`kept change`, for its implementer to amend, i1239, r342, i1361), `look at failure`
(the same, but the tests are of no task's item: the failed tests and no task, b703), `abandon batch` (a building
batch every item of which is parked, `needs-input`: nothing is left to build, so its driver abandons it, b722) or
`stop`, with the agent role it dispatches and the agent model the settings give it (i1224); a fix of the refused
submit (a commit on a task's branch since it, batch_broken's `fixed`, b713) makes it `submit batch` in place of `fix
task` for the failure and `look at failure`. One step is picked,
the first that applies in this order: stop, review change, abandon batch, fix finding, park item, finish task, build task, prepare
task, fix task (a conflict first, then an uncited commit), look at failure, submit batch (`pick`). Only the tasks of an item still `in-batch` count; a building
batch with none of them stops. Each step names the command its result is reported through (`report`). The step is
printed as lines, one `task:` line a task, and is the content of a `returned` response (the envelope under `--json`:
`tasks`, and the first of them as `task`). The batch is read through batch_queries, the collection queries `work
batch route` shares (decision 0193)."""
from pathlib import Path

import agent_models
import batch_broken
import batch_driver
import batch_finding_status
import batch_findings
import batch_plan
import batch_queries
from plumbing.domain_envelope import Response

INSTRUCTIONS = ("prepare task", "build task", "finish task", "submit batch", "review change", "fix finding", "fix task",
                "look at failure", "park item", "abandon batch", "stop")


def pick(batch, tasks, unfixed, built=(), broken=None, kept=False, clash=None, parked=False, bare=None):
    """(instruction, the tasks it is about, finding or None): the first step that applies, in the service's order.
    `tasks` are the batch's tasks of in-batch items, `unfixed` its open findings to fix, `built` the ids of its running
    tasks whose branch holds a kept change citing their item, `broken` the task to fix for a refused submit (or None),
    `kept` whether a refused submit's failed run is kept with no task to fix it (`look at failure`, b703), `clash`
    (later task, earlier task, files) of two task branches that conflict (b710), `parked` whether every item of the
    batch is `needs-input` (`abandon batch`, b722), `bare` [(task, kept change)] of each task's commit citing no item
    (i1239, r342: each task's own, i1361).
    `build task` and `prepare task` are about every task that takes the step, so that they are built side by side
    (b702); `finish task` (the first built running task), `park item` and `fix task` about one."""
    if batch.status not in ("building", "in-review"):
        return "stop", [], None
    if batch.status == "in-review":
        return "review change", [], None
    if parked:
        return "abandon batch", [], None
    if unfixed:
        return "fix finding", [], unfixed[0]
    failed = [t for t in tasks if t.status == "failed"]
    if failed:
        return "park item", failed[:1], None
    running = [t for t in tasks if t.status == "running"]
    finished = [t for t in running if t.task in built]
    if finished:
        return "finish task", finished[:1], None
    if running:
        return "build task", running, None
    pending = [t for t in tasks if t.status == "pending"]
    if pending:
        return "prepare task", pending, None
    if clash is not None:     # every task of the later item (r341)
        return "fix task", [t for t in tasks if t.item == clash[0].item] or [clash[0]], None
    if bare is not None:     # every task whose own kept change it is (r342)
        return "fix task", [task for task, _ in bare], None
    if broken is not None:
        return "fix task", [broken], None
    if kept:
        return "look at failure", [], None
    return ("submit batch", [], None) if tasks else ("stop", [], None)


def report(batch, instruction, tasks, finding, clash=None, bare=None):
    """The command the step's result is reported through, or None for `stop`: of `build task`, one for each task."""
    name = batch.name
    task = tasks[0] if tasks else None
    if instruction == "fix task" and clash:
        return "%s merged into %s with %s settled, a commit citing Item: %s, then shop work batch review %s" % (
            clash[1].branch, clash[0].branch, ", ".join(clash[2]), clash[0].item, name)
    if instruction == "fix task" and bare:
        return "; ".join("%s on %s amended to end with Item: %s, the reached tests run" % (
            sha, task.branch, task.item) for task, sha in bare) + ", then shop work batch advance %s" % name
    if instruction == "build task":
        return "; ".join("a commit on %s citing Item: %s, then shop work batch done %s %s" % (
            t.branch, t.item, name, t.task) for t in tasks)
    return {"prepare task": "shop work batch resume %s" % name,
            "finish task": "shop work batch done %s %s" % (name, task.task if task else ""),
            "park item": "shop work batch park %s %s --question <question>" % (name, task.item if task else ""),
            "submit batch": "shop work batch review %s" % name,
            "abandon batch": "shop work batch abandon %s" % name,
            "fix task": "a commit on %s citing Item: %s, then shop work batch review %s" % (
                task.branch if task else "", task.item if task else "", name),
            "look at failure": "the failed tests looked at and fixed on the batch's branch or a task's, "
                               "then shop work batch review %s" % name,
            "review change": "shop work batch brief %s, a fresh pr-reviewer on it, then shop work batch reviewed "
                             "%s --reply <its transcript> (the findings file read only when no transcript is found)"
                             % (name, name),
            "fix finding": "a commit on %s citing Finding: %s, then shop work batch review %s" % (
                next((t.branch for t in batch.tasks if finding and t.item == finding.item), ""), finding.fid if finding else "", name),
            }.get(instruction)


def _task(task):
    return {"task": task.task, "item": task.item, "status": task.status, "branch": task.branch}


def _finding(finding):
    return {"finding": finding.fid, "title": finding.title, "item": finding.item, "where": finding.where}


def poll(root, name):
    """The batch step of the batch `name`, as a dict: its batch, status, instruction, the tasks it is about (`tasks`,
    the first of them `task`), batch brief, review
    folder, findings file (where `work batch reviewed` reads the reviewer's reply) and review finding it is about (None where it is about none), every review finding with its status (`review findings`,
    i1316), every open `fix now` finding no commit cites yet that `fix finding` fans out over (`findings to fix`, the
    first of them `review finding`, r312) and the command to report through."""
    batch = batch_plan.find(root, name)
    tasks = batch_queries.tasks(root, batch)
    unfixed = batch_queries.unfixed(root, batch) if batch.status == "building" else []
    done = batch_queries.all_done(batch, tasks) and not unfixed
    unfixed_run = done and not batch_broken.fixed(root, batch, tasks)     # a fix is submitted (b713)
    broken = batch_broken.task_of(root, batch, tasks) if unfixed_run else None
    clash = batch_queries.conflict(root, tasks) if done else None
    bare = batch_queries.uncited(root, batch, tasks) if done and clash is None else None
    kept = bool(unfixed_run and broken is None and batch_broken.failed(root, batch))
    instruction, picked, finding = pick(batch, tasks, unfixed, batch_queries.built(root, batch, tasks), broken, kept,
                                        clash, batch.status == "building" and batch_queries.parked(root, batch), bare)
    clash = clash if instruction == "fix task" and clash and clash[0] in picked else None
    bare = bare if instruction == "fix task" and clash is None and bare and bare[0][0] in picked else None
    held = {task.task: sha for task, sha in bare or ()}
    folder = None
    if instruction == "review change":
        folder = str(batch_findings.scratch(root, batch, len(batch_findings.reviews(root, batch)) + 1).resolve())
    return {"batch": batch.name, "status": batch.status, "instruction": instruction,
            "task": _task(picked[0]) if picked else None,
            "tasks": [dict(_task(t), **({"kept change": held[t.task]} if t.task in held else {})) for t in picked],
            "batch brief": str(batch_driver.path(root, batch.name)) if instruction == "build task" else None,
            "review folder": folder,
            "findings file": str(Path(folder) / "findings.md") if folder else None,
            "review finding": _finding(finding) if finding else None,
            "findings to fix": [_finding(f) for f in unfixed] if instruction == "fix finding" else [],
            "review findings": batch_finding_status.statuses(root, batch),
            "failed tests": batch_broken.failed(root, batch) if instruction in ("fix task", "look at failure") else None,
            "files": clash[2] if clash else None,
            "merge branch": clash[1].branch if clash else None,
            "kept change": bare[0][1] if bare else None,
            "report": report(batch, instruction, picked, finding, clash, bare),
            **dispatched(root, instruction)}


def dispatched(root, instruction):
    """The agent role a step dispatches and the agent model the settings give it (i1224), with every role's model
    (`agent models`), so a driver runs each of its agents on its role's model: none of `stop`."""
    models = agent_models.of_root(root)
    role = agent_models.ROLE_OF.get(instruction)
    return {"agent role": role, "agent model": models[role] if role else None, "agent models": models}


def text(step):
    lines = ["%s %s: %s" % (step["batch"], step["status"], step["instruction"])]
    for t in step.get("tasks") or ([step["task"]] if step["task"] else []):
        lines.append("task: %s %s (%s), branch %s" % (t["task"], t["item"], t["status"], t["branch"]))
    if step["review finding"]:
        f = step["review finding"]
        lines.append("review finding: %s %s (%s, %s)" % (f["finding"], f["title"], f["item"], f["where"] or "-"))
    for path in step.get("files") or ():
        lines.append("file: %s" % path)
    for test in step.get("failed tests") or ():
        lines.append("failed test: %s" % test)
    for key in ("merge branch", "kept change", "batch brief", "review folder", "findings file", "agent role",
                "agent model", "report"):
        if step.get(key):
            lines.append("%s: %s" % (key, step[key]))
    return "\n".join(lines) + "\n"


def cmd_next(args):
    found = poll(args.root, args.batch)
    if not args.json:
        print(text(found), end="")
    return Response("returned", found)

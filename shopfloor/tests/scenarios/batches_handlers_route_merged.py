"""Givens of batches' submit lines of a kept change citing no item that no task has on its own line but that tasks'
workspaces hold (r351, r359, r360, i1397, i1403, decision 0193), each taking only a step of a scenario of its group
(`mine`), first in its key's chain: once batches_world's batch is made, a branch off the batch's branch is given a kept
change whose message has no `Item:` line, and the branch of each task whose workspace holds it merges it, the merge
citing the task's item, as a merge from a side branch leaves it (r351, r360); a kept change held with a merge of
another task's branch (`the kept change k1 merges the branch b2`) is made on that branch instead, merged, then amended
there to cite its item, as that task's repair leaves it (r359). The When and the Thens are batches_handlers_route_review's, over
batches_handlers_submit_refused's refused submits in a row."""
import re
import sys
from pathlib import Path

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
parts = F.parts
GROUPS = {"g351", "g359", "g360"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("route merged", {"held": {}, "nobody's": set(), "merges": {}})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "has")
def no_task_has(step):
    """`no task of the batch b1 has the kept change k1`: the kept change is on no task's own first-parent line."""
    if not mine(step) or not step.text.startswith("no task of the batch "):
        return False
    world(step)["nobody's"].add(step.names[-1])


@first("GivenDoes", "merge")
def merging(step):
    """`the kept change k1 merges the branch b2`: the kept change is the merge of the branch b2 into the branch of the
    workspace holding it, and each task of the scenario builds an item of its own (r359); `no kept change in the
    workspace w1 merges a branch of a workspace of a task of the batch b1`: the world merges no task's branch (r360)."""
    if not mine(step):
        return False
    if step.text.startswith("no "):
        return None
    (_, change), (_, branch) = parts(step)
    world(step)["merges"][change] = branch
    for k, task in enumerate(T.named(step, "task")):
        item = "i%d" % (93 + k)
        B.write_item(step, item, title="an item the world builds", status="in-batch")
        T.given(step, "item", item)
        T.given(step, "task", task)["item"] = item


@first("GivenDoes", "submit")
def submitting(step):
    """`the batches service submits the batch b1`: the request the When's reply is on."""
    if not mine(step):
        return False


@first("GivenDoes", "holds")
def workspace_holds(step):
    """`the workspace w1 holds the kept change k1`: the branch of the workspace's task merges the kept change."""
    if not mine(step) or [k for k, _ in parts(step)] != ["worktree", "commit"]:
        return False
    (_, workspace), (_, change) = parts(step)
    world(step)["held"].setdefault(change, []).append(workspace)


def _task_of(step, workspace):
    """The scenario's task that has the workspace `workspace` (`the task t1 has the workspace w1`)."""
    texts = " ".join(W.scenario_texts(step))
    return next(m.group(1) for m in re.finditer(r"the task (\w+) has the workspace (\w+)", texts)
                if m.group(2) == workspace)


def _merged(step, name):
    """Once the batch is made: each kept change no task has, citing no item, on a branch of its own off the batch's
    branch, merged into the branch of each task whose workspace holds it by a merge commit citing the task's item."""
    if not step.context.get("route merged", {}).get("held") or not mine(step):
        return
    n = T.batch_name(step, name)
    merges = world(step)["merges"]
    for change, workspaces in world(step)["held"].items():
        through = next((m for m in merges if m != change and set(workspaces) <= set(world(step)["held"].get(m, ()))),
                       None)
        if change in merges or through:
            if through:
                _through(step, n, change, through, workspaces)
            continue
        side = "%s-side-%s" % (n, change)
        T.git(step, "branch", side, n)
        tree = T.outside(step) / ("side-%s" % change)
        T.git(step, "worktree", "add", "-q", str(tree), side)
        (tree / ("side-%s.txt" % change)).write_text("a change from a side branch\n")
        T.git(step, "add", "-A", cwd=tree)
        T.git(step, "commit", "-q", "-m", "a change from a side branch", cwd=tree)
        step.context.setdefault("commits", {})[change] = T.git(step, "rev-parse", "HEAD", cwd=tree).strip()
        T.git(step, "worktree", "remove", "--force", str(tree))
        for workspace in workspaces:
            b = B.ident(step.context["given"]["task"][_task_of(step, workspace)]["item"])
            tree = T.outside(step) / ("merging-%s-%s" % (change, b))
            T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, b))
            T.git(step, "merge", "-q", "--no-ff", "-m", "merge %s\n\nItem: %s" % (side, b), side, cwd=tree)
            T.git(step, "worktree", "remove", "--force", str(tree))


def _branch(step, n, workspace):
    """The branch of the workspace's task in the batch `n`."""
    return "%s-%s" % (n, B.ident(step.context["given"]["task"][_task_of(step, workspace)]["item"]))


def _through(step, n, change, merge, workspaces):
    """The kept change citing no item made on the branch the merge `merge` merges, that merge made into the branch of
    each workspace holding both, then the kept change amended on its own branch to cite its item, as its task's repair
    leaves it: the workspaces hold the old kept change only through the merge (r359)."""
    owner = step.context["settle"]["branches"][world(step)["merges"][merge]]     # `the workspace w1 has the branch b2`
    branch = _branch(step, n, owner)
    step.context.setdefault("route review", {"branches": {}})["branches"][world(step)["merges"][merge]] = branch
    tree = T.outside(step) / ("owning-%s" % change)
    T.git(step, "worktree", "add", "-q", str(tree), branch)
    (tree / ("owned-%s.txt" % change)).write_text("a change its task amends\n")
    T.git(step, "add", "-A", cwd=tree)
    T.git(step, "commit", "-q", "-m", "a change citing no item", cwd=tree)
    step.context.setdefault("commits", {})[change] = T.git(step, "rev-parse", "HEAD", cwd=tree).strip()
    for workspace in workspaces:
        into = T.outside(step) / ("merging-%s-%s" % (merge, workspace))
        T.git(step, "worktree", "add", "-q", str(into), _branch(step, n, workspace))
        item = B.ident(step.context["given"]["task"][_task_of(step, workspace)]["item"])
        T.git(step, "merge", "-q", "--no-ff", "-X", "ours", "-m", "Merge branch '%s'\n\nItem: %s" % (branch, item),
              branch, cwd=into)
        step.context["commits"][merge] = T.git(step, "rev-parse", "HEAD", cwd=into).strip()
        T.git(step, "worktree", "remove", "--force", str(into))
    item = B.ident(step.context["given"]["task"][_task_of(step, owner)]["item"])
    T.git(step, "commit", "-q", "--amend", "-m", "a change citing its item\n\nItem: %s" % item, cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.append(_merged)

"""Handlers of batches' task finished while its workspace holds another task's merged kept change that cites no item of
the batch (r346, i1377) or touches a feature (r378, i1427), each taking only a step of a scenario of its groups
(`mine`), first in its key's chain: once batches_world's batch is made, a branch off the batch's branch is given a
kept change whose message has no `Item:` line (another task's change, which the task does not have), g378's adding
the review capability's feature, which the task's own apply does not write, and the running task's branch merges it, the merge citing the task's item, as a
conflict repair leaves it. The When is batches_handlers_parked's `work batch done` and
the Then reads the task's status in the plan."""
import sys
from pathlib import Path

from plumbing import layout

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g346", "g378"}


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def world(step):
    return step.context.setdefault("merged uncited", {"merged": []})


@first("GivenDoesNot", "has")
def task_lacks(step):
    """`the task t1 does not have the kept change k1`: the kept change is not on the task's own first-parent line, a
    merge brought it in from another branch."""
    if not mine(step):
        return False
    if [k for k, _ in parts(step)] != ["task", "commit"]:
        return False
    world(step)["merged"].append(parts(step)[1][1])


@first("GivenDoes", "holds")
def workspace_holds(step):
    """`the workspace w1 holds the kept change k1`: the task's branch merges the kept change (`_merged`)."""
    if not mine(step):
        return False
    if [k for k, _ in parts(step)] != ["worktree", "commit"]:
        return False


@first("GivenDoes", "cite")
def cites_none(step):
    """`the kept change k1 cites no item in the batch b1`: its commit's message has no `Item:` line."""
    if not mine(step):
        return False
    if not step.nps[0].startswith("no item in the batch"):
        return False


@first("GivenK", "feature")
def given_feature(step):
    """A feature: the review capability's feature, which the kept change adds (`_merged`)."""
    if not mine(step):
        return False


@first("GivenDoes", "touch")
def touches(step):
    """`the kept change k1 touches the feature f1`: the other branch's kept change edits the feature (`_merged`)."""
    if not mine(step):
        return False
    if [k for k, _ in parts(step)] != ["commit", "feature"]:
        return False
    world(step)["touching"] = True


def _merged(step, name):
    """Once the batch is made: a kept change citing no item on a branch of its own off the batch's branch, merged into
    the running task's branch by a merge commit that cites the task's item."""
    if not step.context.get("merged uncited", {}).get("merged"):
        return
    n = T.batch_name(step, name)
    side = "%s-other" % n
    T.git(step, "branch", side, n)
    tree = T.outside(step) / ("merged-%s" % side)
    T.git(step, "worktree", "add", "-q", str(tree), side)
    lay = layout.located(tree)
    path = lay.feature("review") if step.context["merged uncited"].get("touching") else tree / "other.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# another task's change\n")
    T.git(step, "add", lay.relative(path), cwd=tree)
    T.git(step, "commit", "-q", "-m", "another task's change", cwd=tree)
    T.git(step, "worktree", "remove", "--force", str(tree))
    for found in step.context["given"]["task"].values():
        if found["status"] != "running" or found["batch"] != name:
            continue
        b = B.ident(found["item"])
        tree = T.outside(step) / ("merging-%s" % b)
        T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, b))
        T.git(step, "merge", "-q", "--no-ff", "-m", "merge %s\n\nItem: %s" % (side, b), side, cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.append(_merged)

"""Handlers of batches' r376 (i1423), first in their keys' chains: the batch's workspace a refused submit of a breaking
scenario of no item keeps, holding every kept change it tested. Of the Givens, `the batch b1 has the kept change k1`
is the build commit of an in-batch item of the batch, the world's own for the first and an item of this module's for
each other, and `the batch b1 does not have the kept change k3` a commit on a branch of no task, made from the batch's
fork once it is made. The When is batches_handlers_route_breaking's (`work batch review` refused with the `breaking
scenario` reason, its refusal routed); the Thens read the batch's worktree (batch_git's `tree_path`) left on the batch's
branch, each kept change of the batch an ancestor of its head and the other none."""
import subprocess
import sys

import batch_git

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
GROUPS = {"g376"}
OTHERS = ("i94", "i95")        # the batch's other in-batch items, one for each kept change after the first


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("route kept", {"held": [], "outside": []})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "backlog", "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _kept(step):
    """(the batch, the kept change) of `the batch b1 has (does not have) the kept change k1`, or None."""
    (k1, batch), (k2, change) = F.parts(step)
    return (batch, change) if (k1, k2) in (("batch", "commit"), ("batch", "kept change")) else None


@first("GivenK", "commit")
@first("GivenK", "kept change")
def introduced(step):
    """`a kept change k1`: a commit the batch has or not, as a later Given says."""
    if not mine(step):
        return False


@first("GivenDoes", "has")
def has_kept(step):
    """`the batch b1 has the kept change k1`: the build commit of an in-batch item's task, the world's own item's for
    the first, an item of this module's, written in-batch, for each other."""
    if not mine(step) or _kept(step) is None:
        return False
    _, change = _kept(step)
    held = world(step)["held"]
    item = T.OWN_IN if not held else OTHERS[len(held) - 1]
    B.write_item(step, item, title="an item the world builds", status="in-batch")
    T.given(step, "item", item)
    T.given(step, "commit", change)["item"] = item
    held.append(change)



@first("GivenDoesNot", "has")
def has_not_kept(step):
    """`the batch b1 does not have the kept change k3`: a commit on a branch of no task, made once the batch is."""
    if not mine(step) or _kept(step) is None:
        return False
    world(step)["outside"].append(_kept(step)[1])


def _outside(step, name):
    """Each kept change the batch does not have: a commit on `outside-<k>`, a branch from the batch's fork."""
    if not mine(step):
        return
    batch = T.batch_name(step, name)
    for change in world(step)["outside"]:
        branch = "outside-%s" % change
        T.git(step, "branch", branch, batch)
        tree = T.outside(step) / ("tree-%s" % branch)
        T.git(step, "worktree", "add", "-q", str(tree), branch)
        (tree / ("%s.txt" % change)).write_text("not the batch's\n")
        T.git(step, "add", "-A", cwd=tree)
        T.git(step, "commit", "-q", "-m", "a change of no task", cwd=tree)
        step.context.setdefault("commits", {})[change] = T.git(step, "rev-parse", "HEAD", cwd=tree).strip()
        T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.append(_outside)


def _tree(step):
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    return batch, batch_git.tree_path(step.repo, batch)


def _kept_tree(step):
    """The batch's workspace, a worktree of the batch's own branch, there after the refused submit."""
    batch, tree = _tree(step)
    assert batch_git.is_tree(tree, batch), (step.text, str(tree))
    return tree


@first("ThenDoes", "has")
def then_has(step):
    """`the batch b1 has the workspace w1`: the batch's worktree, on the batch's branch."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = F.parts(step)
    if (k1, k2) not in (("batch", "workspace"), ("batch", "worktree")):
        return False
    _kept_tree(step)


def _holds(step, change):
    sha = step.context["commits"][change]
    return subprocess.run(["git", "merge-base", "--is-ancestor", sha, "HEAD"], cwd=_kept_tree(step)).returncode == 0


@first("ThenDoes", "hold")
@first("ThenDoes", "holds")
def holds(step):
    """`the workspace w1 holds the kept change k1`: the commit is an ancestor of the workspace's head."""
    if not mine(step):
        return False
    change = F.parts(step)[-1][1]
    assert change in world(step)["held"] and _holds(step, change), (step.text, step.context.get("commits"))


@first("ThenDoesNot", "hold")
@first("ThenDoesNot", "holds")
def holds_not(step):
    """`the workspace w1 does not hold the kept change k3`: the commit is no ancestor of the workspace's head."""
    if not mine(step):
        return False
    change = F.parts(step)[-1][1]
    assert change in world(step)["outside"] and not _holds(step, change), (step.text, step.context.get("commits"))


@first("ThenDoes", "keep")
@first("ThenDoes", "keeps")
def keeps(step):
    """`the batches service keeps the workspace w1`: the batch's worktree is there, on its branch, with every task's
    branch merged into it."""
    if not mine(step):
        return False
    tree = _kept_tree(step)
    for change in world(step)["held"]:
        assert _holds(step, change), (step.text, str(tree))

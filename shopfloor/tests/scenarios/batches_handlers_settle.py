"""The Givens of a batch whose task branches conflict, or whose task's kept change cites no item of the batch (i1239,
the routes of batches_handlers_driven_conflict, _route_merged and _route_review read them): `the workspace w1 holds
the kept change k2` of a workspace no task has is the earlier item's workspace, its kept change the uncited side of
the conflict, and `the workspace w1 has the branch b2` its branch; `the kept change k1 cites no item in the batch b1`,
a kept change of the task's branch whose message has no `Item:` line."""
import sys

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
EARLIER = "i92"         # batches_handlers_conflict's earlier item


def first(template, term):
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


def _world(step):
    return step.context.setdefault("settle", {"held": {}, "branches": {}})


@first("GivenDoes", "holds")
def workspace_holds(step):
    """`the workspace w1 holds the kept change k2`, of a workspace no task has: the earlier item's workspace."""
    found = parts(step)
    if [k for k, _ in found] != ["worktree", "commit"] or found[0][1] in step.context.get("git_branches", {}):
        return False
    _world(step)["held"][found[0][1]] = found[1][1]


@first("GivenDoes", "has")
def workspace_has_branch(step):
    """`the workspace w1 has the branch b2`: the branch the workspace's kept changes are on."""
    found = parts(step)
    if [k for k, _ in found] not in (["worktree", "branch"], ["worktree", "git branch"]):
        return False
    _world(step)["branches"][found[1][1]] = found[0][1]


@four("GivenK", "branch", *BOTH)
def given_branch(step):
    """`a branch b2`: a workspace's branch, which the world makes for its item."""


@first("GivenDoes", "cite")
def cites_none_in_batch(step):
    """`the kept change k1 cites no item in the batch b1`: its commit's message has no `Item:` line."""
    if not step.nps[0].startswith("no item in the batch"):
        return False
    T.given(step, "commit", parts(step)[0][1])["uncited"] = True


"""A batch advanced whose task branches conflict, or whose task's kept change cites no item of the batch, asks the
task's implementer to settle it (batches r253-r256, i1239): over batches_handlers_conflict's earlier item (`i92`),
`the workspace w1 holds the kept change k2` of a workspace no task has is the earlier item's workspace, its kept change
the uncited side of the conflict, and `the workspace w1 has the branch b2` its branch; `the kept change k1 cites no item
in the batch b1`, a kept change of the task's branch whose message has no `Item:` line. The Thens read the batch step
`work batch advance` returned: its `merge branch`, the earlier item's branch, and its `kept change`, the commit's short
sha."""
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


def earlier_workspace(step):
    """Under an advance, before the batch is made: the kept change a workspace no task has holds is the earlier item's,
    whose task is the first task no Given gives an item, so that it comes before the later item's in plan order."""
    held = step.context.get("settle", {}).get("held")
    if not step.context.get("advancing") or not held:
        return
    tasks, items = step.context["given"]["task"], step.context["given"]["item"]
    batch = next(iter(step.context["given"]["batch"]))
    B.write_item(step, EARLIER, title="an item whose change conflicts", status="in-batch")
    items[EARLIER] = {"batch": batch}
    for commit in held.values():
        T.given(step, "commit", commit)["item"] = EARLIER
    free = next(n for n in tasks if not n.startswith("_") and n not in step.context.get("item_tasks", ()))
    tasks[free].update(batch=batch, item=EARLIER)
    step.context.setdefault("item_tasks", []).append(free)


T.BEFORE_BATCH.insert(0, earlier_workspace)


def _content(step):
    polled = step.context.get("polled")
    assert polled and polled["outcome"] == "returned", (step.text, polled)
    return polled["content"]


@first("ThenPrints", "`work`")
def returns_branch_or_change(step):
    """`the batches service returns the branch b2`: the step's `merge branch` is the earlier item's task branch;
    `... the kept change k1`: its `kept change` names the commit's short sha."""
    kind, name = parts(step)[-1]
    if kind in ("branch", "git branch") and name in _world(step)["branches"] and "polled" in step.context:
        content = _content(step)
        item = step.context["given"]["commit"][_world(step)["held"][_world(step)["branches"][name]]]["item"]
        want = "%s-%s" % (T.batch_name(step, next(iter(step.context["given"]["batch"]))), B.ident(item))
        assert content.get("merge branch") == want, (step.text, want, content)
    elif kind == "commit" and step.context.get("advancing") and name in step.context.get("commits", {}):
        content = _content(step)
        sha = step.context["commits"][name]
        assert (content.get("kept change") or "").split(" ")[0] and sha.startswith(
            content["kept change"].split(" ")[0]), (step.text, sha, content)
    else:
        return False


@four("ThenDoesNot", "submit", *BOTH)
def submits_not(step):
    """`the batches service does not submit the batch b1`: no commit of `work batch review` took it in-review, and the
    step took no `submit batch`."""
    batch = T.batch_name(step, step.names[-1])
    subjects = T.git(step, "log", "--format=%s", "%s..HEAD" % step.context["head"]).splitlines()
    assert not any(s.startswith("work batch review: %s " % batch) for s in subjects), (step.text, subjects)
    assert not any(t.startswith("submit batch") for t in _content(step)["steps taken"]), (step.text, _content(step))

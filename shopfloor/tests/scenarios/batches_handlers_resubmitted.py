"""reviews' batch submitted again with no commit on its task's branch since (r21, b983), each handler taking only a
step of g21's scenario (`mine`), first in its key's chain: over batches_world's batch, an adapter contract on main
before the batch forks and the kept change of it a commit on the item's task branch citing the item, `work batch review`
run once (the proposed change p1, whose pushed head is asserted to hold the kept change) and the plan put back to
`building` with its pull request, so that the When (batches_handlers_more's) submits the batch a second time. The Thens
read the second submit: done, the plan's pull request the one of the first and none other created, and the contract at
the pushed head the text the kept change wrote, its commit among the head's."""
import sys
from pathlib import Path

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
CONTRACT = "spec/adapters/cli.toml"
BASE = '[programs]\nnotes = "notes.py"\n'
CHANGED = BASE + 'tools = "tools.py"\n'


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "reviews" and "g21" in found.tags


def first(template, term):
    def mark(fn):
        four(template, term, "batches")(lambda step: fn(step) if mine(step) else False)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "touch")
def touches(step):
    """`the kept change k1 touches the adapter contract a1`: the contract written on main, changed on the branch."""
    (k1, commit), (k2, _) = parts(step)
    if (k1, k2) != ("commit", "adapter contract"):
        return False
    step.context["contract_change"] = commit
    path = step.repo / CONTRACT
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(BASE)


@first("GivenDoes", "has")
def has_given(step):
    """`the batch b1 has the proposed change p1`: made by the first submit, so the batch is not made in review."""
    if [k for k, _ in parts(step)] != ["batch", "pull request"]:
        return False
    step.context["given"].get("pull request", {}).pop(parts(step)[1][1], None)


@first("GivenDoes", "holds")
def holds_given(step):
    """`the proposed change p1 holds the kept change k1`: asserted of the first submit (`submitted`)."""
    if [k for k, _ in parts(step)] != ["pull request", "commit"]:
        return False


def _pushed_holds(step, commit):
    """Assert the batch's pushed head holds the commit and the contract as the commit wrote it."""
    pushed = T.git(step, "ls-remote", "origin", "refs/heads/%s" % T.batch_name(step, "b1")).split()
    assert pushed, (step.text, "the batch's branch was not pushed")
    sha = step.context["commits"][commit]
    assert sha in T.git(step, "rev-list", pushed[0]).split(), (step.text, sha)
    wrote, got = (T.git(step, "show", "%s:%s" % (c, CONTRACT)) for c in (sha, pushed[0]))
    assert wrote == CHANGED and got == wrote, (step.text, wrote, got)


def submitted(step, name):
    """T.AFTER_BATCH: the kept change committed on the item's branch, the batch submitted once and put back to
    `building`."""
    if not mine(step):
        return
    commit = step.context["contract_change"]
    item = B.ident(step.context["given"]["commit"][commit]["item"])
    branch = "%s-%s" % (T.batch_name(step, name), item)
    tree = T.outside(step) / ("tree-contract-%s" % branch)
    T.git(step, "worktree", "add", "-q", str(tree), branch)
    (tree / CONTRACT).write_text(CHANGED)
    T.git(step, "commit", "-q", "-am", "%s changes the contract\n\nItem: %s" % (commit, item), cwd=tree)
    step.context["commits"][commit] = T.git(step, "rev-parse", "HEAD", cwd=tree).strip()
    T.git(step, "worktree", "remove", "--force", str(tree))
    done = step.run("work", "batch", "review", T.batch_name(step, name), env=T.env(step), timeout=120)
    assert done.returncode == 0, (done.stdout, done.stderr)
    _pushed_holds(step, commit)
    step.context["first_url"] = T.plan_field(step, name, "pull_request")
    plan = step.repo / T.plan_rel(step, name)
    assert W.field(plan, "status") == "in-review", plan.read_text()
    plan.write_text(plan.read_text().replace("\nstatus: in-review\n", "\nstatus: building\n"))
    W.init(step.repo)


T.AFTER_BATCH.append(submitted)


def _done(step):
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)


@first("ThenDoes", "write")
@first("ThenDoes", "keep")
def keeps(step):
    """`the batches service keeps the proposed change p2`: the second submit done, its batch `in-review`."""
    if parts(step)[1][0] != "pull request":
        return False
    _done(step)
    assert T.plan_field(step, "b1", "status") == "in-review", step.text


@first("ThenDoes", "has")
def has(step):
    """`the batch b1 has the proposed change p2`: the pull request the first submit created, no other."""
    if [k for k, _ in parts(step)] != ["batch", "pull request"]:
        return False
    _done(step)
    created = [c for c in T.gh_calls(step) if c[:2] == ["pr", "create"]]
    assert len(created) == 1 and T.plan_field(step, "b1", "pull_request") == step.context["first_url"], (
        step.text, created)
    assert created[0][created[0].index("--head") + 1] == T.batch_name(step, "b1"), (step.text, created)


@first("ThenDoes", "holds")
def holds(step):
    """`the proposed change p2 holds the kept change k1`: its commit and its contract at the pushed head."""
    if [k for k, _ in parts(step)] != ["pull request", "commit"]:
        return False
    _done(step)
    _pushed_holds(step, parts(step)[1][1])

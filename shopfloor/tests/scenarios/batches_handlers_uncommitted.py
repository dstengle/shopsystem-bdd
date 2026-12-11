"""A batch submitted while its workspace holds an uncommitted change (reviews r34, i1434), as a look-at leaves one in
the workspace a refused submit kept: once the batch is made, its worktree `batch-<n>` is made as `work batch review`
makes it, and the change written there and not committed, the settings file given a comment line, staged, and a file
of its own untracked. The Thens: the submit went on, and the pushed batch branch holds neither the changed line nor the file."""
import sys

from batch_git import add_tree, tree_path
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
LINE = "# a line a look-at left uncommitted\n"
UNTRACKED = "left-uncommitted.txt"


@four("GivenDoes", "holds", *BOTH)
def holds_uncommitted(step):
    """`the worktree w1 holds the uncommitted change u1`: the change written once the batch is made."""
    if [k for k, _ in parts(step)] != ["worktree", "uncommitted change"]:
        return False
    step.context["uncommitted"] = True


def uncommitted(step, name):
    """The batch's worktree, made as the submit makes it, holding a changed tracked file, staged, and an untracked
    one."""
    if not step.context.get("uncommitted"):
        return
    tree = add_tree(step.repo, tree_path(step.repo, T.batch_name(step, name)), T.batch_name(step, name))
    lay = layout.located(tree)
    changed = lay.relative(lay.delivery)     # a file the rebuild's apply does not write, a comment line its own
    with open(lay.delivery, "a") as out:
        out.write(LINE)
    T.git(step, "add", "--", changed, cwd=tree)       # staged, as a look-at's `git add` leaves it, and not committed
    (tree / UNTRACKED).write_text(LINE)
    step.context["uncommitted"] = changed


T.AFTER_BATCH.append(uncommitted)


@four("ThenDoesNot", "holds", *BOTH)
def holds_not_uncommitted(step):
    """`the proposed change p1 does not hold the uncommitted change u1`: the submit went on, and the batch branch it
    pushed holds neither the changed line nor the untracked file."""
    if [k for k, _ in parts(step)] != ["pull request", "uncommitted change"]:
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    pushed = T.git(step, "ls-remote", "origin", "refs/heads/%s" % T.batch_name(step, "b1")).split()[0]
    files = T.git(step, "ls-tree", "-r", "--name-only", "--full-name", pushed).splitlines()
    prefix = W.prefix(step.repo)
    assert not [f for f in files if f.endswith(UNTRACKED)], (step.text, files)
    changed = "%s/%s" % (prefix, step.context["uncommitted"]) if str(prefix) not in ("", ".") else step.context[
        "uncommitted"]
    assert LINE not in T.git(step, "show", "%s:%s" % (pushed, changed)), step.text

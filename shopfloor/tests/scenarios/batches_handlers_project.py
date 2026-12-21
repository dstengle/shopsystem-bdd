"""Handlers of batches' scenarios of a session that works in a project folder (r494, r226, r227, b1063; r313, r314), each taking
only a step of a scenario of one of its groups (`mine`), first in its key's chain. The scenario's repository is the
project folder, below the top level of a git repository of its own (project_folder.py, the `repo` fixture): the world
batches_world.py prepares is written in it and `work batch` runs from it. `a project folder p1` and `the session s1
works in the project folder p1` are what that fixture made; the Then `the workspace w1 holds the project folder p1`
reads the task's worktree, `batch-<n>-t<k>` off the batch's plan, holding the project folder at the same place below
its top level, its index file there."""
import re
import sys
from pathlib import Path

import batch_git
from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"r494", "r226", "r227", "r313", "r314"}     # r494 retires r481 (i1687), which retired r224 (i1632)


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(GROUPS & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "project folder")
def given_folder(step):
    """A project folder: the scenario's repository, which the `repo` fixture made below the top level."""
    if not mine(step):
        return False
    assert step.repo.name == step.names[0], (step.text, step.repo)


@first("GivenDoes", "work")
def given_works(step):
    """`the session s1 works in the project folder p1`: `work batch` runs from the scenario's repository."""
    if not mine(step):
        return False
    assert (step.repo.parent / ".git").is_dir(), (step.text, "the project folder is not below a top level")


@first("ThenDoes", "holds")
def then_holds(step):
    """`the workspace w1 holds the project folder p1`: the worktree of the item i1's task, `batch-1-t<k>` on its branch
    off the plan, holds the project folder at the place it has below the base checkout's top level, its index file
    there."""
    if not mine(step) or "result" not in step.context:
        return False
    (k1, _), (k2, folder) = parts(step)
    if (k1, k2) != ("worktree", "project folder"):
        return False
    done = step.context["result"]
    assert done.returncode == 0, (step.text, done.stdout, done.stderr)
    plan = (layout.located(step.repo).batches / "1" / "plan.md").read_text()
    task, branch = re.search(r"(?m)^\| (t\d+) \| %s \| \S+ \| (\S+) \|$" % B.ident("i1"), plan).groups()
    top = batch_git.trees_dir(step.repo) / ("batch-1-%s" % task)
    assert batch_git.is_tree(top, branch), (step.text, top, branch)
    assert layout.top_level(top) == top.resolve(), (step.text, top)
    assert layout.located(top / folder).index.is_file(), (step.text, sorted(p.name for p in top.iterdir()))


@first("GivenDoes", "holds")
def chore_holds(step):
    """`the chore c1 holds the file f1`: the chore names `src/` (batches_handlers_chore's), and the file is the one
    the world's commit of the item's branch adds there, `src/b<j>.txt`, relative to the project folder."""
    if not mine(step):
        return False
    (k1, chore), (k2, file) = parts(step)
    if (k1, k2) != ("chore", "file"):
        return False
    found = step.context["chores"][chore]
    assert "src/" in found["files"], (step.text, found)
    step.context.setdefault("says", {})[file] = "src/%s.txt" % B.ident(found["item"])


@first("GivenDoesNot", "fail")
def chore_passes(step):
    """`the chore c1 does not break in the workspace w1`: its check, batches_handlers_chore's, one that passes."""
    if not mine(step):
        return False
    (k1, chore), _ = parts(step)
    if k1 != "chore":
        return False
    assert step.context["chores"][chore]["check"] == "true", (step.text, step.context["chores"][chore])

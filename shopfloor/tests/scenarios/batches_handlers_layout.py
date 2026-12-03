"""Handlers of batches' scenario of a task whose kept change adds a layout path to a Python file (r228, b1055), each
taking only a step of a scenario of its group (`mine`), first in its key's chain.

Over batches_world's batch, the running task's branch is given one more commit after the world's, citing its item,
that adds a Python file of the code (`layout.DEFAULT["code"]`) holding the index file of the default layout as a path
text (the layout path); `work batch done` is run on the task (batches_handlers_parked's When) and the Thens read the
layout path and the Python file in what it printed."""
import sys
from pathlib import Path

from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
GROUPS = {"g228"}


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


def _named(step):
    return step.context.setdefault("layout_named", {})


@first("GivenK", "Python file")
@first("GivenK", "layout path")
def given_thing(step):
    """A Python file or a layout path: made by what the Givens say of it."""
    if not mine(step):
        return False


@first("GivenDoes", "touch")
def given_touches(step):
    """`the kept change k1 touches the Python file p1`: a commit the world adds to the running task's branch that
    adds the Python file `<code>/<p1>.py`."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) != ("commit", "Python file"):
        return False
    _named(step)[n2] = Path(layout.DEFAULT["code"][0], "%s.py" % n2).as_posix()


@first("GivenDoes", "add")
def given_adds(step):
    """`the Python file p1 adds the layout path l1`: the index file of the default layout, as a path text."""
    if not mine(step):
        return False
    (k1, _), (k2, n2) = parts(step)
    if (k1, k2) != ("Python file", "layout path"):
        return False
    _named(step)[n2] = Path(layout.DEFAULT["spec"], "index.md").as_posix()
    step.context["layout_adds"] = step.names


@first("GivenDoes", "holds")
def given_holds(step):
    """`the workspace w1 holds the kept change k1`: the commit is on the branch of the task's worktree."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    if (k1, k2) != ("worktree", "commit"):
        return False


def _adding(step, name):
    """Once the batch is made: the commit adding the Python file with the layout path on the running task's branch."""
    if not step.context.get("layout_adds"):
        return
    file, path = (_named(step)[n] for n in step.context["layout_adds"])
    n = T.batch_name(step, name)
    for found in step.context["given"]["task"].values():
        if found["status"] != "running" or found["batch"] != name:
            continue
        b = B.ident(found["item"])
        tree = T.outside(step) / ("layout-%s" % b)
        T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, b))
        (tree / file).parent.mkdir(parents=True, exist_ok=True)
        (tree / file).write_text('"""A module."""\nfrom pathlib import Path\n\nINDEX = Path(%r)\n' % path)
        T.git(step, "add", file, cwd=tree)
        T.git(step, "commit", "-q", "-m", "a Python file\n\nItem: %s" % b, cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.append(_adding)


@first("ThenDoes", "name")
def then_names(step):
    """`the batches service names the layout path l1` (`the Python file p1`): refused, its text in what `work batch
    done` printed."""
    if not mine(step):
        return False
    kind, name = parts(step)[-1]
    if kind not in ("layout path", "Python file"):
        return False
    done, said = step.context["result"], _named(step)[name]
    assert done.returncode == 1 and said in done.stderr, (step.text, said, done.stdout, done.stderr)

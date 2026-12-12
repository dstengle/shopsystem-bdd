"""Handlers of batches' scenario of a task whose kept change pushes a Python file over the size limit (r300, i1343),
and whose scenario breaks too (r444, the scenario and its failure batches_handlers_failure_named's), each taking only a step of a scenario of its group (`mine`), first in its key's chain.

Over batches_world's batch, the running task's branch is given one more commit after the world's, citing its item,
that adds a Python file of the code (`layout.DEFAULT["code"]`) one line longer than the limit the Given names;
`work batch done` is run on the task (batches_handlers_parked's When) and the Then reads the Python file in what it
printed. The settings file that holds the size rule is the world's `.shop/delivery.toml` with `[code] rules =
["size"]`, committed on the base before the batch is made."""
import sys
from pathlib import Path

from plumbing import layout

T, F = (sys.modules[n] for n in ("shop_batches_world", "shop_world_four"))
four, parts = F.four, F.parts
B = sys.modules["shop_backlog_world"]
GROUPS = {"g300", "g444"}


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


def _world(step):
    return step.context.setdefault("size_named", {})


@first("GivenK", "Python file")
@first("GivenK", "size rule")
@first("GivenK", "settings file")
def given_thing(step):
    """A Python file, a size rule or a settings file: made by what the Givens say of it."""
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
    _world(step)[n2] = Path(layout.DEFAULT["code"][0], "%s.py" % n2).as_posix()
    _world(step)["file"] = n2


@first("GivenDoes", "exceed")
def given_exceeds(step):
    """`the Python file p1 exceeds `300``: the file is one line longer than the limit."""
    if not mine(step):
        return False
    _world(step)["lines"] = int(step.nps[0].strip("`")) + 1


@first("GivenDoes", "holds")
def given_holds(step):
    """`the settings file s1 holds the size rule s2`: its `[code] rules` holds `size`; `the workspace w1 holds the
    settings file s1`: the task's worktree holds it from the base."""
    if not mine(step):
        return False
    (k1, _), (k2, _) = parts(step)
    if (k1, k2) == ("settings file", "size rule"):
        step.context["delivery"] = step.context.get("delivery", T.DELIVERY) + '\n[code]\nrules = ["size"]\n'
        return None
    if (k1, k2) not in (("worktree", "commit"), ("worktree", "settings file")):
        return False


def _adding(step, name):
    """Once the batch is made: the commit adding the Python file over the limit on the running task's branch."""
    named = step.context.get("size_named", {})
    if "lines" not in named or "file" not in named:
        return
    file = named[named["file"]]
    n = T.batch_name(step, name)
    for found in step.context["given"]["task"].values():
        if found["status"] != "running" or found["batch"] != name:
            continue
        b = B.ident(found["item"])
        tree = T.outside(step) / ("size-%s" % b)
        T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (n, b))
        (tree / file).parent.mkdir(parents=True, exist_ok=True)
        (tree / file).write_text('"""A module."""\n' + "X = 1\n" * (named["lines"] - 1))
        T.git(step, "add", file, cwd=tree)
        T.git(step, "commit", "-q", "-m", "a long Python file\n\nItem: %s" % b, cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(tree))


T.AFTER_BATCH.append(_adding)


@first("ThenDoes", "name")
def then_names(step):
    """`the batches service names the Python file p1`: refused, its path in what `work batch done` printed."""
    if not mine(step):
        return False
    kind, name = parts(step)[-1]
    if kind != "Python file":
        return False
    done, said = step.context["result"], _world(step)[name]
    assert done.returncode == 1 and said in done.stderr, (step.text, said, done.stdout, done.stderr)

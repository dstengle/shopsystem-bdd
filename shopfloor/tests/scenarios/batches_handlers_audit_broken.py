"""Handlers of batches' scenario of a task whose audit check breaks in its workspace (r521, i1768), each taking only a
step of a scenario of its group (batches_handlers_checked's `mine`), first in its key's chain.

Over batches_world's batch, the base holds a step vocabulary, `vocab.py` among its scenario tests, whose
`load_handlers` runs each handler file beside it, as this context's own does; the running task's branch is given one
more commit citing its item that adds a handler file reading a module no one loaded, so that its import raises a
KeyError and the audit cannot run. `work batch done` is batches_handlers_parked's When; the Then reads the audit check
and the traceback in what it printed."""
import sys
from pathlib import Path

from plumbing import layout

B, T, F = (sys.modules[n] for n in ("shop_backlog_world", "shop_batches_world", "shop_world_four"))
W = sys.modules["shop_work_queue_world"]
BROKEN = {"g521"}
CHECK = "shop features vocab --check"
ABSENT = "shop_world_absent"
HANDLERS = '"""A handler file that fails to import."""\nimport sys\n\nW = sys.modules["%s"]\n' % ABSENT
VOCABULARY = '''"""A step vocabulary with a handler for every step, which runs each handler file beside it."""
import runpy
from pathlib import Path


def load_handlers(tests_dir):
    for path in sorted(Path(tests_dir).glob("*_handlers.py")):
        runpy.run_path(str(path))


def duplicates():
    return []


def lookup(template, term):
    return True
'''


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "batches" and bool(BROKEN & set(found.tags))


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "audit check")
def given_audit(step):
    """An audit check: the one the task's finish runs."""
    if not mine(step):
        return False


@first("GivenDoes", "fail")
def given_breaks(step):
    """`the audit check a1 breaks in the workspace w1` (its verb read as its key's, fail): the task's branch holds a
    handler file that fails to import."""
    if not mine(step):
        return False
    assert next(kind for kind, _ in F.parts(step)) == "audit check", step.text
    step.context["audit breaks"] = True


def _base(step):
    """Before the batch is made: the base's step vocabulary."""
    if mine(step):
        path = layout.located(step.repo).scenarios / "vocab.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(VOCABULARY)


def _change(step, name):
    """Once the batch is made: the commit adding the handler file on the running task's branch."""
    if not (mine(step) and step.context.get("audit breaks")):
        return
    lay = layout.located(step.repo)
    file = lay.relative(lay.scenarios / "shelf_handlers.py")
    for found in step.context["given"]["task"].values():
        if found["status"] != "running" or found["batch"] != name:
            continue
        b = B.ident(found["item"])
        top = T.outside(step) / ("audit-%s" % b)
        T.git(step, "worktree", "add", "-q", str(top), "%s-%s" % (T.batch_name(step, name), b))
        tree = top / W.prefix(step.repo)
        (tree / file).parent.mkdir(parents=True, exist_ok=True)
        (tree / file).write_text(HANDLERS)
        T.git(step, "add", file, cwd=tree)
        T.git(step, "commit", "-q", "-m", "a handler file\n\nItem: %s" % b, cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(top))


T.BEFORE_BATCH.append(_base)
T.AFTER_BATCH.append(_change)


@first("ThenDoes", "name")
def then_names(step):
    """`the batches service names the audit check a1`: refused, naming the command that could not run, with the
    traceback of the handler file that failed to import."""
    if not mine(step) or F.parts(step)[-1][0] != "audit check":
        return False
    done = step.context["result"]
    assert done.returncode == 1, (step.text, done.stdout, done.stderr)
    assert CHECK in done.stderr and "KeyError: '%s'" % ABSENT in done.stderr, (step.text, done.stdout, done.stderr)

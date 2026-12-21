"""Handlers of batches' scenarios of the checks `work batch done` runs itself (i1464): the lint of what a task's change
adds (r438-r440) and the audit of the steps of its item's scenarios (r443), each taking only a step of a scenario of its
groups (`mine`), first in its key's chain.

Over batches_world's batch, with `[code] rules = ["layout"]` in the world's `.shop/delivery.toml`, the running task's
branch is given one more commit citing its item that writes the Python file `src/<p1>.py`. The finding is ruff's unused
import of `os` in it: added by that commit, or, where the file holds it and adds none, held by the base's file and moved
to another line by the commit. For the audit the base holds a step vocabulary, `vocab.py` among its scenario tests, with
a handler for every step but the Thens. `work batch done` is batches_handlers_parked's When; the Thens read the finding
and the Python file, or the step of the item's own scenario, in what it printed."""
import re
import sys
from pathlib import Path

from plumbing import layout

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
parts = F.parts
LINTED, AUDITED = {"r438", "r439", "r440", "r510"}, {"r443"}
FINDING = "F401 [*] `os` imported but unused"
UNUSED = "import os\n\nX = 1\n"
VOCABULARY = '''"""A step vocabulary with a handler for every step but the Thens."""


def load_handlers(tests_dir):
    pass


def duplicates():
    return []


def lookup(template, term):
    return not template.startswith("Then")
'''


def _tags(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return set(found.tags) if found is not None and Path(found.feature.filename).stem == "batches" else set()


def mine(step, groups=LINTED | AUDITED):
    return bool(groups & _tags(step))


def world(step):
    return step.context.setdefault("checked", {"files": {}, "adds": set(), "held": set()})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        F.four(template, term, "batches")(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenK", "Python file")
@first("GivenK", "finding")
@first("GivenK", "analysis tool")
@first("GivenK", "layout rule")
@first("GivenK", "settings file")
@first("GivenK", "step")
def given_thing(step):
    """A thing made by what the Givens say of it."""
    if not mine(step):
        return False


@first("GivenDoes", "touch")
def given_touches(step):
    """`the kept change k1 touches the Python file p1`: the commit added to the task's branch writes `src/<p1>.py`."""
    if not mine(step, LINTED) or parts(step)[1][0] != "Python file":
        return False
    world(step)["files"][parts(step)[1][1]] = "src/%s.py" % parts(step)[1][1]


@first("GivenDoes", "add")
def given_adds(step):
    """`the Python file p1 adds the finding f1`: the base holds no such file; `the Python file p1 adds no finding`: the
    commit only moves the finding the base's file holds."""
    if not mine(step, LINTED):
        return False
    (_, file), (_, finding) = parts(step)
    if finding:
        world(step)["adds"].add(file)
    else:
        assert file in world(step)["held"], step.text


@first("GivenDoes", "holds")
def given_holds(step):
    """`the settings file s1 holds the layout rule l1`: its `[code] rules`; `the workspace w1 holds the settings file
    s1` (the kept change): the task's worktree holds it; `the Python file p1 holds the finding f1`: the base's does."""
    if not mine(step, LINTED):
        return False
    (k1, n1), (k2, _) = parts(step)
    if (k1, k2) == ("settings file", "layout rule"):
        step.context["delivery"] = step.context.get("delivery", T.DELIVERY) + '\n[code]\nrules = ["layout"]\n'
    elif (k1, k2) == ("Python file", "finding"):
        world(step)["held"].add(n1)
    elif (k1, k2) not in (("worktree", "commit"), ("worktree", "settings file")):
        return False


@first("GivenDoes", "fail")
def given_none_breaks(step):
    """`no scenario breaks in the workspace w1`: the world's `[batch] tests` pass."""
    if not (mine(step, LINTED) and step.text.startswith("no scenario ")):     # its verb read as its key's, fail
        return False


@first("GivenDoes", "has")
def given_has(step):
    """`the analysis tool a1 has the finding f1`: ruff's; `the step s2 has no handler`, `the scenario s1 has the step
    s2`: a Then of the item's scenario, which the base's step vocabulary has no handler for."""
    if not mine(step):
        return False
    pair = tuple(k for k, _ in parts(step))
    if pair == ("step", "handler"):
        world(step)["vocabulary"] = True
    elif pair not in (("analysis tool", "finding"), ("scenario", "step")):
        return False


def _base(step):
    """Before the batch is made: the base's Python file that holds the finding, and its step vocabulary."""
    if not mine(step):
        return
    for file in world(step)["held"]:
        path = step.repo / world(step)["files"][file]
        path.parent.mkdir(exist_ok=True)
        path.write_text(UNUSED)
    if world(step).get("vocabulary"):
        path = layout.located(step.repo).scenarios / "vocab.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(VOCABULARY)


def _change(step, name):
    """Once the batch is made: the commit writing the Python file on the running task's branch."""
    if not mine(step, LINTED):
        return
    assert "[code]" in step.context["delivery"], step.context["delivery"]
    for found in step.context["given"]["task"].values():
        if found["status"] != "running" or found["batch"] != name:
            continue
        b = B.ident(found["item"])
        top = T.outside(step) / ("checked-%s" % b)
        T.git(step, "worktree", "add", "-q", str(top), "%s-%s" % (T.batch_name(step, name), b))
        tree = top / W.prefix(step.repo)
        for file in world(step)["files"].values():
            (tree / file).parent.mkdir(parents=True, exist_ok=True)
            (tree / file).write_text('"""A module."""\n' + UNUSED)
            T.git(step, "add", file, cwd=tree)
        T.git(step, "commit", "-q", "-m", "a Python file\n\nItem: %s" % b, cwd=tree)
        T.git(step, "worktree", "remove", "--force", str(top))


T.BEFORE_BATCH.append(_base)
T.AFTER_BATCH.append(_change)


def _steps(step):
    """The steps of the scenario of the world's item, as its task's branch holds its feature."""
    item = next(iter(step.context["scenario_of"].values()))
    title = step.context["item_fields"][item]["title"]
    branch = "%s-%s" % (T.batch_name(step, "b1"), B.ident(item))
    lay = layout.located(step.repo)
    text = T.git(step, "show", "%s:%s" % (branch, lay.relative(lay.feature("work-queue"))))
    block = re.split(r"\n\s*@", text.split("Scenario: %s\n" % title, 1)[1])[0]
    return [line.strip().split(" ", 1)[1] for line in block.splitlines() if line.strip()]


@first("ThenDoes", "name")
def then_names(step):
    """Refused, naming the finding (the file, its line and ruff's text), the Python file's path, or the step: the Then of
    the item's own scenario, on its line of the feature, and no step of another scenario."""
    if not mine(step):
        return False
    kind, name = parts(step)[-1]
    if kind not in ("finding", "Python file", "step"):
        return False
    done = step.context["result"]
    assert done.returncode == 1, (step.text, done.stdout, done.stderr)
    if kind == "step":
        steps = _steps(step)
        said = re.findall(r"features/work-queue\.feature:\d+: (.*?) \| ", done.stderr)
        assert said and steps[-1] in said and set(said) <= set(steps), (step.text, steps, done.stderr)
        return None
    file = world(step)["files"][name] if kind == "Python file" else next(iter(world(step)["files"].values()))
    said = file if kind == "Python file" else "%s:2: %s" % (file, FINDING)
    assert said in done.stderr, (step.text, said, done.stdout, done.stderr)

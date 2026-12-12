"""Handlers of features/batches.feature for a parked item (b47): a park takes the item's lines out of `batch-<n>`
(g17), and `work batch done` on another task is not held up by a parked item's failing scenario (g18), nor by another
in-batch item's unbuilt scenario that passes (g19), over the world batches_handlers.py loads; see there."""
import sys

import backlog_items
import backlog_lines
import batch_broken
from vocab import handler

W, B, T = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world"))
local = W.local


@handler("GivenR", "proposes")
@handler("GivenDoes", "propose")
def item_proposes(step):
    """The requirement is one of the item's lines: the world gives the item its lines when it builds the batch."""
    item, requirement = step.names
    step.context.setdefault("proposed", {})[requirement] = item


@local("ThenDoes", "requirement")
def removes_requirement(step):
    """The run exited 0, and the ids of the item that proposes the requirement (or that it held before it was
    amended) are out of the spec and the `unbuilt:` of the batch's branch, or of the task's when the workspace is the
    one an earlier Then named the task's, where the lines commit laid them."""
    if step.term != "remove" or step.names[0] not in step.context.get("proposed", {}):
        return False
    done = step.context["result"]
    assert done.returncode == 0, done.stderr
    item = step.context["proposed"][step.names[0]]
    found = backlog_items.find(step.repo, B.ident(item))
    ids = step.context.get("dropped", {}).get(step.names[0]) or [      # the ids an amended item no longer holds (b460)
        i.split("#")[1] for i in backlog_lines.ids(backlog_lines.read(found, found.name))]
    assert ids, (step.text, "the item has no lines")
    batch = T.batch_name(step, next(iter(step.context["given"]["batch"])))
    task = step.context.get("workspace_of", {}).get(getattr(step, "workspace", None))
    branch = T.task_row(step, task)[1] if task else batch
    spec = T.git(step, "show", "%s:%s" % (branch, T.CAP))
    unbuilt = next(line for line in spec.splitlines() if line.startswith("unbuilt:"))
    for rid in ids:
        assert "[%s]" % rid not in spec and rid not in unbuilt.replace("[", " ").replace(",", " ").split(), (
            step.text, branch, rid, spec)


def scenario_of(step):
    scenario, item = step.names
    step.context.setdefault("scenario_of", {})[scenario] = item


B.OF_GIVENS["scenario"] = scenario_of


@local("GivenK_C", "scenario")
def scenario_not_passing(step):
    """The batch's tests fail while the feature holds the scenario of the item (its group, titled as the item is)."""
    if step.text.split(" is ", 1)[1] != "not passing":
        return False
    step.context["failing"] = step.context["scenario_of"][step.names[0]]


@local("GivenK_C", "scenario")
def scenario_passing(step):
    """The item's unbuilt scenario passes in the batch's tests: a pytest run of the feature with `-p work_items`."""
    if step.text.split(" is ", 1)[1] != "passing":
        return False
    step.context["passing"] = step.context["scenario_of"][step.names[0]]


def passing_tests(step, task):
    """`[batch] tests` that run, in the task's worktree, the passing item's scenario under the plugin's pytest plugin,
    every step bound to a step that passes; the task is the world's own in-batch item's, so the passing scenario is
    another item's, which only that item's task workspace holds (b874): its `features/work-queue.feature` read off
    that task's branch once the batch is made (`passing_feature`)."""
    B.write_item(step, T.OWN_IN, title="an item the world builds", status="in-batch")
    T.given(step, "item", T.OWN_IN)
    T.given(step, "task", task).setdefault("item", T.OWN_IN)
    return bound_tests(step, T.outside(step) / "passing" / "work-queue.feature",
                       step.context["item_fields"][step.context["passing"]]["title"])


def passing_feature(step, name):
    """Once the batch is made, the passing item's feature written beside the bound test, as its task's branch holds
    it."""
    item = step.context.get("passing")
    if not item:
        return
    path = T.outside(step) / "passing" / "work-queue.feature"
    path.parent.mkdir(exist_ok=True)
    path.write_text(T.git(step, "show", "%s-%s:features/work-queue.feature" % (T.batch_name(step, name),
                                                                            B.ident(item))))


T.AFTER_BATCH.append(passing_feature)


def bound_tests(step, feature, title):
    """`[batch] tests` that run the scenario `title` of `feature` under the plugin's pytest plugin, every step bound
    to a step that passes; with no `feature`, the one of the worktree the tests run in."""
    test = T.outside(step) / "passing" / "test_passing.py"
    test.parent.mkdir(exist_ok=True)
    where = repr(str(feature)) if feature else "__import__('os').path.abspath('features/work-queue.feature')"
    test.write_text("from pytest_bdd import given, parsers, scenario, then, when\n\n\n@scenario(%s, %r)\n"
                    "def test_passing():\n    pass\n\n\n@given(parsers.re('.*'))\ndef _given():\n    pass\n\n\n"
                    "@when(parsers.re('.*'))\ndef _when():\n    pass\n\n\n@then(parsers.re('.*'))\ndef _then():\n"
                    "    pass\n" % (where, title))
    return "[batch]\ntests = 'python3 -m pytest -q -p work_items -p no:cacheprovider %s'\n" % test


def failing_tests(step):
    """`[batch] tests` that exit 1 while `features/work-queue.feature` holds the failing item's scenario, naming its
    test as pytest's short summary does (r336)."""
    title = step.context["item_fields"][step.context["failing"]]["title"]
    failed = "FAILED tests/scenarios/test_work_queue.py::%s - broken" % batch_broken.test_name(title)
    check = ("import pathlib, sys; b = %r in pathlib.Path('features/work-queue.feature').read_text(); "
             "b and print(%r); sys.exit(b)" % ("Scenario: %s\n" % title, failed))
    return "[batch]\ntests = '''python3 -c \"%s\"'''\n" % check


def _task(step):
    """The task the When names, with or without its batch (batches r298)."""
    return next((name for name in step.names if name in step.context["given"].get("task", {})), step.names[-1])


@handler("WhenRuns", "`work batch done`")
def batch_done(step):
    """`work batch done` on the task, each running task given its worktree on its branch first."""
    task = _task(step)
    if step.context.get("failing"):
        _, code, rules = step.context.get("delivery", "").partition("\n[code]\n")     # the code rules a Given held (r444)
        step.context["delivery"] = failing_tests(step) + code + rules
    if step.context.get("passing"):
        step.context["delivery"] = passing_tests(step, task)
    if step.context.get("venv"):            # the default tests, which the virtual environment runs (b449)
        step.context["delivery"] = step.context.get("venv_delivery", "")      # or those the settings hold (b940)
    T.prepare(step)
    T.ensure_batch(step)
    T.batch_git.trees_dir(step.repo)        # its `.gitignore`, as `work batch resume` leaves it
    for name, found in step.context["given"]["task"].items():    # and the done task it finishes again (r335)
        if found["status"] == "running" or (name == task and found["status"] == "done"):
            batch = T.batch_name(step, found["batch"])
            tree = step.repo / ".shop" / "worktrees" / ("%s-%s" % (batch, T.task_id(step, name)))
            T.git(step, "worktree", "add", "-q", str(tree), "%s-%s" % (batch, B.ident(found["item"])))
    batch = T.batch_name(step, step.context["given"]["task"][task]["batch"])
    T.run_batch(step, "done", batch, T.task_id(step, task))


@handler("ThenK_A", "task")
def task_is(step):
    status, _ = T.task_row(step, step.names[0])
    wanted = B.bare(step.values[0])
    assert (status != wanted) if " is not " in step.text else (status == wanted), (step.text, status,
                                                                                  step.context["result"].stderr)

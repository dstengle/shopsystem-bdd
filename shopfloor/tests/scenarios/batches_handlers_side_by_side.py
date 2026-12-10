"""Handlers of batches' line of a task finished while another task's tests run (r315, i1378, i1358 D23), first in
their keys' chains: "the task t1 has the test run t2" with "the test run t2 has no duration" makes t1 a running task
of the world's own in-batch item, whose `work batch done` is started beside the When's: just before the When's run
(batches_world's `BEFORE_RUN`), once the world is built, t1's done is started in the background and its test run held
open (the bound test waits at import, outside a `--collect-only` run, until it is released), and the When's done runs
only once t1's tests have started. The Then releases t1's tests and waits for its done, which completes too, before
the chain's Then reads the task's status."""
import sys
import time

import shop_run
from plumbing import plugin_home

W, B, T, F = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world", "shop_batches_world",
                                       "shop_world_four"))
four, parts = F.four, F.parts
BOTH = ("backlog", "batches")
GROUPS = {"g315"}
GATE = "SHOPSYSTEM_SIDE_BY_SIDE_GATE"
HELD = ("\n\nimport os as _os, pathlib as _pathlib, sys as _sys, time as _time\n"
        "if _os.environ.get(%r) and '--collect-only' not in _sys.argv:\n"
        "    _gate = _pathlib.Path(_os.environ[%r])\n"
        "    (_gate / 'started').touch()\n"
        "    for _ in range(1200):\n"
        "        if (_gate / 'released').exists():\n"
        "            break\n"
        "        _time.sleep(0.05)\n" % (GATE, GATE))
WAIT = 60
requested = sys.modules["vocab"].vocab4.requested


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("/batches.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault("side by side", {})


def first(template, term):
    """`four`, the handler put first in its key's chain."""
    def mark(fn):
        four(template, term, *BOTH)(fn)
        chain = F.CHAINS[(template, term)]
        chain.insert(0, chain.pop())
        return fn
    return mark


@first("GivenDoes", "has")
def has(step):
    """`the test run t2 has no duration`: the run is still running when the When's finish starts; `the task t1 has
    the test run t2`: t1 a running task of the world's own in-batch item, finished beside the When's task."""
    if not mine(step):
        return False
    (k1, n1), (k2, n2) = parts(step)
    if (k1, k2) == ("test run", "duration"):
        world(step).setdefault("open", set()).add(n1)
    elif (k1, k2) == ("task", "test run"):
        world(step)["runs"] = (n1, n2)
        B.write_item(step, T.OWN_IN, title="an item the world builds", status="in-batch")
        T.given(step, "item", T.OWN_IN)
        T.given(step, "task", n1).update(item=T.OWN_IN, status="running")
    else:
        return False


def gate(step):
    return T.outside(step) / "gate"


def started(step):
    """Just before the When's `work batch done`: t1's done started in the background, its tests held open at the
    bound test's import, and the When's run let go once they have started."""
    if not world(step).get("runs") or "process" in world(step):
        return
    task, run = world(step)["runs"]
    assert run in world(step).get("open", ()), (step.text, "the test run of the task has a duration")
    bound = T.outside(step) / "passing" / "test_passing.py"
    with open(bound, "a", encoding="utf-8") as out:
        out.write(HELD)
    gate(step).mkdir()
    step.request.addfinalizer(lambda: (gate(step) / "released").touch())
    B.index(step)
    B.ensure_items(step)
    W.init(step.repo)
    found = step.context["given"]["task"][task]
    world(step)["process"] = shop_run.start(
        plugin_home.SCRIPTS / "work", "batch", "done", T.batch_name(step, found["batch"]), T.task_id(step, task),
        cwd=step.repo, env=dict(T.env(step), **{GATE: str(gate(step))}))
    for _ in range(WAIT * 20):
        if (gate(step) / "started").exists() or world(step)["process"].poll() is not None:
            break
        time.sleep(0.05)
    assert (gate(step) / "started").exists(), (step.text, "the other task's tests did not start",
                                                shop_run.ran(world(step)["process"], timeout=WAIT).stderr)


T.BEFORE_RUN.append(started)


@first("ThenDoes", "set")
def other_completes(step):
    """Before the chain's Then: the When's done ran while t1's tests were held open, then t1's tests are let go and
    its done completes too, neither refused as changed while its tests ran."""
    if not mine(step) or "process" not in world(step) or world(step).get("joined"):
        return False
    world(step)["joined"] = True
    assert not (gate(step) / "released").exists(), (step.text, "the other task's tests ended before the When's done")
    (gate(step) / "released").touch()
    other = shop_run.ran(world(step)["process"], timeout=WAIT * 2)
    assert other.returncode == 0, (step.text, "the other task's done", other.stdout, other.stderr)
    return False

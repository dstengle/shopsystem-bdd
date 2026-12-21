"""batch_driving (batches r413-r417, i1472) where the scenarios, whose runs are the batch workflow's, do not reach: a
run of the same session taking its batch over, a process whose id was used again, one of two runs started at once, the
graph's entry routed for a compiled graph, whose process holds the batch, and the run with the graph runner, which
ends its driving run whatever the graph ended with."""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace

import batch_driving
import batch_git
import batch_graph_run
import batch_plan
import batch_route
import graph_library
import pytest
from batch_driving import GRAPH_RUNNER, HELD, WORKFLOW
from plumbing.shop_refused import Refused


@pytest.fixture
def root(tmp_path, monkeypatch):
    batch_git.git(tmp_path, "init", "-q")
    monkeypatch.delenv(batch_driving.MARK, raising=False)
    within(monkeypatch, "one", os.getpid())
    return tmp_path


@pytest.fixture
def other():
    """A process that runs until the test ends."""
    ran = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(600)"])
    yield ran
    ran.kill()
    ran.wait()


def within(monkeypatch, session, pid):
    monkeypatch.setenv("CLAUDE_CODE_SESSION_ID", session)
    monkeypatch.setenv("CLAUDE_PID", str(pid))


def batch(status="building"):
    return batch_plan.Batch("batch-1", "batch/x/batch-1", status, "main", "0" * 40, "batch-1", None)


def statuses(root):
    return [r["status"] for r in batch_driving.kept(root, "batch-1")]


def test_a_new_run_of_the_same_session_takes_the_workflows_batch_over(root):
    first = batch_driving.take(root, batch(), WORKFLOW)
    second = batch_driving.take(root, batch(), WORKFLOW)
    assert first != second and statuses(root) == ["ended", "running"]


def test_the_graph_runners_batch_is_held_against_its_own_session_too(root):
    first = batch_driving.take(root, batch(), GRAPH_RUNNER)
    with pytest.raises(Refused) as refused:
        batch_driving.take(root, batch(), WORKFLOW)
    assert refused.value.reason == HELD and refused.value.names == ["driving run:%s" % first]


def test_a_process_id_used_again_is_not_taken_for_the_run(root, monkeypatch):
    first = batch_driving.take(root, batch(), WORKFLOW)
    batch_driving._changed(root, first, process={"id": os.getpid(), "started": "before"})
    within(monkeypatch, "two", os.getpid())
    assert batch_driving.take(root, batch(), WORKFLOW) and statuses(root) == ["ended", "running"]


def test_a_killed_process_not_yet_read_by_its_parent_does_not_run():
    ran = subprocess.Popen([sys.executable, "-c", ""], stdout=subprocess.PIPE)
    ran.stdout.read()
    os.waitid(os.P_PID, ran.pid, os.WEXITED | os.WNOWAIT)
    assert batch_driving.started(ran.pid) is None
    ran.wait()


def test_of_runs_started_at_once_one_gets_the_batch(root):
    def start(_):
        try:
            return batch_driving.take(root, batch(), GRAPH_RUNNER)
        except Refused:
            return None
    with ThreadPoolExecutor(8) as pool:
        assert len(set(pool.map(start, range(8)))) == 1      # one process's, which holds it once
    assert statuses(root) == ["running"]


@pytest.mark.parametrize("status", ["awaiting-merge", "merged", "abandoned"])
def test_a_batch_no_run_drives_on_is_not_held(root, status):
    assert batch_driving.take(root, batch(status), WORKFLOW) is None
    assert batch_driving.enter(root, batch(status)) is None and statuses(root) == []


def routed(root, monkeypatch, status="building"):
    monkeypatch.setattr(batch_plan, "find", lambda _root, _name: batch(status))
    args = SimpleNamespace(lines=False, batch="batch-1", node="batches.run", outcome=None, reply=None, task=None,
                           item=None, finding=None, open_question=None)
    return batch_route.route(root, args).content


def test_the_graphs_entry_holds_the_batch_by_the_process_that_asked_for_the_route(root, monkeypatch):
    assert [r["operation"] for r in routed(root, monkeypatch)["requests"]] == ["batches.resume"]
    held = batch_driving.holder(root, "batch-1")
    assert held["by"] == GRAPH_RUNNER and held["process"]["id"] == os.getppid()
    assert routed(root, monkeypatch)["ends"] is None and statuses(root) == ["running"]      # its own run, again


@pytest.mark.parametrize("status", ["building", "in-review"])
def test_the_graphs_entry_is_refused_while_another_run_holds_the_batch(root, monkeypatch, other, status):
    within(monkeypatch, "two", other.pid)
    name = batch_driving.take(root, batch(), WORKFLOW)
    within(monkeypatch, "one", os.getpid())
    found = routed(root, monkeypatch, status)
    assert found["requests"] == []
    assert found["ends"] == {"outcome": "refused", "reason": HELD, "names": ["driving run:%s" % name]}


def test_the_graphs_entry_is_the_run_its_starter_names(root, monkeypatch):
    name = batch_driving.take(root, batch(), GRAPH_RUNNER)
    monkeypatch.setenv(batch_driving.MARK, name)
    assert routed(root, monkeypatch)["ends"] is None and statuses(root) == ["running"]


GRAPH = """import json, os, sys
print(json.dumps({"outcome": "done", "process": os.getpid(), "held": open(%r).read(), "run": os.environ[%r]}))
"""


@pytest.fixture
def graph(root, monkeypatch):
    """A batch whose compiled graph is a stand-in that prints what held the batch as it ran."""
    held = batch()
    path = batch_driving.where(root, "batch-1").with_name("graph-1.py")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(GRAPH % (str(batch_driving.where(root, "batch-1")), batch_driving.MARK))
    monkeypatch.setattr(graph_library, "installed", lambda: True)
    monkeypatch.setattr(batch_plan, "find", lambda _root, _name: held)
    monkeypatch.setattr(batch_graph_run, "compiled", lambda *_: path)
    return path


def test_the_graph_runners_run_ends_its_driving_run(root, graph):
    assert batch_graph_run.driven(root, "batch-1").outcome == "done"
    ran = json.loads(next(graph.parent.glob("graph-run-*.json")).read_text())
    [kept] = batch_driving.kept(root, "batch-1")
    assert ran["run"] == kept["name"] and kept["status"] == "ended" and kept["process"]["id"] == ran["process"]


def test_the_graph_runners_run_that_fails_ends_its_driving_run(root, graph, monkeypatch):
    monkeypatch.setattr(batch_graph_run, "compiled", lambda *_: 1 / 0)
    with pytest.raises(ZeroDivisionError):
        batch_graph_run.driven(root, "batch-1")
    assert statuses(root) == ["ended"]


def test_the_graph_runners_run_is_refused_before_a_compile(root, graph, monkeypatch, other):
    within(monkeypatch, "two", other.pid)
    batch_driving.take(root, batch(), WORKFLOW)
    within(monkeypatch, "one", os.getpid())
    monkeypatch.setattr(batch_graph_run, "compiled", lambda *_: pytest.fail("compiled"))
    with pytest.raises(Refused) as refused:
        batch_graph_run.driven(root, "batch-1")
    assert refused.value.reason == HELD and statuses(root) == ["running"]


def test_a_driving_run_not_kept_is_not_ended(root):
    for name in ("driving-run-1", "batch-1-graph-runner-1-one"):
        with pytest.raises(Refused):
            batch_driving.cmd_end(SimpleNamespace(root=root, driving_run=name))
    assert batch_driving.kept(root, "batch-1") == []

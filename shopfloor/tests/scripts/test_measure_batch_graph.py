"""A batch the graph runner ran, read from its run log (measure_batch_graph, measurement r18-r26, i1474): the role of an
agent's session by its node run's operation, a script command's node run in none, the first node run's start, the
sessions of the review node runs in order, a line that is no entry passed over, no run log read as none, and a build
that timed out in its role, its requests no digression."""
import datetime
import json
import subprocess

import batch_git
import langgraph_log
import langgraph_runtime as rt
import measure_batch_graph
import measure_batch_read
import measure_batch_startup


def entry(operation, session, start="2026-12-01T10:00:00.000+00:00"):
    return {"run": 1, "operation": operation, "task": None, "start": start, "session": session}


def log(root, *lines):
    folder = batch_git.trees_path(root) / "batch-1-driver"
    folder.mkdir(parents=True)
    (folder / "node-runs.jsonl").write_text("".join(lines), encoding="utf-8")


def test_roles_by_operation_and_the_first_start(tmp_path):
    rows = [entry("batches.finish", None, "2026-12-01T09:00:00.000+00:00"), entry("implementers.build", "s1"),
            entry("implementers.repair", "s2"), entry("implementers.look at", "s3"),
            entry("implementers.correct", "s4"), entry("reviews.review", "s5"), entry("reviews.review", "s6")]
    log(tmp_path, *(json.dumps(r) + "\n" for r in rows[:3]), "not json\n", *(json.dumps(r) + "\n" for r in rows[3:]))
    runs = measure_batch_graph.read(tmp_path, "batch-1")
    assert runs.roles == {"s1": "implementing", "s2": "implementing", "s3": "implementing", "s4": "fixing",
                          "s5": "review", "s6": "review"}
    assert runs.reviews == ["s5", "s6"] and runs.first.hour == 9
    assert measure_batch_graph.driver(runs) == "graph runner"


def test_the_cost_difference_is_said_over_5_percent_either_way(tmp_path):
    """measurement r35, r39 (i1833): each session at the most its node runs give, a mend's cost being the running total
    of the session it resumed; a session of no node run left out, and a cost of none counted as 0."""
    rows = [dict(entry("implementers.build", "s1"), cost=1.0), dict(entry("reviews.review", "s2"), cost=0.8),
            dict(entry("reviews.mend", "s2"), cost=1.0), dict(entry("implementers.repair", "s3"), cost=None)]
    log(tmp_path, *(json.dumps(r) + "\n" for r in rows))
    runs = measure_batch_graph.read(tmp_path, "batch-1")

    def apart(cost):
        return measure_batch_graph.cost_difference(runs, [
            {"session": "s1", "cost": 1.0}, {"session": "s2", "cost": cost}, {"session": "s3", "cost": None},
            {"session": "starter", "cost": 9.0}])
    assert apart(1.0) is None and apart(1.1) is None and apart(0.9) is None       # 5 percent does not exceed it
    assert apart(1.2) == {"percent": 10.0, "agent_cost": 2.2, "node_cost": 2.0}
    assert apart(0.8) == {"percent": -10.0, "agent_cost": 1.8, "node_cost": 2.0}


def test_no_cost_difference_without_a_node_cost(tmp_path):
    assert measure_batch_graph.cost_difference(None, [{"session": "s1", "cost": 1.0}]) is None
    log(tmp_path, json.dumps(entry("implementers.build", "s1")) + "\n")
    runs = measure_batch_graph.read(tmp_path, "batch-1")
    assert measure_batch_graph.cost_difference(runs, [{"session": "s1", "cost": 1.0}]) is None


def test_no_run_log_is_the_workflow(tmp_path):
    runs = measure_batch_graph.read(tmp_path, "batch-1")
    assert runs is None and measure_batch_graph.driver(runs) == "workflow"


def test_a_build_that_timed_out_is_in_its_role_and_no_digression(monkeypatch, tmp_path):
    """Its entry names the session it was started with, though no final result does (adapter decision 0015)."""
    started = []

    class Late:
        def __init__(self, args, **_):
            started.append(args)

        def communicate(self, timeout=None):
            if timeout:
                raise subprocess.TimeoutExpired("claude", timeout)
            return "", ""

        def terminate(self):
            pass
    log(tmp_path)
    folder = batch_git.trees_path(tmp_path) / "batch-1-driver"
    monkeypatch.setattr(rt.subprocess, "Popen", Late)
    monkeypatch.setitem(langgraph_log.RUN_LOG, "folder", str(folder))
    monkeypatch.setitem(rt.FOLDER, "run", str(folder))
    build = {"operation": "implementers.build", "invokes": {"plugin agent": "batch-implementer"}}
    monkeypatch.setattr(rt, "GRAPH", {"nodes": [build], "route": {"command": "work batch route", "options": [],
                                                                  "parameters": []}})
    monkeypatch.setattr(rt, "run_script", lambda _command, _words: rt.reply("returned", content={}))
    rt.runner(build)({"inputs": {"batch": "batch-1"}})
    [args] = started
    session = args[args.index("--session-id") + 1]
    runs = measure_batch_graph.read(tmp_path, "batch-1")
    assert runs.roles == {session: "implementing"}
    at = runs.first + datetime.timedelta(minutes=5)
    request = measure_batch_read.Request("q1", session, None, at, "claude-opus-5-5", 1, 0, 0, 0, 1)
    window = (runs.first - datetime.timedelta(hours=1), runs.first + datetime.timedelta(hours=2))
    ours, digressions, _ = measure_batch_startup.split([request], {}, "batch-1", window, runs)
    assert ours == [request] and digressions == []

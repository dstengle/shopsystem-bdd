"""A run's log of its node runs (the LangGraph adapter's r26-r32, i1471, adapter decision 0014): an entry of exactly
its fields for each node run, kept when its reply is read and before it is routed, so also of one the route refuses;
an agent's session, tokens and permission denials read off its final result, kept of one that is an error; of one that
gave none, the session id it was started with and the other two null (adapter decision 0015); appends side by side each a whole line; and the log of a run of a batch in the batch's driver
folder, where a second run appends to it, else in the run folder the run is given."""
import importlib.util
import json
import subprocess
import types
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta

import langgraph_log as log
import langgraph_runtime as rt
import langgraph_source
import pytest
from plumbing import layout

FIELDS = ["run", "operation", "task", "start", "duration", "outcome", "reason", "cost", "tokens",
          "permission denials", "session"]
ROUTE = {"command": "work batch route", "options": ["--outcome", "--reply", "--task"],
         "parameters": [{"name": "batch", "positional": 1, "option": None, "flag": False, "kind": "batch"},
                        {"name": "node run", "positional": None, "option": "--from", "flag": False, "kind": None}]}
BUILD = {"operation": "implementers.build", "invokes": {"plugin agent": "batch-implementer"}}
FINISH = {"operation": "batches.finish", "invokes": {"script command": "work finish"}}
REQUEST = {"operation": "implementers.build", "batch": "batch-1", "task": "t1"}
RESULT = {"type": "result", "structured_output": {"outcome": "done"}, "is_error": False, "total_cost_usd": 0.5,
          "session_id": "s-1",
          "usage": {"input_tokens": 3, "output_tokens": 5, "cache_read_input_tokens": 7,
                    "cache_creation_input_tokens": 11, "service_tier": "standard"},
          "permission_denials": [{"tool_name": "Bash", "tool_use_id": "u1", "tool_input": {"command": "ls"}}]}
TOKENS = {"input": 3, "output": 5, "cache read": 7, "cache creation": 11}


def entries(folder):
    return [json.loads(x) for x in (folder / log.LOG_FILE).read_text().splitlines()]


@pytest.fixture
def runs(monkeypatch, tmp_path):
    """A run whose log is in `tmp_path`, the route returning nothing after a node run."""
    monkeypatch.setattr(rt, "GRAPH", {"route": ROUTE, "nodes": [BUILD, FINISH]})
    monkeypatch.setitem(rt.FOLDER, "run", str(tmp_path))
    monkeypatch.setitem(log.RUN_LOG, "folder", str(tmp_path))
    monkeypatch.setattr(rt, "run_script", lambda command, _words: rt.reply("returned", content={}))
    return tmp_path


def claude(monkeypatch, said, stuck=False):
    """`claude -p` stood in for: it prints `said`, or, `stuck`, outlasts its time; the arguments of each start."""
    started = []

    class Process:
        def __init__(self, args, **_kwargs):
            started.append(args)

        def communicate(self, timeout=None):
            if stuck and timeout:
                raise subprocess.TimeoutExpired("claude", timeout)
            return said if isinstance(said, str) else json.dumps(said), ""

        def terminate(self):
            pass
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    return started


def session_given(args):
    """The session id a claude run is started with, a UUID."""
    return str(uuid.UUID(args[args.index("--session-id") + 1]))


def test_an_agent_s_node_run_is_an_entry_of_exactly_its_fields(monkeypatch, runs):
    claude(monkeypatch, RESULT)
    last = rt.runner(BUILD)({"inputs": {"batch": "batch-1"}, "request": REQUEST})["last"]
    [entry] = entries(runs)
    assert list(entry) == FIELDS
    start = datetime.fromisoformat(entry["start"])
    assert start.utcoffset() == timedelta(0) and entry["start"][19] == "." and entry["start"][23:] == "+00:00"
    assert isinstance(entry["duration"], float) and entry["duration"] >= 0
    assert {k: v for k, v in entry.items() if k not in ("start", "duration")} == {
        "run": last["id"], "operation": "implementers.build", "task": "t1", "outcome": "done", "reason": None,
        "cost": 0.5, "tokens": TOKENS, "permission denials": [{"tool": "Bash", "input": {"command": "ls"}}],
        "session": "s-1"}


def test_a_script_command_s_node_run_costs_nothing_and_has_no_session(monkeypatch, runs):
    def said(command, _words):
        return rt.reply("returned", content={}) if command == ROUTE["command"] else rt.reply("refused", "failed test")
    monkeypatch.setattr(rt, "run_script", said)
    rt.runner(FINISH)({"inputs": {"batch": "batch-1"}})
    [entry] = entries(runs)
    assert list(entry) == FIELDS and (entry["outcome"], entry["reason"], entry["cost"]) == ("refused", "failed test", 0)
    assert [entry[k] for k in ("task", "tokens", "permission denials", "session")] == [None] * 4


def test_the_entry_node_s_run_has_no_outcome(runs):
    rt.runner({"operation": "batches.run", "invokes": None})({"inputs": {"batch": "batch-1"}})
    [entry] = entries(runs)
    assert list(entry) == FIELDS and entry["operation"] == "batches.run" and entry["outcome"] is None


def test_an_agent_that_gave_no_final_result_has_its_session_alone_and_one_that_is_an_error_keeps_its_figures(
        monkeypatch, runs):
    state = {"inputs": {"batch": "batch-1"}, "request": REQUEST}
    first = claude(monkeypatch, "no JSON")
    rt.runner(BUILD)(state)
    second = claude(monkeypatch, "", stuck=True)
    rt.runner(BUILD)(state)
    claude(monkeypatch, {**RESULT, "is_error": True, "result": "overloaded", "permission_denials": []})
    rt.runner(BUILD)(state)
    silent, late, wrong = entries(runs)
    assert [e["outcome"] for e in (silent, late, wrong)] == ["broken"] * 3 and late["reason"] == "timed out"
    for entry, [args] in ((silent, first), (late, second)):
        assert [entry[k] for k in ("cost", "tokens", "permission denials")] == [0, None, None]
        assert entry["session"] == session_given(args)
    assert silent["session"] != late["session"]
    assert [wrong[k] for k in ("reason", "cost", "tokens", "permission denials", "session")] == [
        "overloaded", 0.5, TOKENS, [], "s-1"]


def test_a_duration_leaves_the_routing_out_and_the_entry_is_kept_before_it(monkeypatch, runs):
    """The node run the route then refuses is in the log when the route is asked."""
    times = iter([10.0, 12.5, 99.0])
    monkeypatch.setattr(log, "time", types.SimpleNamespace(monotonic=lambda: next(times)))
    seen = []

    def route(_command, _words):
        seen.extend(entries(runs))
        return rt.reply("refused", errors=[{"reason": "r", "names": []}])
    monkeypatch.setattr(rt, "run_script", route)
    claude(monkeypatch, RESULT)
    out = rt.runner(BUILD)({"inputs": {"batch": "batch-1"}, "request": REQUEST})
    assert out["last"]["refused"] and [e["duration"] for e in seen] == [2.5] and entries(runs) == seen


def test_a_script_s_bad_usage_is_an_entry_though_never_routed(monkeypatch, runs):
    monkeypatch.setattr(rt, "run_script", lambda _c, _w: rt.reply("refused", rt.BAD_USAGE))
    rt.runner(FINISH)({"inputs": {"batch": "batch-1"}})
    assert [e["reason"] for e in entries(runs)] == [rt.BAD_USAGE]


def test_node_runs_ending_side_by_side_are_each_a_whole_line(runs):
    said = rt.reply("done", "x" * 20000)
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(lambda k: log.log_node_run("r%d" % k, "a", {}, said, log.begun()), range(200)))
    assert sorted(e["run"] for e in entries(runs)) == sorted("r%d" % k for k in range(200))


def test_a_run_with_no_log_keeps_none(monkeypatch, tmp_path):
    monkeypatch.setitem(log.RUN_LOG, "folder", None)
    monkeypatch.chdir(tmp_path)
    log.log_node_run("r1", "a", {}, rt.reply("done"), log.begun())
    assert not list(tmp_path.iterdir())


def ran(monkeypatch, root, *args):
    """A graph of batches.run, then a build of t1, then the exit, written over the context `root` and run by its own
    main with `args`: the log's entries are what it leaves."""
    nodes = [{"operation": "batches.run", "invokes": None}, {**FINISH, "parameters": []}]
    source = langgraph_source.source(root, {"entry": "batches.run", "nodes": nodes, "route": ROUTE, "takes": []})
    written = root / "graph.py"
    written.write_text(source)
    found = importlib.util.spec_from_file_location("graph", written)
    graph = importlib.util.module_from_spec(found)
    found.loader.exec_module(graph)

    def process(words, **_):
        said = {"outcome": "done"}
        if "route" in words:
            first = words[words.index("--from") + 1] == "batches.run"
            request = {"operation": "batches.finish", "batch": "batch-1", "task": "t1"}
            said = {"outcome": "returned", "content": {"requests": [request] if first else [],
                                                       "ends": None if first else {"outcome": "done"}}}
        return types.SimpleNamespace(stdout=json.dumps(said), stderr="")
    graph.subprocess = types.SimpleNamespace(run=process)
    monkeypatch.setattr("sys.argv", ["graph", *args])
    graph.main()


def test_a_batch_s_run_logs_in_its_driver_folder_and_a_second_run_appends(monkeypatch, tmp_path):
    for _ in range(2):
        ran(monkeypatch, tmp_path, "--inputs", '{"batch": "batch-1"}')
    driver = layout.located(tmp_path).worktrees / "batch-1-driver"
    kept = entries(driver)
    assert [(e["operation"], e["task"]) for e in kept] == [("batches.run", None), ("batches.finish", "t1")] * 2
    assert all((driver / ("%s.json" % e["run"])).is_file() for e in kept if e["task"])


def test_the_driver_folder_is_under_the_worktrees_folder_the_settings_name(monkeypatch, tmp_path):
    settings = layout.located(tmp_path).delivery
    settings.parent.mkdir(parents=True)
    settings.write_text('[batch]\nworktrees = "trees"\n')
    ran(monkeypatch, tmp_path, "--inputs", '{"batch": "batch-1"}')
    assert len(entries(tmp_path / "trees" / "batch-1-driver")) == 2


def test_a_run_given_its_run_folder_logs_there(monkeypatch, tmp_path):
    ran(monkeypatch, tmp_path, "--inputs", '{"batch": "batch-1"}', "--run-folder", str(tmp_path / "mine"))
    assert len(entries(tmp_path / "mine")) == 2 and not layout.located(tmp_path).worktrees.exists()


def test_a_run_of_no_batch_has_a_new_run_folder():
    for inputs in ({}, {"note": "n1"}, {"batch": "../x"}):
        folder = log.run_folder(None, inputs)
        assert folder != log.run_folder(None, inputs) and "driver" not in folder

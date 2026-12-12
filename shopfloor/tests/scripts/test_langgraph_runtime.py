"""The runtime of a graph `spec compile --target langgraph` writes, wiring only (decision 0193, i1383): a node run's
arguments the things of the next request it takes, its routing the route command called with the run's things, the
node, its outcome, its reply's file and the things its request holds that the route takes; the edges out of a node a
Send per next request naming a thing beyond the run's own, with the reply it follows, a plain edge for one naming
only the run's things, a Send of the exit for the exit node; a route's refusal refusing the run with the node runs
before it, a script's bad usage failing it as broken, a request lacking a thing of the entry operation refused, and a
run ending with no exit refused naming its last node runs; and the graph's source runs alone, its graph built on a
stand-in of LangGraph's StateGraph that records its nodes and edges."""
import importlib.util
import json
import sys
import types

import langgraph_nodes
import langgraph_runtime as rt
import pytest

ROUTE = {"command": "work batch route",
         "parameters": [{"name": "batch", "positional": 1, "option": None, "flag": False, "kind": "batch"},
                        {"name": "node run", "positional": None, "option": "--from", "flag": False, "kind": None}],
         "options": ["--outcome", "--reply", "--task", "--item", "--finding"]}
NODE = {"operation": "implementers.build", "invokes": {"script command": "work build"},
        "parameters": [{"name": "batch", "positional": 1, "option": None, "flag": False, "kind": "batch"},
                       {"name": "task", "positional": None, "option": "--task", "flag": False, "kind": "task"},
                       {"name": "file", "positional": None, "option": "--file", "flag": False, "kind": None}]}


def graph(monkeypatch, tmp_path, said):
    """The graph as data with the route command, each script command run giving back `said` of its words."""
    monkeypatch.setattr(rt, "GRAPH", {"entry": "batches.run", "nodes": [NODE], "route": ROUTE,
                                        "takes": [{"name": "batch", "kind": "batch"}]})
    monkeypatch.setitem(rt.FOLDER, "run", str(tmp_path))
    calls = []

    def run(command, words):
        calls.append((command, list(words)))
        return said(command, list(words))
    monkeypatch.setattr(rt, "run_script", run)
    return calls


def test_a_node_run_takes_its_next_request_and_is_routed_with_its_reply(monkeypatch, tmp_path):
    """graph-runner r18, r19: the request's things its arguments; the route given the run's batch, the node, its
    outcome, its reply's file and the request's task, never its file list."""
    replied = {"outcome": "refused", "errors": [{"reason": "open question", "names": ["question:which?"]}]}

    def said(command, words):
        if command == ROUTE["command"]:
            return rt.reply("returned", content={"requests": [], "ends": {"outcome": "done", "reason": None}})
        return rt.reply("refused", "open question", errors=replied["errors"], text=json.dumps(replied))
    calls = graph(monkeypatch, tmp_path, said)
    request = {"operation": NODE["operation"], "batch": "batch-1", "task": "t1", "file": ["a.py", "b.py"],
               "lines": ["batches#r293"]}
    out = rt.runner(NODE)({"inputs": {"batch": "batch-1"}, "request": request})
    assert calls[0][1] == ["batch-1", "--task", "t1", "--file", "a.py", "--file", "b.py"]
    run = out["last"]
    path = str(tmp_path / ("%s.json" % run["id"]))
    assert calls[1] == (ROUTE["command"], ["batch-1", "--from", NODE["operation"], "--outcome", "refused",
                                           "--reply", path, "--task", "t1"])
    assert json.loads((tmp_path / ("%s.json" % run["id"])).read_text()) == replied
    assert run["request"] == request and run["ends"] == {"outcome": "done", "reason": None}
    assert run["errors"] == replied["errors"] and out["runs"] == [run]


def test_a_request_s_thing_is_spelled_as_the_option_the_route_data_gives_its_name(monkeypatch):
    """i1390: a correction's `review finding` routed as `--finding`, the option the contract spells it with, never
    `--review finding`; a thing the route data names no option for spelled `--<name>`."""
    monkeypatch.setattr(rt, "GRAPH", {"route": {**ROUTE, "spells": {"review finding": "--finding"}}})
    request = {"operation": "implementers.correct", "batch": "batch-1", "review finding": "f1", "task": "t1"}
    words = rt.spelled("implementers.correct", {"outcome": "done"}, request, {"batch": "batch-1"}, None)
    assert words == ["batch-1", "--from", "implementers.correct", "--outcome", "done", "--finding", "f1",
                     "--task", "t1"]


def test_a_script_s_bad_usage_fails_the_run_as_broken_never_routed(monkeypatch, tmp_path):
    calls = graph(monkeypatch, tmp_path, lambda c, _w: rt.reply("refused", "bad usage",
                                                                 errors=[{"reason": "bad usage", "names": ["x"]}]))
    out = rt.runner(NODE)({"inputs": {"batch": "batch-1"}})
    assert len(calls) == 1 and out["last"]["refused"]["outcome"] == "broken"
    with pytest.raises(rt.Broken) as broken:
        rt.router(NODE["operation"])({"inputs": {"batch": "batch-1"}, **out})
    assert broken.value.names == [NODE["operation"], "x"]


def test_a_route_refusal_refuses_the_run_with_the_node_runs_before_it(monkeypatch, tmp_path):
    """graph-runner r8: the route's reasons and names, and every node run already run with its outcome and cost."""
    untaken = [{"reason": "graph node outcome no graph transition takes", "names": ["graph node:x"]}]
    graph(monkeypatch, tmp_path, lambda c, _w: rt.reply("refused", errors=untaken) if c == ROUTE["command"]
            else rt.reply("failed", cost=0.5, text="{}"))
    out = rt.runner(NODE)({"inputs": {"batch": "batch-1"}})
    earlier = {"node": "batches.resume", "outcome": "done", "cost": 0.25}
    state = {"inputs": {"batch": "batch-1"}, **out, "runs": [earlier] + out["runs"], "cost": 0.75}
    with pytest.raises(rt.Refusal) as refused:
        rt.router(NODE["operation"])(state)
    assert refused.value.reason == untaken[0]["reason"] and refused.value.names == ["graph node:x"]
    assert refused.value.spent["runs"][0] == earlier and refused.value.spent["runs"][1]["cost"] == 0.5


def test_the_edges_send_a_request_naming_a_thing_and_go_plainly_to_one_naming_only_the_run_s(monkeypatch):
    """graph-runner r18, r21: a Send with the request and the reply it follows; the node of a request of the run's
    things alone, once; a Send of the exit for the exit node; the end when the routing returns nothing."""
    from langgraph.types import Send
    task = {"operation": "batches.finish", "batch": "batch-1", "task": "t1"}
    own = {"operation": "batches.submit", "batch": "batch-1"}
    last = {"id": "r1", "outcome": "done", "reason": None, "errors": [], "content": {"report": "built"},
            "requests": [task, own, own], "ends": {"outcome": "done", "reason": None}}
    out = rt.router("implementers.build")({"inputs": {"batch": "batch-1"}, "last": last})
    because = {"run": "r1", "node": "implementers.build", "outcome": "done", "reason": None, "errors": [],
               "content": {"report": "built"}}
    assert out == [Send(rt.EXIT, {"ends": last["ends"], "follows": "r1"}),
                   Send("batches.finish", {"inputs": {"batch": "batch-1"}, "request": task, "because": because}),
                   "batches.submit"]
    assert rt.router("x")({"inputs": {}, "last": {**last, "requests": [], "ends": None}}) == [rt.END]
    assert rt.exited({"ends": {"outcome": "refused", "reason": "r"}, "follows": "r1"}) == {
        "outcome": "refused", "reason": "r", "exits": ["r1"]}


def test_a_run_lacking_a_thing_of_its_entry_operation_is_refused_and_one_with_no_exit_names_its_last_runs(
        monkeypatch):
    """graph-runner r20, r22."""
    monkeypatch.setattr(rt, "GRAPH", {"entry": "batches.run", "takes": [{"name": "batch", "kind": "batch"}]})
    rt.requested({"batch": "batch-1"})
    with pytest.raises(rt.Refusal) as refused:
        rt.requested({})
    assert refused.value.reason == rt.UNNAMED and refused.value.names == ["batches.run", "batch"]
    runs = [{"node": "batches.run", "requests": [{}], "ends": None}, {"node": "a", "requests": [], "ends": None}]
    with pytest.raises(rt.Refusal) as ended:
        rt.ended({"runs": runs})
    assert ended.value.reason == rt.NO_EXIT and ended.value.names == ["a"] and ended.value.spent["runs"] == runs
    assert rt.ended({"runs": runs, "outcome": "done"})["outcome"] == "done"


class Graph:
    def __init__(self, state):
        self.nodes, self.edges = [], []

    def add_node(self, name, fn):
        self.nodes.append((name, fn))

    def add_edge(self, a, b):
        self.edges.append((a, b))

    def add_conditional_edges(self, a, route):
        self.edges.append((a, route))

    def compile(self):
        return self


def test_the_source_runs_alone_and_builds_its_graph(monkeypatch, tmp_path):
    import langgraph_source
    graph = {"entry": "a", "nodes": [{"operation": "a", "invokes": None},
                                       {"operation": "b", "invokes": {"script command": "notes file"}}],
               "route": ROUTE, "takes": []}
    langgraph = types.ModuleType("langgraph")
    langgraph.graph = types.ModuleType("langgraph.graph")
    langgraph.graph.StateGraph = Graph
    monkeypatch.setitem(sys.modules, "langgraph", langgraph)
    monkeypatch.setitem(sys.modules, "langgraph.graph", langgraph.graph)
    written = tmp_path / "graph.py"
    written.write_text(langgraph_source.source(tmp_path, graph))
    found = importlib.util.spec_from_file_location("graph", written)
    space = importlib.util.module_from_spec(found)
    found.loader.exec_module(space)
    built = space.build()
    assert [n for n, _ in built.nodes] == ["a", "b", "exit"] and all(callable(f) for _, f in built.nodes)
    assert built.edges[0] == ("__start__", "a") and ("exit", "__end__") in built.edges
    assert space.GRAPH == graph and space.CONTEXT == str(tmp_path.resolve())
    assert not hasattr(space, "holds")      # no condition evaluator: the route decides


def test_a_plugin_agent_runs_with_the_permissions_its_node_grants(monkeypatch):
    """r48, r49 (i1283): `--permission-mode` and `--allowedTools` given to its claude -p, none where it grants none."""
    seen = []

    class Process:
        def __init__(self, args, **_):
            seen.append(args)

        def communicate(self, **_):
            return '{"type": "result", "structured_output": {"outcome": "done"}}', ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    grants = {"permission mode": "dontAsk", "allowed tools": ["Bash(python3:*)", "Read"]}
    assert rt.run_agent("a", "go", grants=grants)["outcome"] == "done"
    assert seen[0][-5:] == ["--permission-mode", "dontAsk", "--allowedTools", "Bash(python3:*)", "Read"]
    rt.run_agent("a", "go")
    assert "--permission-mode" not in seen[1] and "--allowedTools" not in seen[1]


def test_a_final_result_that_is_an_error_is_the_node_run_broken_naming_its_result(monkeypatch):
    """i1319: claude exits 0 with is_error true; the node run is broken with the final result's result, its cost kept,
    though the result ends with a JSON outcome."""
    class Process:
        def __init__(self, args, **_):
            pass

        def communicate(self, **_):
            return ('{"type": "result", "is_error": true,"subtype": "error_max_turns", "total_cost_usd": 0.5, '
                    '"result": "stopped {\\"outcome\\": \\"done\\"}"}'), ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    assert rt.run_agent("a", "go") == rt.reply("broken", 'stopped {"outcome": "done"}', cost=0.5)
    assert rt.run_agent("a", "go", keep="f.md")["outcome"] == "broken"


def test_a_next_node_run_starts_while_another_runs(monkeypatch, tmp_path):
    """r23 (i1416): t1's finish starts as soon as t1's build returns, while t2's build still runs, never at the end of
    LangGraph's superstep; the run on LangGraph itself, t2's chain ending at the exit."""
    import threading
    started = threading.Event()
    seen = {}
    finish = {**NODE, "operation": "batches.finish", "invokes": {"script command": "work finish"}}

    def said(command, words):
        task = words[words.index("--task") + 1] if "--task" in words else None
        if command == ROUTE["command"]:
            done = words[words.index("--from") + 1]
            if done == "batches.run":
                return rt.reply("returned", content={"requests": [
                    {"operation": NODE["operation"], "batch": "batch-1", "task": t} for t in ("t1", "t2")]})
            if done == NODE["operation"]:
                return rt.reply("returned", content={"requests": [
                    {"operation": "batches.finish", "batch": "batch-1", "task": task}]})
            ends = {"outcome": "done", "reason": None} if task == "t2" else None
            return rt.reply("returned", content={"requests": [], "ends": ends})
        if command == "work finish" and task == "t1":
            started.set()
        if command == "work build" and task == "t2":
            seen["t2"] = started.wait(3)
        return rt.reply("done")
    graph(monkeypatch, tmp_path, said)
    monkeypatch.setitem(rt.GRAPH, "nodes", [{"operation": "batches.run", "invokes": None}, NODE, finish])
    final = rt.build().invoke({"inputs": {"batch": "batch-1"}, "cost": 0.0, "trace": [], "runs": []})
    assert seen == {"t2": True}
    assert final["outcome"] == "done" and len(final["runs"]) == 5


def test_a_plugin_agent_runs_with_the_context_s_virtual_environment_first_on_path(monkeypatch, tmp_path):
    """i1419: `.venv/bin`, else `venv/bin`, of the context folder first on its PATH, so `python3` is the venv's; the
    PATH as it is where the context holds none."""
    seen = []

    class Process:
        def __init__(self, args, env=None, **_):
            seen.append(env)

        def communicate(self, **_):
            return '{"type": "result", "structured_output": {"outcome": "done"}}', ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    monkeypatch.setattr(langgraph_nodes, "CONTEXT", str(tmp_path))
    monkeypatch.setenv("PATH", "/usr/bin")
    rt.run_agent("a", "go")
    assert seen[-1]["PATH"] == "/usr/bin"
    (tmp_path / "venv" / "bin").mkdir(parents=True)
    rt.run_agent("a", "go")
    assert seen[-1]["PATH"] == "%s:/usr/bin" % (tmp_path / "venv" / "bin")
    (tmp_path / ".venv" / "bin").mkdir(parents=True)
    rt.run_agent("a", "go")
    assert seen[-1]["PATH"] == "%s:/usr/bin" % (tmp_path / ".venv" / "bin")

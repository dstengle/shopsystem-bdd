"""The runtime of a program `spec compile --target langgraph` writes (graphs r29, r30, r34, i1244): a condition is
evaluated from its logical form over the objects the read bindings return (attribute values, relations, `every`,
`not`), a referent the trigger names too bound to the object the run's request names, a run whose request names none of them refused (r44, i1277), an edge is
taken on its outcome and reason only, and the program's source runs alone, its graph built on a stand-in of LangGraph's StateGraph that records its nodes and edges."""
import importlib.util
import sys
import types

import pytest
import spec_program_runtime as rt


def ref(name, kind):
    return {"ref": name, "kind": kind, "value": None}


def box(op, refs, body, scope=None):
    return {"op": op, "refs": refs, "body": body, "scope": scope, "count": None}


def attr(name, attribute, value):
    return {"pred": "attr", "args": [ref(name, "note"), attribute, value]}


NOTES = {"note": [{"id": "n1", "status": "draft", "carries": ["t1"]}, {"id": "n2", "status": "active"}],
         "tag": [{"id": "t1"}]}


def test_an_attribute_s_value_holds_of_some_object():
    assert rt.holds(box("while", [ref("x1", "note")], [attr("x1", "status", "`draft`")]), NOTES)
    assert not rt.holds(box("while", [ref("x1", "note")], [attr("x1", "status", "`retired`")]), NOTES)


def test_every_and_not_read_every_object():
    every = box("every", [ref("x1", "note")], [], box("scope", [], [attr("x1", "status", "`draft`")]))
    assert not rt.holds(every, NOTES)
    assert rt.holds(box("not", [ref("x1", "note")], [attr("x1", "status", "`retired`")]), NOTES)


def test_a_relation_holds_through_its_phrase(monkeypatch):
    monkeypatch.setattr(rt, "PROGRAM", {"relations": {"carry": "carries"}})
    roles = [["subject", ref("x1", "note")], ["object", ref("x2", "tag")]]
    said = {"pred": "state", "args": ["carry", 1, roles]}
    assert rt.holds(box("while", [ref("x1", "note"), ref("x2", "tag")], [said]), NOTES)


def test_an_edge_is_taken_on_its_outcome_and_reason():
    refused = {"outcome": "refused", "reason": "no text"}
    assert rt.taken({"outcome": "refused: no text", "reason": "no text"}, refused)
    assert not rt.taken({"outcome": "refused: other", "reason": "other"}, refused)
    assert not rt.taken({"outcome": "done", "reason": None}, refused)
    assert rt.taken({"outcome": None, "reason": None}, refused)


def test_a_router_goes_to_the_end_when_no_condition_holds(monkeypatch):
    program = {"entry": "a", "relations": {}, "reads": {}, "transitions": [     # taken on any outcome (r4)
        {"leaves": "a", "reaches": "b", "outcome": None, "reason": None,
         "condition": {"logic": box("while", [ref("x1", "note")], [attr("x1", "status", "`draft`")])}}]}
    monkeypatch.setattr(rt, "PROGRAM", program)
    monkeypatch.setattr(rt, "objects", lambda *_: NOTES)
    assert rt.router("a")({"last": {"outcome": "done"}}) == ["b"]
    monkeypatch.setattr(rt, "objects", lambda *_: {"note": []})
    assert rt.router("a")({"last": {"outcome": "done"}}) == [rt.END]


def test_a_router_refuses_an_outcome_whose_transition_condition_does_not_hold(monkeypatch):
    """graph-runner r13 (i1338): an outcome a transition takes, its condition unheld, refuses naming node and outcome."""
    program = {"entry": "a", "relations": {}, "reads": {}, "transitions": [
        {"leaves": "a", "reaches": "b", "outcome": "done", "reason": None,
         "condition": {"logic": box("while", [ref("x1", "note")], [attr("x1", "status", "`draft`")])}}]}
    monkeypatch.setattr(rt, "PROGRAM", program)
    monkeypatch.setattr(rt, "objects", lambda *_: {"note": []})
    runs = [{"node": "a", "outcome": "done", "cost": 0.5}]
    with pytest.raises(rt.Refusal) as refused:
        rt.router("a")({"last": {"outcome": "done"}, "runs": runs})
    assert refused.value.reason == rt.UNHELD and refused.value.names == ["a", "done"]
    assert refused.value.spent["runs"] == runs


def test_a_router_refuses_an_outcome_no_transition_leaving_the_node_takes(monkeypatch):
    program = {"entry": "a", "relations": {}, "reads": {}, "transitions": [
        {"leaves": "a", "reaches": "b", "outcome": "done", "reason": None},
        {"leaves": "b", "reaches": "c", "outcome": "failed", "reason": None}]}
    monkeypatch.setattr(rt, "PROGRAM", program)
    assert rt.router("a")({"last": {"outcome": "done"}}) == ["b"]
    with pytest.raises(rt.Refusal) as refused:      # r50: never a silent end
        rt.router("a")({"last": {"outcome": "refused", "reason": "no text"}})
    assert refused.value.reason == rt.UNTAKEN and refused.value.names == ["a", "refused: no text"]
    with pytest.raises(rt.Refusal) as refused:
        rt.router("c")({"last": {"outcome": "done"}})
    assert refused.value.names == ["c", "done"]


def test_a_refusal_at_a_node_keeps_the_node_runs_that_already_ran_with_their_outcome_and_cost(monkeypatch):
    """r57 (i1290): the refusal holds the runs, trace and cost the state holds; one of a request holds none."""
    monkeypatch.setattr(rt, "PROGRAM", {"entry": "a", "relations": {}, "reads": {}, "transitions": []})
    runs = [{"node": "a", "outcome": "failed", "cost": 0.25}]
    with pytest.raises(rt.Refusal) as refused:
        rt.router("a")({"last": {"outcome": "failed"}, "runs": runs, "trace": [["a", "failed", None]], "cost": 0.25})
    assert refused.value.spent == {"runs": runs, "trace": [["a", "failed", None]], "cost": 0.25}
    assert rt.Refusal(rt.UNNAMED, ["note"]).spent == {}


def test_a_shared_referent_is_the_object_the_run_s_request_names(monkeypatch):
    program = {"entry": "a", "relations": {}, "reads": {}, "transitions": [
        {"leaves": "a", "reaches": "b", "outcome": None, "reason": None, "binds": [{"ref": "x1", "kind": "note"}],
         "condition": {"logic": box("while", [ref("x1", "note")], [attr("x1", "status", "`draft`")])}}]}
    monkeypatch.setattr(rt, "PROGRAM", program)
    monkeypatch.setattr(rt, "objects", lambda *_: NOTES)
    assert rt.router("a")({"last": {"outcome": "done"}, "inputs": {"note": "n1"}}) == ["b"]
    assert rt.router("a")({"last": {"outcome": "done"}, "inputs": {"note": "n2"}}) == [rt.END]
    with pytest.raises(rt.Refusal) as refused:      # r44: never bound to nothing, so `not` holds vacuously
        rt.router("a")({"last": {"outcome": "done"}, "inputs": {}})
    assert refused.value.reason == rt.UNNAMED and refused.value.names == ["note"]


def test_a_run_whose_request_names_no_shared_referent_is_refused_naming_the_requirement(monkeypatch):
    program = {"transitions": [{"requirement": "notebook#r1", "binds": [{"ref": "x1", "kind": "note"}]},
                               {"requirement": "notebook#r2", "binds": []}]}
    monkeypatch.setattr(rt, "PROGRAM", program)
    rt.requested({"note": "n1"})
    with pytest.raises(rt.Refusal) as refused:
        rt.requested({"tag": "t1"})
    assert refused.value.names == ["notebook#r1", "note"]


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
    import spec_program_source
    program = {"entry": "a", "nodes": [{"operation": "a", "invokes": None},
                                       {"operation": "b", "invokes": {"script command": "notes file"}}],
               "transitions": [], "reads": {}, "relations": {}}
    langgraph = types.ModuleType("langgraph")
    langgraph.graph = types.ModuleType("langgraph.graph")
    langgraph.graph.StateGraph = Graph
    monkeypatch.setitem(sys.modules, "langgraph", langgraph)
    monkeypatch.setitem(sys.modules, "langgraph.graph", langgraph.graph)
    written = tmp_path / "program.py"
    written.write_text(spec_program_source.source(tmp_path, program))
    found = importlib.util.spec_from_file_location("program", written)
    space = importlib.util.module_from_spec(found)
    found.loader.exec_module(space)
    built = space.build()
    assert [n for n, _ in built.nodes] == ["a", "b"] and all(callable(f) for _, f in built.nodes) and built.edges[0] == ("__start__", "a")
    assert space.PROGRAM == program and space.CONTEXT == str(tmp_path.resolve())


def test_a_compared_attribute_holds_in_its_order(monkeypatch):
    orders = {"note.priority": {"order": "as listed", "values": ["low", "medium", "high"]},
              "note.release": {"order": "by number", "values": []}}
    monkeypatch.setattr(rt, "PROGRAM", {"relations": {}, "orders": orders})
    found = {"note": [{"id": "n1", "priority": "medium", "release": "1.10.0"}]}

    def cmp(attribute, op, value):
        said = {"pred": "cmp", "args": [ref("x1", "note"), attribute, op, value]}
        return rt.holds(box("while", [ref("x1", "note")], [said]), found)
    assert cmp("priority", "after", "`low`") and not cmp("priority", "after", "`high`")
    assert cmp("priority", "before", "`high`") and not cmp("priority", "before", "`medium`")
    assert cmp("release", "after", "`1.9.0`") and not cmp("release", "before", "`1.9.0`")
    orders["note.release"] = {"order": "time", "values": []}
    found["note"][0]["release"] = "2026-12-08T10:00Z"
    assert cmp("release", "after", "`2026-12-08`") and cmp("release", "before", "`2026-12-09`")


def test_a_plugin_agent_runs_with_the_permissions_its_node_grants(monkeypatch):
    """r48, r49 (i1283): `--permission-mode` and `--allowedTools` given to its claude -p, none where it grants none."""
    seen = []

    class Process:
        def __init__(self, args, **_):
            seen.append(args)

        def communicate(self, **_):
            return '{"result": "{\\"outcome\\": \\"done\\"}"}', ""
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
            return ('{"is_error": true, "subtype": "error_max_turns", "total_cost_usd": 0.5, '
                    '"result": "stopped {\\"outcome\\": \\"done\\"}"}'), ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    assert rt.run_agent("a", "go") == rt.reply("broken", 'stopped {"outcome": "done"}', cost=0.5)
    assert rt.run_agent("a", "go", keep="f.md")["outcome"] == "broken"


def test_a_fan_out_runs_its_node_once_for_each_read_object_its_box_holds_of(monkeypatch):
    """r54 (i1286): one Send of the node reached for each object of the fan-out's kind its `every` body holds of."""
    fan = {"ref": "x1", "kind": "note", "logic": box("every", [ref("x1", "note")], [attr("x1", "status", "`draft`")])}
    program = {"entry": "a", "relations": {}, "reads": {}, "transitions": [
        {"leaves": "a", "reaches": "b", "outcome": None, "reason": None, "fan-outs": [fan]}]}
    monkeypatch.setattr(rt, "PROGRAM", program)
    monkeypatch.setattr(rt, "objects", lambda *_: NOTES)
    sent = rt.router("a")({"last": {"outcome": None}, "inputs": {}})
    assert [(s.node, s.arg["takes"]) for s in sent] == [("b", {"kind": "note", "object": NOTES["note"][0]})]


def test_a_forwarding_transition_runs_its_node_with_the_read_object_the_run_it_leaves_took(monkeypatch):
    """r51 (i1286): the node reached takes the object the last node run took; an exit is still the end."""
    takes = {"kind": "note", "object": {"id": "n2"}}
    program = {"entry": "a", "relations": {}, "reads": {}, "transitions": [
        {"leaves": "b", "reaches": "c", "outcome": "done", "reason": None, "forwards": [{"ref": "x1", "kind": "note"}]}]}
    monkeypatch.setattr(rt, "PROGRAM", program)
    sent = rt.router("b")({"last": {"outcome": "done", "takes": takes}})
    assert [(s.node, s.arg["takes"]) for s in sent] == [("c", takes)]


def test_a_node_run_s_arguments_are_its_read_object_s():
    """A parameter naming a thing of the object's kind is its id, one named after an attribute that attribute's value."""
    node = {"parameters": [{"name": "note", "positional": 1, "option": None, "flag": False, "kind": "note"},
                           {"name": "priority", "positional": None, "option": "--priority", "flag": False,
                            "kind": None},
                           {"name": "tag", "positional": None, "option": "--tag", "flag": False, "kind": "tag"}]}
    assert rt.arguments(node, "note", {"id": "n1", "priority": "high"}) == ["n1", "--priority", "high"]


def test_a_fan_out_s_body_relates_its_object_to_the_thing_the_run_s_request_names(monkeypatch):
    """f1 (r54): a referent only the trigger names is the object of its kind the run's request names, so `every note
    of the notebook` holds the notes of the notebook `--inputs` names, one node run each."""
    of = {"pred": "rel", "args": ["of", ref("x1", "note"), ref("x2", "notebook")]}
    fan = {"ref": "x1", "kind": "note", "logic": box("every", [ref("x1", "note")], [of])}
    program = {"entry": "a", "relations": {}, "reads": {}, "transitions": [
        {"leaves": "a", "reaches": "b", "outcome": None, "reason": None, "fan-outs": [fan],
         "names": [{"ref": "x2", "kind": "notebook"}]}]}
    found = {"note": [{"id": "n1", "of": ["k1"]}, {"id": "n2", "of": ["k2"]}, {"id": "n3", "of": ["k1"]}],
             "notebook": [{"id": "k1"}, {"id": "k2"}]}
    monkeypatch.setattr(rt, "PROGRAM", program)
    monkeypatch.setattr(rt, "objects", lambda *_: found)
    sent = rt.router("a")({"last": {"outcome": None}, "inputs": {"notebook": "k1"}})
    assert [s.arg["takes"]["object"]["id"] for s in sent] == ["n1", "n3"]


def test_a_transition_holds_the_referents_its_line_s_trigger_names():
    """f1: compile carries each referent the trigger names onto the transition, so the fan-out's body can name it."""
    import types as t

    import spec_program_flow as flow
    from spec_lf_core import Atom, Box, Ref
    batch, actor = Ref("x1", "batch", "np"), Ref("x2", "actor", "constant", "the driver")
    when = Box("when", (batch,), (Atom("rel", ("of", actor, batch)),))
    assert flow.named(t.SimpleNamespace(when=when)) == [{"ref": "x1", "kind": "batch"}]
    assert flow.named(t.SimpleNamespace(when=None)) == []

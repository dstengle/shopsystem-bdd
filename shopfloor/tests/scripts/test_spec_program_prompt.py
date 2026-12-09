"""An agent node's prompt (graphs r55, r56, i1287): the program gives each node that invokes a plugin agent an agent
prompt of its own operation, with the referents it takes and the node reply of each transition reaching it; the
runtime writes its words from the objects those referents are bound to and what those nodes gave back, never one
prompt over the run's inputs, and keeps each node's reply."""
from types import SimpleNamespace

import spec_program_prompt as pp
import spec_program_runtime as rt


def model():
    note = SimpleNamespace(name="note", type="object", targets=("note",))
    tag = SimpleNamespace(name="tag", type="text", targets=())
    op = SimpleNamespace(parameters=(note, tag))
    return SimpleNamespace(services={"notes": SimpleNamespace(operation=lambda name: op if name == "label" else None)})


def test_a_transition_carries_the_reply_of_the_node_it_leaves_the_entry_s_when_it_leaves_none():
    assert pp.reply({"leaves": "notes.file", "outcome": "done"}, "notes.add") == {"node": "notes.file",
                                                                                 "outcome": "done"}
    assert pp.reply({"leaves": None, "outcome": None}, "notes.add") == {"node": "notes.add", "outcome": None}


def test_an_agent_node_s_prompt_holds_its_referents_and_the_replies_reaching_it():
    transitions = [{"leaves": None, "reaches": "notes.label", "outcome": None},
                   {"leaves": "notes.file", "reaches": "notes.label", "outcome": "done"},
                   {"leaves": "notes.label", "reaches": None, "outcome": "done", "exit": "done"}]
    node = {"operation": "notes.label", "invokes": {"plugin agent": "a"}}
    held = pp.prompt(model(), node, transitions, "notes.add")
    assert held == {"operation": "notes.label", "referents": [{"name": "note", "kind": "note"}],
                    "replies": [{"node": "notes.add", "outcome": None}, {"node": "notes.file", "outcome": "done"}]}
    assert pp.prompt(model(), {**node, "invokes": {"script command": "notes label"}}, transitions, "notes.add") is None


def test_the_runtime_s_prompt_names_the_bound_referent_and_the_earlier_node_s_reply_not_the_inputs():
    node = {"operation": "notes.label", "prompt": {"operation": "notes.label",
                                                   "referents": [{"name": "note", "kind": "note"}],
                                                   "replies": [{"node": "notes.file", "outcome": "done"}]}}
    state = {"inputs": {"other": "unrelated"}, "takes": {"kind": "note", "object": {"id": "n1"}},
             "replies": {"notes.file": {"outcome": "done", "reason": None, "content": {"brief": "b.md"}}}}
    said = rt.prompt(node, state)
    assert "notes.label on the note {\"id\": \"n1\"}" in said and "b.md" in said and "unrelated" not in said


def test_a_node_run_keeps_its_reply_for_the_nodes_after_it(monkeypatch):
    monkeypatch.setattr(rt, "run_script", lambda command, words: rt.reply("done", None, {"task": "t1"}))
    out = rt.runner({"operation": "notes.file", "invokes": {"script command": "notes file"}})({})
    assert out["replies"] == {"notes.file": {"outcome": "done", "reason": None, "content": {"task": "t1"}}}

"""What an agent node run of a graph runs with (i1459, i1724): each of its plugin agent, agent model and agent effort
its node setting's, else its agent role's, else the default, with no effort where neither gives one; a value out of
form as one not given; settled on each agent node as its graph is written, and a node run runs with what its node
holds."""
import json

import agent_models
import langgraph_choices as choices
import langgraph_nodes
import langgraph_runtime as rt
import langgraph_source
import langgraph_target
import pytest
from plumbing import plugin_home

NODE = {"operation": "notes.add", "invokes": {"plugin agent": "bound"}, "role": "fixer"}
DEFAULT = {"agent": "bound", "model": "opus", "effort": None}


def chosen(data, node=NODE):
    return choices.chosen_of(node, data, plugin_home.HOME)


@pytest.mark.parametrize("data", [{}, {"agents": {"judge": {"effort": "max"}}}, {"agents": {"fixer": {}}},
                                  {"nodes": {"notes.file": {"effort": "max"}}}, {"agents": 1, "nodes": "x"}])
def test_a_node_the_settings_say_nothing_of_runs_its_binding_s_agent_on_opus_with_no_effort(data):
    assert chosen(data) == DEFAULT


def test_each_of_the_three_is_the_node_setting_s_else_the_agent_role_s():
    role = {"model": "sonnet", "effort": "low", "agent": "pr-reviewer"}
    assert chosen({"agents": {"fixer": role}}) == role
    assert chosen({"agents": {"fixer": "haiku"}}) == {**DEFAULT, "model": "haiku"}
    for name, value in (("model", "haiku"), ("effort", "max"), ("agent", "trial-runner")):
        assert chosen({"agents": {"fixer": role}, "nodes": {"notes.add": {name: value}}}) == {**role, name: value}


def test_a_node_with_no_agent_role_runs_on_its_agent_s_own_model_but_for_its_node_setting():
    node = {k: v for k, v in NODE.items() if k != "role"}
    assert chosen({"agents": {"fixer": "haiku"}}, node) == {**DEFAULT, "model": None}
    assert chosen({"nodes": {"notes.add": {"model": "haiku"}}}, node)["model"] == "haiku"


@pytest.mark.parametrize("wrong", [{"model": "gpt"}, {"effort": "extreme"}, {"effort": ["low"]}, {"agent": "nobody"},
                                   {"agent": "../agents/pr-reviewer"}, {"agent": 1}, {"turns": 3}, {}, "haiku", 1])
def test_a_node_setting_out_of_its_form_is_named_and_passed_over(wrong):
    assert choices.misfits(wrong, plugin_home.HOME)
    assert chosen({"nodes": {"notes.add": wrong}}) == DEFAULT


def test_a_role_s_table_gives_the_batch_workflow_its_model_and_without_one_the_role_s_default():
    models = agent_models.models({"agents": {"fixer": {"model": "haiku", "effort": "low"}, "judge": {"effort": "max"},
                                             "reviewer": "sonnet", "implementer": "gpt"}})
    assert models == {**agent_models.DEFAULTS, "fixer": "haiku", "reviewer": "sonnet"}


def test_a_node_run_runs_with_what_its_graph_node_holds(monkeypatch):
    """graph-runner r44-r46 (i1724): the plugin agent, agent model and agent effort its graph node holds, which its
    node run keeps; its binding's plugin agent and neither of the others where the node holds none."""
    seen = []

    class Process:
        def __init__(self, args, **_):
            seen.append({o: args[args.index(o) + 1] for o in ("--agent", "--model", "--effort") if o in args})

        def communicate(self, **_):
            return json.dumps({"result": '{"outcome": "done"}'}), ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    monkeypatch.setattr(langgraph_nodes, "PLUGIN", str(plugin_home.HOME))
    kept = []
    for node in ({**NODE, "agent": "pr-reviewer", "model": "haiku", "effort": "low"}, NODE):
        monkeypatch.setattr(rt, "GRAPH", {"nodes": [node]})
        kept.append(rt.once(node, None, None, {}))
    assert seen == [{"--agent": "pr-reviewer", "--model": "haiku", "--effort": "low"}, {"--agent": "bound"}]
    assert [(r["agent"], r["model"], r["effort"]) for r in kept] == [("pr-reviewer", "haiku", "low"),
                                                                       ("bound", None, None)]


def test_a_script_command_s_node_run_keeps_none_of_the_three(monkeypatch):
    monkeypatch.setattr(rt, "GRAPH", {"nodes": []})
    monkeypatch.setattr(rt, "run_script", lambda _c, _w: rt.reply("done"))
    run = rt.once({"operation": "notes.add", "invokes": {"script command": "notes add"}}, None, None, {})
    assert [run[k] for k in ("agent", "model", "effort")] == [None] * 3


def test_a_graph_settled_holds_on_each_agent_node_what_the_settings_give_it(tmp_path):
    """graphs r87-r94 (i1724): each agent node holds its plugin agent, agent model and agent effort, the entry and a
    script command's node none; the graph's source holds them and names no settings file."""
    script = {"operation": "notes.file", "invokes": {"script command": "notes file"}}
    graph = {"entry": "notes.run", "nodes": [{"operation": "notes.run", "invokes": None}, NODE, script],
             "route": None, "takes": []}
    found = langgraph_target.settled(graph, {"agents": {"fixer": {"model": "haiku", "effort": "max"}}})
    assert found["nodes"] == [graph["nodes"][0], {**NODE, "agent": "bound", "model": "haiku", "effort": "max"}, script]
    source = langgraph_source.source(tmp_path, found)
    assert json.dumps(found) in source and "\nSETTINGS = " not in source

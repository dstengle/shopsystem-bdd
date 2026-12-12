"""What an agent node run of a graph runs with (decision 0200, i1459): each of its plugin agent, agent model and agent
effort its node setting's, else its agent role's, else the default, with no effort where neither gives one; a value out
of form as one not given; the settings file read at each node run of a run, so a change between two is the later one's;
and a program compiled whatever the settings say the same."""
import json

import agent_models
import langgraph_choices as choices
import langgraph_nodes
import langgraph_runtime as rt
import langgraph_source
import pytest
from plumbing import layout, plugin_home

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


def test_the_settings_file_is_read_at_each_node_run(monkeypatch, tmp_path):
    """Changed between two node runs of one run, the later one runs with the new values and keeps them; a settings file
    that is no TOML gives nothing."""
    settings, seen = tmp_path / "delivery.toml", []

    class Process:
        def __init__(self, args, **_):
            seen.append({o: args[args.index(o) + 1] for o in ("--agent", "--model", "--effort") if o in args})

        def communicate(self, **_):
            return json.dumps({"result": '{"outcome": "done"}'}), ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    monkeypatch.setattr(langgraph_nodes, "SETTINGS", str(settings))
    monkeypatch.setattr(langgraph_nodes, "PLUGIN", str(plugin_home.HOME))
    monkeypatch.setattr(rt, "PROGRAM", {"nodes": [NODE]})
    kept = []
    for text in (None, '[agents]\nfixer = "haiku"\n',
                 '[nodes."notes.add"]\neffort = "low"\nagent = "pr-reviewer"\n', "[agents"):
        if text is not None:
            settings.write_text(text)
        kept.append(rt.once(NODE, None, None, {}))
    assert seen == [{"--agent": "bound", "--model": "opus"}, {"--agent": "bound", "--model": "haiku"},
                    {"--agent": "pr-reviewer", "--model": "opus", "--effort": "low"},
                    {"--agent": "bound", "--model": "opus"}]
    assert [(r["agent"], r["model"], r["effort"]) for r in kept] == [
        ("bound", "opus", None), ("bound", "haiku", None), ("pr-reviewer", "opus", "low"), ("bound", "opus", None)]


def test_a_script_command_s_node_run_keeps_none_of_the_three(monkeypatch):
    monkeypatch.setattr(rt, "PROGRAM", {"nodes": []})
    monkeypatch.setattr(rt, "run_script", lambda _c, _w: rt.reply("done"))
    run = rt.once({"operation": "notes.add", "invokes": {"script command": "notes add"}}, None, None, {})
    assert [run[k] for k in ("agent", "model", "effort")] == [None] * 3


def test_a_program_s_source_names_the_settings_file_and_is_the_same_whatever_it_says(tmp_path):
    program = {"entry": "notes.run", "nodes": [{"operation": "notes.run", "invokes": None}, NODE], "route": None,
               "takes": []}
    delivery = layout.located(tmp_path).delivery
    before = langgraph_source.source(tmp_path, program)
    delivery.parent.mkdir(parents=True, exist_ok=True)
    delivery.write_text('[agents]\nfixer = { model = "haiku", effort = "max" }\n')
    assert langgraph_source.source(tmp_path, program) == before
    assert "\nSETTINGS = %r\n" % str(delivery.resolve()) in before

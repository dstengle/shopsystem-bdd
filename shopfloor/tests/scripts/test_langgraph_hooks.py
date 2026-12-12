"""A graph's agent node run with no session-start text (the adapter's r25, i1457, adapter decision 0013): `run_agent`
passes `--settings` with `disableAllHooks` true, so no hook of the plugin adds its text to the agent's first prompt,
keeping `--setting-sources ''`, `--plugin-dir` and only the grants its node gives; the live directives stay given once
in the node's prompt as its template's rules give them."""
import json

import langgraph_nodes
import langgraph_runtime as rt

GRANTS = {"permission mode": "dontAsk", "allowed tools": ["Bash(python3:*)", "Read"]}
SETTINGS = "--settings="


def ran(monkeypatch, context, grants=None):
    """The arguments `run_agent` starts claude with, run in the context folder `context`."""
    seen = []

    class Process:
        def __init__(self, args, **_):
            seen.append(args)

        def communicate(self, **_):
            return '{"type": "result", "structured_output": {"outcome": "done"}}', ""
    monkeypatch.setattr(rt.subprocess, "Popen", Process)
    monkeypatch.setattr(langgraph_nodes, "CONTEXT", str(context))
    assert rt.run_agent("a", "go", grants=grants)["outcome"] == "done"
    return seen[-1]


def settings(args):
    """The settings a claude run is given, as JSON: every `--settings=<json>` word and `--settings <json>` pair."""
    given = [w[len(SETTINGS):] for w in args if w.startswith(SETTINGS)]
    given += [args[i + 1] for i, w in enumerate(args) if w == "--settings"]
    return [json.loads(x) for x in given]


def test_an_agent_runs_with_every_hook_disabled(monkeypatch, tmp_path):
    assert settings(ran(monkeypatch, tmp_path, GRANTS)) == [{"disableAllHooks": True}]
    assert settings(ran(monkeypatch, tmp_path, None)) == [{"disableAllHooks": True}]


def test_its_setting_sources_stay_empty_and_its_plugin_loaded(monkeypatch, tmp_path):
    args = ran(monkeypatch, tmp_path, GRANTS)
    assert args[args.index("--setting-sources") + 1] == ""
    assert args[args.index("--plugin-dir") + 1] == langgraph_nodes.PLUGIN
    assert args[args.index("--agent") + 1] == "a"


def test_its_grants_are_still_only_its_node_s(monkeypatch, tmp_path):
    args = ran(monkeypatch, tmp_path, GRANTS)
    assert args[-5:] == ["--permission-mode", "dontAsk", "--allowedTools", "Bash(python3:*)", "Read"]
    bare = ran(monkeypatch, tmp_path, None)
    assert "--permission-mode" not in bare and "--allowedTools" not in bare
    assert not any(w in ("--add-dir", "--dangerously-skip-permissions") for w in args + bare)

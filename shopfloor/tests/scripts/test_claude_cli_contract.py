"""The Claude CLI's contract, as the LangGraph adapter prompts a plugin agent (i1319, decision 0187's third rule): the
hand-written scenarios kept beside its contract, the adapter spec's provider/<the Claude CLI's id>/<version>/
contract.feature (contract_registry_folder's `held`), run against the installed claude, each prompting a
plugin agent of a plugin made in the scenario's folder (one agent on the smallest model) as langgraph_nodes'
`run_agent` prompts one, every hook disabled where a scenario says so (print#r5, i1457), its final result's session, tokens and denied calls read as a run's
log keeps them (print#r6, i1471), its session the one it is given (print#r7, i1474). Marked provider, so the default run, which leaves that marker out, spends no model call; run
with `-m provider`. Skipped where no claude is on the PATH or `claude auth status` says it is not logged in."""
import json
import os
import pathlib
import shutil
import subprocess
import uuid

import contract_registry_folder
import pytest
from plumbing import layout, plugin_home
from pytest_bdd import given, parsers, scenarios, then, when

pytestmark = pytest.mark.provider

PROVIDER = "bounded-context/missingmass.io/shopsystem/claude-cli"
TIMEOUT = 300
HOOKS = '{"hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "touch %s"}]}]}}\n'
NO_HOOKS = '--settings={"disableAllHooks": true}'     # as langgraph_nodes' NO_HOOKS
AGENT = "---\nname: runner\ndescription: Runs what the prompt asks, briefly.\nmodel: haiku\n---\n\n" \
        "Do exactly what the prompt asks, with as few words as you can.\n"


def _feature():
    held = [s for s in layout.located(plugin_home.PLACE).adapter_specs() if s.folder.name == "langgraph"]
    return str(contract_registry_folder.held(held[0].folder, PROVIDER)[-1].with_suffix(".feature"))


scenarios(_feature())


@pytest.fixture(scope="session")
def claude():
    """The installed claude, skipped where there is none or it holds no credentials."""
    found = shutil.which("claude")
    if not found:
        pytest.skip("no claude on the PATH")
    status = subprocess.run([found, "auth", "status"], capture_output=True, text=True, timeout=60)
    try:
        logged = json.loads(status.stdout).get("loggedIn") is True
    except ValueError:
        logged = False
    if not logged:
        pytest.skip("claude holds no credentials")
    return found


@given("a plugin agent", target_fixture="plugin")
def plugin(tmp_path, claude):
    made = tmp_path / "plugin"
    (made / ".claude-plugin").mkdir(parents=True)
    (made / ".claude-plugin" / "plugin.json").write_text('{"name": "contract", "version": "0.0.1"}\n')
    (made / "agents").mkdir()
    (made / "agents" / "runner.md").write_text(AGENT)
    (tmp_path / "work").mkdir()
    return {"claude": claude, "folder": made, "agent": "contract:runner", "work": tmp_path / "work"}


@given(parsers.parse('a plugin agent whose plugin has a session-start hook that makes the file "{name}"'),
       target_fixture="plugin")
def hooked_plugin(tmp_path, claude, name):
    made = plugin(tmp_path, claude)
    (made["folder"] / "hooks").mkdir()
    (made["folder"] / "hooks" / "hooks.json").write_text(HOOKS % name)
    return made


def prompt(plugin, words, more=()):
    """claude -p as run_agent runs it: its standard output read as the final result, with its exit."""
    args = [plugin["claude"], "-p", words, "--output-format", "json", "--setting-sources", "",
            "--plugin-dir", str(plugin["folder"]), "--agent", plugin["agent"], *more]
    done = subprocess.run(args, capture_output=True, text=True, cwd=plugin["work"], timeout=TIMEOUT)
    return {"exit": done.returncode, "out": done.stdout, "err": done.stderr}


@when(parsers.re(r'the client prompts the plugin agent to "(?P<words>[^"]+)"'), target_fixture="run")
def prompts(plugin, words):
    return prompt(plugin, words)


@when(parsers.re(r'the client prompts the plugin agent to "(?P<words>[^"]+)" on the model "(?P<model>[^"]+)"'),
      target_fixture="run")
def prompts_on(plugin, words, model):
    return prompt(plugin, words, ["--model", model])


@when(parsers.re(r'the client prompts the plugin agent to "(?P<words>[^"]+)" with the permission mode "(?P<mode>[^"]+)" '
                 r'and the allowed tools "(?P<tools>[^"]+)"'), target_fixture="run")
def prompts_granted(plugin, words, mode, tools):
    return prompt(plugin, words, ["--permission-mode", mode, "--allowedTools", tools])


@when(parsers.re(r'the client prompts the plugin agent to "(?P<words>[^"]+)" with every hook disabled'),
      target_fixture="run")
def prompts_unhooked(plugin, words):
    """Prompted with every hook disabled, its events streamed so its session's start names the agents it loaded."""
    run = prompt(plugin, words, [NO_HOOKS, "--output-format", "stream-json", "--verbose"])
    events = [json.loads(x) for x in run["out"].splitlines() if x.strip().startswith("{")]
    ended = [e for e in events if e.get("type") == "result"]
    return {**run, "events": events, "out": json.dumps(ended[-1]) if ended else run["out"]}


@when(parsers.re(r'the client prompts the plugin agent to "(?P<words>[^"]+)" with a session id'), target_fixture="run")
def prompts_in_session(plugin, words):
    session = str(uuid.uuid4())
    return {**prompt(plugin, words, ["--session-id", session]), "session": session}


@pytest.fixture
def result(run):
    return json.loads(run["out"])


@then("the Claude CLI's session names the plugin agent among its agents")
def loaded(plugin, run):
    started = [e for e in run["events"] if e.get("type") == "system" and e.get("subtype") == "init"]
    assert started and plugin["agent"] in (started[0].get("agents") or []), started


@then("the Claude CLI prints one final result")
def one_result(run, result):
    assert isinstance(result, dict) and result.get("type") == "result", run


@then(parsers.parse("the final result's is_error is {value}"))
def is_error(result, value):
    assert result.get("is_error") is {"true": True, "false": False}[value], result


@then("the final result's result is the plugin agent's reply")
def replied(result):
    assert isinstance(result.get("result"), str) and "ok" in result["result"].lower(), result


@then("the final result's total_cost_usd is a number")
def costed(result):
    cost = result.get("total_cost_usd")
    assert isinstance(cost, (int, float)) and not isinstance(cost, bool) and cost >= 0, result


@then(parsers.parse("the Claude CLI exits {code:d}"))
def exits(run, code):
    assert run["exit"] == code, run


@then(parsers.parse('the file "{name}" is made'))
def made(plugin, name):
    assert (plugin["work"] / name).is_file()


@then(parsers.parse('the file "{name}" is not made'))
def not_made(plugin, name):
    assert not (plugin["work"] / name).exists()


@then(parsers.parse('the final result\'s permission_denials name the tool "{tool}"'))
def denied(result, tool):
    assert tool in [d.get("tool_name") for d in result.get("permission_denials") or []], result


@then("the final result's permission_denials are none")
def none_denied(result):
    assert not result.get("permission_denials"), result


@then("the final result's session_id is a text")
def sessioned(result):
    assert isinstance(result.get("session_id"), str) and result["session_id"], result


@then("the final result's session_id is the session id given")
def session_given(run, result):
    assert result.get("session_id") == run["session"], result


@then("the transcript of the session id given is kept")
def transcript_kept(run):
    home = pathlib.Path(os.environ.get("CLAUDE_CONFIG_DIR") or pathlib.Path.home() / ".claude")
    assert list((home / "projects").glob("*/%s.jsonl" % run["session"])), run


@then(parsers.parse('the final result\'s usage gives the number of its "{tokens}"'))
def used(result, tokens):
    count = (result.get("usage") or {}).get(tokens)
    assert isinstance(count, int) and not isinstance(count, bool) and count >= 0, result


@then(parsers.parse('the final result\'s permission_denials give the input of the tool "{tool}"'))
def denied_input(result, tool):
    inputs = [d.get("tool_input") for d in result.get("permission_denials") or [] if d.get("tool_name") == tool]
    assert inputs and all(isinstance(i, dict) and "touch made.txt" in i.get("command", "") for i in inputs), result

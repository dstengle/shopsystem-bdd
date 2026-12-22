"""The shop agent's adapter (scripts/shop_agent.py): the shop's conversation graph (`shop work converse`) runs in the
shop's repository, a fresh agent run each message, given the message and its handoff, and its conversation answer is
the answer; a failure names the command. `MESSAGING_AGENT` replaces the whole command line, given the brief on stdin."""
import shlex
import sys
from pathlib import Path

import pytest


@pytest.fixture
def port(request, monkeypatch):
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import shop_agent
    return shop_agent


def told(code):
    """A `MESSAGING_AGENT` that runs the Python `code`."""
    return {"MESSAGING_AGENT": shlex.join([sys.executable, "-c", code])}


def a_handoff(tmp_path):
    import conversation_store as store
    import handoff
    conversation, _ = store.start(tmp_path, "s")
    store.add(tmp_path, conversation, "person", "Plan the release")
    store.add(tmp_path, conversation, "agent", "Planned")
    store.add(tmp_path, conversation, "person", "Tag it")
    handoff.add_outcome(tmp_path, conversation, "The release is planned")
    return handoff.of(tmp_path, conversation)


def test_the_agent_program_runs_in_the_shop_s_repository_given_the_handoff_and_the_message_last(port, tmp_path):
    repository = tmp_path / "shop-repository"
    repository.mkdir()
    given = a_handoff(tmp_path)
    found = port.answer(repository, "Tag it", given,
                        environ=told("import os, sys; print(os.getcwd()); print(sys.stdin.read(), end='')"))
    where, read = found.text.split("\n", 1)
    assert Path(where).resolve() == repository.resolve()
    assert read.endswith("The message to answer:\nTag it")
    assert "Plan the release" in read and "The release is planned" in read
    assert found.run.parent == repository / port.FOLDER
    assert (port.message_of(found.run), port.answer_of(found.run)) == ("Tag it", found.text)
    assert port.handoff_of(found.run)["outcomes"] == ["The release is planned"]


def test_each_message_gets_an_agent_run_of_its_own(port, tmp_path):
    first = port.answer(tmp_path, "one", None, environ=told("print('a')"))
    second = port.answer(tmp_path, "two", None, environ=told("print('b')"))
    assert first.run != second.run
    assert (port.message_of(first.run), port.message_of(second.run)) == ("one", "two")


def test_the_shop_s_conversation_graph_runs_the_message_with_its_handoff_in_the_shop_s_repository(port, tmp_path):
    repository = tmp_path / "shop-repository"
    given = a_handoff(tmp_path)
    line = port.command(repository, "Tag it", given, {})
    assert line == ["python3", str(repository / "plugin" / "scripts" / "shop"), "work", "converse",
                    "--message=Tag it", "--handoff=" + port.handoff_text(given), "--json"]
    assert "The release is planned" in port.handoff_text(given)
    assert not hasattr(port, "PERMISSION_MODE")


@pytest.mark.parametrize("text", ["--help", "-v"])
def test_a_message_and_a_handoff_that_start_with_a_dash_are_no_options(port, tmp_path, monkeypatch, text):
    monkeypatch.setattr(port, "handoff_text", lambda handoff: text)
    line = port.command(tmp_path, text, None, {})
    assert line[-3:] == ["--message=" + text, "--handoff=" + text, "--json"]


def test_the_graph_run_is_given_no_standard_input(port, tmp_path, monkeypatch):
    repository = a_shop(tmp_path, {"outcome": "done", "content": {"conversation answer": "Tagged"}})
    run, given = port.subprocess.run, []
    monkeypatch.setattr(port.subprocess, "run", lambda *args, **options: given.append(options) or run(*args, **options))
    port.answer(repository, "Tag it", None, environ={})
    assert [options.get("stdin") for options in given] == [port.subprocess.DEVNULL]


def a_shop(tmp_path, said):
    """A shop's repository whose `shop` prints `said` as its JSON response and the arguments it was given."""
    repository = tmp_path / "shop-repository"
    (repository / "plugin" / "scripts").mkdir(parents=True)
    (repository / "plugin" / "scripts" / "shop").write_text(
        "import json, os, sys\nsaid = %r\nsaid.setdefault('content', {})['argv'] = sys.argv[1:]\n"
        "said['content']['cwd'] = os.getcwd()\nprint(json.dumps(said))\nsys.exit(0 if said['outcome'] == 'done' else 1)\n"
        % (said,))
    return repository


def test_the_conversation_answer_of_the_graph_run_is_the_agent_run_s_answer(port, tmp_path):
    repository = a_shop(tmp_path, {"outcome": "done", "content": {"conversation answer": "Tagged"}})
    found = port.answer(repository, "Tag it", None, environ={})
    assert found.text == "Tagged"
    assert port.answer_of(found.run) == "Tagged" and port.message_of(found.run) == "Tag it"


def test_a_graph_run_that_does_not_answer_is_named_and_keeps_no_answer(port, tmp_path):
    repository = a_shop(tmp_path, {"outcome": "failed", "errors": [{"reason": "no agent", "names": []}]})
    with pytest.raises(port.agent.AgentError) as failed:
        port.answer(repository, "Tag it", None, environ={})
    assert "work converse" in str(failed.value) and "no agent" in str(failed.value)
    assert port.answer_of(repository / port.FOLDER / "1") is None


def test_messaging_agent_replaces_the_whole_command_line(port, tmp_path):
    assert port.command(tmp_path, "m", None, told("print('a')")) == [sys.executable, "-c", "print('a')"]


def test_the_plain_agent_of_other_conversations_is_unchanged(port):
    assert port.agent.command({}) == ["claude", "-p"]


def test_a_failed_agent_program_is_named_and_its_agent_run_keeps_no_answer(port, tmp_path):
    with pytest.raises(port.agent.AgentError) as failed:
        port.answer(tmp_path, "one", None, environ=told("import sys; sys.exit(4)"))
    assert "the agent program `%s`" % shlex.join([sys.executable, "-c", "import sys; sys.exit(4)"]) in str(failed.value)
    assert port.answer_of(tmp_path / port.FOLDER / "1") is None

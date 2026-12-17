"""The shop agent's first adapter (scripts/shop_agent.py): the agent program runs in the shop's repository, a fresh
agent run each message, given the handoff and the message, the message last; a failure names the agent program."""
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


def test_claude_code_runs_with_the_shop_s_tools_and_no_prompt(port):
    line = port.command({})
    assert line[:2] == port.agent.AGENT
    assert line[line.index("--permission-mode") + 1] == "dontAsk"
    tools = line[line.index("--allowedTools") + 1:]
    assert tools == list(port.TOOLS)
    assert {"Read", "Glob", "Grep", "Skill", "Workflow", "Bash(python3:*)", "Bash(git:*)"} == set(tools)
    assert "Edit" not in tools and "Write" not in tools


def test_messaging_agent_replaces_the_whole_command_line(port):
    assert port.command(told("print('a')")) == [sys.executable, "-c", "print('a')"]


def test_the_plain_agent_of_other_conversations_is_unchanged(port):
    assert port.agent.command({}) == ["claude", "-p"]


def test_a_failed_agent_program_is_named_and_its_agent_run_keeps_no_answer(port, tmp_path):
    with pytest.raises(port.agent.AgentError) as failed:
        port.answer(tmp_path, "one", None, environ=told("import sys; sys.exit(4)"))
    assert "the agent program `%s`" % shlex.join([sys.executable, "-c", "import sys; sys.exit(4)"]) in str(failed.value)
    assert port.answer_of(tmp_path / port.FOLDER / "1") is None

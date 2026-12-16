"""The agent's adapter (scripts/agent.py): the agent program runs in an empty folder outside any repository, so no
repository's project settings, hooks or CLAUDE.md reach it, and a failure names the agent program."""
import os
import shlex
import sys
from pathlib import Path

import pytest


@pytest.fixture
def agent(request, monkeypatch):
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import agent
    return agent


def told(code):
    """A `MESSAGING_AGENT` that runs the Python `code`."""
    return {"MESSAGING_AGENT": shlex.join([sys.executable, "-c", code])}


def test_the_agent_program_runs_in_an_empty_folder_outside_any_repository(agent, request):
    folder = Path(agent.answer("Subject: s\n", told("import os; print(os.getcwd()); print(os.listdir('.'))")
                               ).splitlines()[0]).resolve()
    assert folder != Path(os.getcwd()).resolve()
    assert request.config.rootpath.resolve() not in [folder, *folder.parents]
    assert not any((place / ".git").exists() or (place / "CLAUDE.md").exists() or (place / ".claude").is_dir()
                   for place in [folder, *folder.parents] if place != Path.home())
    assert not folder.exists()      # its own, gone once the agent has answered


def test_the_agent_program_is_given_only_the_conversation(agent):
    assert agent.answer("Subject: s\n\nperson:\nhello\n", told("import sys; print(sys.stdin.read()[::-1])")) \
        == "olleh\n:nosrep\n\ns :tcejbuS"


def test_a_failed_agent_program_is_named(agent):
    with pytest.raises(agent.AgentError) as failed:
        agent.answer("Subject: s\n", told("import sys; sys.exit(4)"))
    assert "the agent program `%s`" % shlex.join([sys.executable, "-c", "import sys; sys.exit(4)"]) in str(failed.value)

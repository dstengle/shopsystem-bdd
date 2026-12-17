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


def test_a_run_s_agent_on_a_conversation_not_with_the_shop_is_given_only_the_conversation_in_an_empty_folder(
        agent, tmp_path, monkeypatch):
    """A participant other than the shop, with a repository of its own: its run's agent is not the shop agent."""
    import conversation_store as store
    import mailboxes
    import runs
    repository = tmp_path / "another-repository"
    (repository / ".shop" / "directives").mkdir(parents=True)
    (repository / ".shop" / "directives" / "1.md").write_text(
        "---\nid: directive/shop/directive-1\nkind: directive\nstatus: live\ndate: 2026-12-16\nquote: quote-1\n"
        "---\n\n# directive-1\n\n> The words of d1\n")
    root = tmp_path / "context"
    root.mkdir()
    mailboxes.register(root, "another", repository)
    conversation, _ = store.start(root, "s")
    store.set_participants(root, conversation, ["another"])
    store.add(root, conversation, "person", "hello")
    monkeypatch.setenv("MESSAGING_AGENT", told("import os, sys; print(os.getcwd()); print(sys.stdin.read(), end='')")
                       ["MESSAGING_AGENT"])
    run = runs.start(root, conversation).run
    where, given = runs.answer(run)["response"].split("\n", 1)
    assert given.rstrip("\n") == "Subject: s\n\nperson:\nhello"
    assert repository.resolve() not in [Path(where).resolve(), *Path(where).resolve().parents]


def test_a_failed_agent_program_is_named(agent):
    with pytest.raises(agent.AgentError) as failed:
        agent.answer("Subject: s\n", told("import sys; sys.exit(4)"))
    assert "the agent program `%s`" % shlex.join([sys.executable, "-c", "import sys; sys.exit(4)"]) in str(failed.value)

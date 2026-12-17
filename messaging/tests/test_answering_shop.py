"""The answer to a message written in a conversation with the shop (scripts/answering.py): a run started on it, in
the shop's repository, answers through the shop agent, and ends once the answer is kept; a failure is kept as any."""
import shlex
import sys
from pathlib import Path

import pytest


@pytest.fixture
def shop(request, monkeypatch, tmp_path):
    """A conversation with the shop, its repository kept, holding the person's message."""
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import conversation_store as store
    import mailboxes
    repository = tmp_path / "shop-repository"
    repository.mkdir()
    root = tmp_path / "context"
    root.mkdir()
    mailboxes.register(root, "shop", repository)
    conversation, _ = store.start(root, "Release")
    store.set_participants(root, conversation, ["shop"])
    store.add(root, conversation, "person", "Tag the release")
    store.set_progress(root, conversation, "answering")
    return root, conversation, repository


def told(monkeypatch, code):
    monkeypatch.setenv("MESSAGING_AGENT", shlex.join([sys.executable, "-c", code]))


def test_a_message_to_the_shop_is_answered_by_the_shop_agent_in_its_repository(shop, monkeypatch):
    import answering
    import conversation_store as store
    import runs
    root, conversation, repository = shop
    told(monkeypatch, "import os, sys; sys.stdin.read(); print(os.getcwd())")
    assert answering.answer(root, conversation) == 0
    author, text = store.last(root, conversation)
    assert author == "agent" and Path(text).resolve() == repository.resolve()
    assert (store.status(root, conversation), store.progress(root, conversation)) == ("unread", "idle")
    assert runs.current(root, conversation) is None


def test_a_failed_shop_agent_is_kept_as_the_conversation_s_failure(shop, monkeypatch):
    import answering
    import conversation_store as store
    root, conversation, _ = shop
    told(monkeypatch, "import sys; sys.exit(4)")
    assert answering.answer(root, conversation) == 1
    assert store.last(root, conversation)[0] == "person"
    assert store.progress(root, conversation) == "idle"

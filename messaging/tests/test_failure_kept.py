"""The mail client (scripts/mail_client.py) names an agent program that failed on a message while no mail client ran:
started again, it names the failure kept, and again when the conversation is opened."""
import asyncio

import pytest


@pytest.fixture
def kept(request, monkeypatch, tmp_path):
    """A conversation whose agent program failed on its last message after the person quit the mail client."""
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import conversation_store as store
    conversation, _ = store.start(tmp_path, "Failed while quit")
    store.add(tmp_path, conversation, "person", "hello")
    store.set_progress(tmp_path, conversation, "answering")
    store.fail(tmp_path, conversation, "the agent program `claude -p` exited with 4")
    return tmp_path


def seen(root, *keys):
    """The status line of the mail client started on `root` once each key is pressed."""
    from mail_client import MailClient

    async def run():
        app = MailClient(root)
        async with app.run_test() as pilot:
            await pilot.pause()
            await pilot.press(*keys)
            await pilot.pause()
            return str(app.query_one("#status").visual).strip()
    return asyncio.run(run())


def test_a_failure_kept_while_quit_is_named_when_the_mail_client_starts(kept):
    status = seen(kept)
    assert "did not answer" in status and "claude -p" in status and "Failed while quit" in status


def test_a_failure_kept_while_quit_is_named_when_its_conversation_is_opened(kept):
    status = seen(kept, "ctrl+l", "enter")
    assert "did not answer" in status and "claude -p" in status

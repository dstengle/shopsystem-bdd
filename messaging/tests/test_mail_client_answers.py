"""The mail client (scripts/mail_client.py): what the person writes in a conversation that holds a question that
waits answers the question (questions#r3), kept with the person and its date; the conversation takes turns again and
no answer is started."""
import asyncio

import pytest


@pytest.fixture
def waiting(request, monkeypatch, tmp_path):
    """A conversation that holds a question that waits, and the answers started, recorded in place of a process."""
    monkeypatch.syspath_prepend(str(request.config.rootpath / "scripts"))
    import answering
    import conversation_store as store
    import question_store as questions
    conversation, _ = store.start(tmp_path, "Which branch")
    question = questions.ask(tmp_path, conversation, "Which branch does the work go on?")
    started = []
    monkeypatch.setattr(answering, "started", lambda root, c: started.append(c))
    return tmp_path, conversation, question, started


def written(root, conversation, text):
    """The state line of the mail client started on `root` once the person opens the conversation and writes."""
    from mail_client import MailClient

    async def run():
        app = MailClient(root)
        async with app.run_test() as pilot:
            await pilot.pause()
            app.show(conversation)
            await pilot.pause()
            app.write(text)
            await pilot.pause()
            return str(app.query_one("#shown-state").visual).strip()
    return asyncio.run(run())


def test_what_the_person_writes_answers_the_waiting_question_and_starts_no_answer(waiting):
    import conversation_store as store
    import question_store as questions
    root, conversation, question, started = waiting
    state = written(root, conversation, "On main.")
    assert questions.status(root, question) == "answered"
    assert [(a["participant"], a["text"]) for a in questions.answers(root, question)] == [("person", "On main.")]
    assert questions.answers(root, question)[0]["date"]
    assert questions.state(root, conversation) == "taking-turns"
    assert started == []
    assert store.progress(root, conversation) != "answering"
    assert ("person", "On main.") in list(store.messages(root, conversation))
    assert "needs-input" not in state

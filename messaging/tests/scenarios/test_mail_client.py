"""The step bindings of features/mail-client.feature: a When drives the mail client (scripts/mail_client.py) with
Textual's pilot, the stand-in agent in place of a model, and takes what its screen shows; a Then reads that and the
conversations kept, a folder a conversation and a file a message."""
import asyncio
import shlex
import sys

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("mail-client.feature")


@pytest.fixture
def world(tmp_path, request, monkeypatch):
    rootpath = request.config.rootpath
    monkeypatch.syspath_prepend(str(rootpath / "scripts"))
    agent = shlex.join([sys.executable, str(rootpath / "tests" / "scenarios" / "stand_in_agent.py")])
    monkeypatch.setenv("MESSAGING_AGENT", agent)
    return {"dir": tmp_path, "subjects": {}, "subject_of": {}, "listed": set(), "messages": {}, "answers": {},
            "conversations": [], "held": [], "ids": {}, "shows": None, "screen": None, "returned": []}


def store():
    import conversation_store
    return conversation_store


def folder(world, c):
    return world["dir"] / "conversations" / world["ids"][c]


def kept_messages(world, c):
    """The (author, text) of each message file of the conversation c, in the order written."""
    files = sorted(p for p in folder(world, c).iterdir() if p.name != "subject.txt")
    return [(p.stem.split("-", 1)[1], p.read_text().strip()) for p in files]


def kept(world):
    """The conversations and the messages the Givens name, kept before the mail client starts."""
    for c in world["conversations"]:
        subject = world["subjects"].get(world["subject_of"].get(c), "Subject of " + c)
        world["ids"][c] = store().start(world["dir"], subject)[0]
    for c, m in world["held"]:
        store().add(world["dir"], world["ids"][c], "person", world["messages"][m])


def screen(app):
    """What the mail client shows: the subjects listed, the conversation shown, its messages and the status line."""
    text = lambda widget: str(widget.visual).strip()
    return {"listed": [text(w) for w in app.query(".subject-line")],
            "subject": text(app.query_one("#shown-subject")),
            "messages": [tuple(text(w).split("\n", 1)) for w in app.query(".message")],
            "status": text(app.query_one("#status"))}


def drive(world, *actions):
    """Start the mail client on the world's folder, run each action with the pilot, and keep what it shows."""
    from mail_client import MailClient

    async def run():
        app = MailClient(world["dir"])
        async with app.run_test() as pilot:
            await pilot.pause()
            for action in actions:
                await action(pilot)
                await app.workers.wait_for_complete()
                await pilot.pause()
            world["screen"] = screen(app)
    asyncio.run(run())


def typed(text):
    async def action(pilot):
        await pilot.press(*["space" if ch == " " else ch for ch in text])
    return action


def keys(*names):
    async def action(pilot):
        await pilot.press(*names)
    return action


def opened(world, c):
    """Open the conversation c from the list: focus the list, go down to it and select it."""
    at = [world["ids"][k] for k in world["conversations"]].index(world["ids"][c])
    return keys("ctrl+l", *(["down"] * at), "enter")


@given(parsers.parse("a mail client {m}"))
def a_mail_client(world, m):
    pass


@given(parsers.parse("a subject {s}"))
def a_subject(world, s):
    world["subjects"][s] = "Plans for " + s


@given(parsers.parse("a conversation {c}"))
def a_conversation(world, c):
    world["conversations"].append(c)


@given(parsers.parse("the conversation {c} has the subject {s}"))
def has_subject_already(world, c, s):
    world["subject_of"][c] = s


@given(parsers.parse("a message {m}"))
def a_message(world, m):
    world["messages"][m] = "The text of " + m


@given(parsers.parse("the conversation {c} holds the message {m}"))
def holds_already(world, c, m):
    world["held"].append((c, m))


@given(parsers.parse("the conversation {c} does not hold the message {m}"))
def holds_not_already(world, c, m):
    assert (c, m) not in world["held"]


@given(parsers.parse("the mail client {m} shows the conversation {c}"))
def shows_already(world, m, c):
    world["shows"] = c


@when(parsers.parse("the person starts the mail client {m}"))
def start_mail_client(world, m):
    kept(world)
    drive(world)
    world["returned"] = world["screen"]["listed"]


def new_conversation(world, c, subject):
    kept(world)
    drive(world, keys("ctrl+n"), typed(subject), keys("enter"))
    for conversation, kept_subject in store().listed(world["dir"]):
        if conversation not in world["ids"].values() and kept_subject == subject.strip():
            world["ids"][c] = conversation


@when(parsers.parse("the person starts a conversation {c} in the mail client {m} with the subject {s}"))
def start_with_subject(world, c, m, s):
    new_conversation(world, c, world["subjects"][s])


@when(parsers.parse("the person starts a conversation {c} in the mail client {m} without a subject"))
def start_without_subject(world, c, m):
    new_conversation(world, c, "")


@when(parsers.parse("the person writes the message {m} in the mail client {n}"))
def write(world, m, n):
    kept(world)
    drive(world, opened(world, world["shows"]), keys("ctrl+r"), typed(world["messages"][m]), keys("enter"))


@when(parsers.parse("the person opens the conversation {c} in the mail client {m}"))
def open_conversation(world, c, m):
    kept(world)
    drive(world, opened(world, c))
    world["returned"] = [world["screen"]["subject"]]


@then(parsers.parse("the mail client service keeps the conversation {c}"))
def keeps_conversation(world, c):
    assert c in world["ids"], world["screen"]["status"]
    assert (folder(world, c) / "subject.txt").read_text().strip() in world["subjects"].values()


@then(parsers.parse("the mail client service returns the conversation {c}"))
def returns_conversation(world, c):
    subject = (folder(world, c) / "subject.txt").read_text().strip()
    assert world["screen"]["subject"] == subject
    assert world["screen"]["messages"] == []
    assert subject in world["screen"]["listed"]


@then("the mail client service refuses this request")
def refuses(world):
    assert world["screen"]["status"].startswith("Refused")
    assert store().listed(world["dir"]) == []


@then(parsers.parse("the mail client service names the subject {s}"))
def names_subject(world, s):
    assert "subject" in world["screen"]["status"]


@then(parsers.parse("the conversation {c} has the subject {s}"))
def has_subject(world, c, s):
    if c not in world["ids"]:       # refused: the subject it lacks is the one the refusal names, and nothing is kept
        assert "subject" in world["screen"]["status"]
        assert store().listed(world["dir"]) == []
        return
    text = (folder(world, c) / "subject.txt").read_text().strip()
    if s in world["subjects"]:
        assert world["subjects"][s] == text
    world["subjects"][s] = text
    if s in world["listed"]:
        assert text in world["returned"]


@then(parsers.parse("the mail client service returns the subject {s}"))
def returns_subject(world, s):
    assert world["returned"]
    if s in world["subjects"]:
        assert world["subjects"][s] in world["returned"]
    world["listed"].add(s)


@then(parsers.parse("the conversation {c} holds the message {m}"))
def holds(world, c, m):
    assert ("person", world["messages"][m]) in kept_messages(world, c)


@then(parsers.parse("the mail client service keeps the message {m}"))
def keeps_message(world, m):
    assert any(("person", world["messages"][m]) in kept_messages(world, c) for c in world["ids"])
    assert ("person:", world["messages"][m]) in world["screen"]["messages"]


@then(parsers.parse("the mail client service returns the answer {a}"))
def returns_answer(world, a):
    answers = [text for author, text in world["screen"]["messages"] if author == "agent:"]
    assert answers and answers[-1].startswith("Stand-in answer to: ")
    world["answers"][a] = answers[-1]


@then(parsers.parse("the answer {a} follows the message {m}"))
def follows(world, a, m):
    assert world["answers"][a].startswith("Stand-in answer to: " + world["messages"][m] + " ")
    shown = world["screen"]["messages"]
    at = shown.index(("person:", world["messages"][m]))
    assert shown[at + 1:at + 2] == [("agent:", world["answers"][a])]
    messages = kept_messages(world, world["shows"])
    at = messages.index(("person", world["messages"][m]))
    assert messages[at + 1:at + 2] == [("agent", world["answers"][a])]


@then(parsers.parse("the mail client service keeps the answer {a}"))
def keeps_answer(world, a):
    assert ("agent", world["answers"][a]) in kept_messages(world, world["shows"])


@then(parsers.parse("the mail client service returns the message {m}"))
def returns_message(world, m):
    assert ("person:", world["messages"][m]) in world["screen"]["messages"]


@then(parsers.parse("the mail client service does not return the message {m}"))
def returns_not_message(world, m):
    assert all(world["messages"][m] not in text for _, text in world["screen"]["messages"])

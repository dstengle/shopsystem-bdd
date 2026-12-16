"""The step bindings of features/conversations.feature: a When runs the conversations program with the command and
options of spec/adapters/cli.toml, with the stand-in agent in place of a model; a Then reads its exit, its output and
the conversations it kept, a folder a conversation and a file a message."""
import shlex
import subprocess
import sys

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("conversations.feature")


@pytest.fixture
def world(tmp_path, request):
    rootpath = request.config.rootpath
    agent = shlex.join([sys.executable, str(rootpath / "tests" / "scenarios" / "stand_in_agent.py")])
    return {"dir": tmp_path, "program": rootpath / "scripts" / "conversations.py", "agent": agent,
            "subjects": {}, "listed": set(), "messages": {}, "answers": {},
            "conversations": [], "held": [], "ids": {}, "run": None}


def conversations(world, *args):
    env = {"MESSAGING_AGENT": world["agent"], "PATH": "/usr/bin:/bin"}
    world["run"] = subprocess.run([sys.executable, str(world["program"]), "--root", str(world["dir"]), *args],
                                  capture_output=True, text=True, env=env)
    return world["run"]


def folder(world, c):
    return world["dir"] / "conversations" / world["ids"][c]


def kept_messages(world, c):
    """The (author, text) of each message file of the conversation c, in the order written."""
    files = sorted(p for p in folder(world, c).iterdir() if p.name != "subject.txt")
    return [(p.stem.split("-", 1)[1], p.read_text().strip()) for p in files]


def returned_subjects(world):
    """The subjects a listing returned: each line is a conversation's id and its subject."""
    return [line.split(None, 1)[1] for line in world["run"].stdout.splitlines() if len(line.split(None, 1)) == 2]


def start(world, c, subject):
    run = conversations(world, "start", "--subject", subject)
    assert run.returncode == 0, run.stderr
    world["ids"][c] = run.stdout.split()[0]


def kept(world):
    """The conversations and the messages the Givens name, kept before the request that reads them."""
    for c in world["conversations"]:
        start(world, c, "Subject of " + c)
    for c, m in world["held"]:
        assert conversations(world, "write", "--conversation", world["ids"][c],
                             "--message", world["messages"][m]).returncode == 0


@given(parsers.parse("a subject {s}"))
def a_subject(world, s):
    world["subjects"][s] = "Plans for " + s


@given(parsers.parse("a conversation {c}"))
def a_conversation(world, c):
    world["conversations"].append(c)


@given(parsers.parse("a message {m}"))
def a_message(world, m):
    world["messages"][m] = "The text of " + m


@given(parsers.parse("the conversation {c} holds the message {m}"))
def holds_already(world, c, m):
    world["held"].append((c, m))


@given(parsers.parse("the conversation {c} does not hold the message {m}"))
def holds_not_already(world, c, m):
    assert (c, m) not in world["held"]


@when(parsers.parse("the person starts a conversation {c} with the subject {s}"))
def start_with_subject(world, c, s):
    run = conversations(world, "start", "--subject", world["subjects"][s])
    if run.returncode == 0 and run.stdout.split():
        world["ids"][c] = run.stdout.split()[0]


@when(parsers.parse("the person starts a conversation {c} without a subject"))
def start_without_subject(world, c):
    conversations(world, "start")


@when(parsers.parse("the person writes the message {m} in the conversation {c}"))
def write(world, m, c):
    kept(world)
    conversations(world, "write", "--conversation", world["ids"][c], "--message", world["messages"][m])


@when("the person lists the conversations")
def list_conversations(world):
    kept(world)
    conversations(world, "list")


@when(parsers.parse("the person opens the conversation {c}"))
def open_conversation(world, c):
    kept(world)
    conversations(world, "open", "--conversation", world["ids"][c])


@then(parsers.parse("the conversations service keeps the conversation {c}"))
def keeps_conversation(world, c):
    assert world["run"].returncode == 0, world["run"].stderr
    subject = folder(world, c) / "subject.txt"
    assert subject.read_text().strip() in world["subjects"].values()


@then(parsers.parse("the conversations service returns the conversation {c}"))
def returns_conversation(world, c):
    run = world["run"]
    assert run.returncode == 0, run.stderr
    first = run.stdout.splitlines()[0]
    assert first.split()[0] == world["ids"][c]
    assert first.split(None, 1)[1] == (folder(world, c) / "subject.txt").read_text().strip()


@then("the conversations service refuses this request")
def refuses(world):
    assert world["run"].returncode == 1


@then(parsers.parse("the conversations service names the subject {s}"))
def names_subject(world, s):
    assert "--subject" in world["run"].stderr


@then(parsers.parse("the conversation {c} has the subject {s}"))
def has_subject(world, c, s):
    if c not in world["ids"]:       # refused: the subject it lacks is the one the refusal names, and nothing is kept
        assert "--subject" in world["run"].stderr
        assert not (world["dir"] / "conversations").exists() or not any((world["dir"] / "conversations").iterdir())
        return
    text = (folder(world, c) / "subject.txt").read_text().strip()
    if s in world["subjects"]:
        assert world["subjects"][s] == text
    world["subjects"][s] = text
    if s in world["listed"]:
        assert text in returned_subjects(world)


@then(parsers.parse("the conversations service returns the subject {s}"))
def returns_subject(world, s):
    run = world["run"]
    assert run.returncode == 0, run.stderr
    if s in world["subjects"]:
        assert world["subjects"][s] in returned_subjects(world)
    world["listed"].add(s)


@then(parsers.parse("the conversation {c} holds the message {m}"))
def holds(world, c, m):
    assert ("person", world["messages"][m]) in kept_messages(world, c)


@then(parsers.parse("the conversations service keeps the message {m}"))
def keeps_message(world, m):
    assert world["run"].returncode == 0, world["run"].stderr
    assert any(("person", world["messages"][m]) in kept_messages(world, c) for c in world["ids"])


@then(parsers.parse("the conversations service returns the answer {a}"))
def returns_answer(world, a):
    run = world["run"]
    assert run.returncode == 0, run.stderr
    assert run.stdout.startswith("Stand-in answer to: ")
    world["answers"][a] = run.stdout.strip()


@then(parsers.parse("the answer {a} follows the message {m}"))
def follows(world, a, m):
    assert world["answers"][a].startswith("Stand-in answer to: " + world["messages"][m] + " ")
    found = [kept_messages(world, c) for c in world["ids"]]
    found = [messages for messages in found if ("person", world["messages"][m]) in messages]
    assert found
    for messages in found:
        at = messages.index(("person", world["messages"][m]))
        assert messages[at + 1:at + 2] == [("agent", world["answers"][a])]


@then(parsers.parse("the conversations service keeps the answer {a}"))
def keeps_answer(world, a):
    assert any(("agent", world["answers"][a]) in kept_messages(world, c) for c in world["ids"])


@then(parsers.parse("the conversations service returns the message {m}"))
def returns_message(world, m):
    assert world["run"].returncode == 0, world["run"].stderr
    assert world["messages"][m] in world["run"].stdout.splitlines()


@then(parsers.parse("the conversations service does not return the message {m}"))
def returns_not_message(world, m):
    assert world["messages"][m] not in world["run"].stdout

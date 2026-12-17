"""The step bindings of features/mail-client.feature: a When drives the mail client (scripts/mail_client.py) with
Textual's pilot, the stand-in agent in place of a model, and takes what its screen shows; a Then reads that and the
conversations kept, a folder a conversation and a file a message; the world they share is mail_client_world's."""
from pytest_bdd import given, parsers, scenarios, then, when

import mail_client_filing as folders
import mail_client_lines as lines
import mail_client_progress as progress
import mail_client_shop as shop
from mail_client_world import drive, folder, gate, keep_last_messages, keep_progress, kept, kept_messages, keys
from mail_client_world import opened, row, store, typed, world, written  # noqa: F401  (world: the steps' fixture)

scenarios("mail-client.feature")
for bound in (progress, folders, shop, lines):
    globals().update({name: step for name, step in vars(bound).items() if name.startswith("pytestbdd_")})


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
    keep_last_messages(world)
    keep_progress(world)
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


@given(parsers.parse("a new conversation {n}"))
def a_new_conversation(world, n):
    pass


@when(parsers.parse("the person starts the new conversation {n} in the mail client {m}"))
def start_new(world, n, m):
    """With a conversation holding a message shown, the person asks for a new conversation (ctrl+n)."""
    world["conversations"].append("shown")
    world["messages"]["shown"] = "A message of the conversation shown before"
    world["held"].append(("shown", "shown"))
    kept(world)
    drive(world, opened(world, "shown"), keys("ctrl+n"))


@then(parsers.parse("the mail client service returns the new conversation {n}"))
def returns_new(world, n):
    """The new conversation's subject is asked for, none typed yet, and nothing is kept for it."""
    assert world["screen"]["new"] == ("",) and world["screen"]["focused"] == "subject"
    assert world["screen"]["subject"] == ""
    assert len(store().listed(world["dir"])) == len(world["conversations"])


@then("the mail client service does not return a message")
def returns_no_message(world):
    assert world["screen"]["messages"] == [] and world["screen"]["progress"] == ""


@when(parsers.parse("the person writes the message {m} in the mail client {n}"))
def write(world, m, n):
    progress.write_answered_later(world, m)


@given(parsers.parse("an agent {a}"))
def an_agent(world, a):
    pass


@given(parsers.parse("the status of the conversation {c} is `{value}`"))
def status_already(world, c, value):
    if value == "unread":
        world["unread"].add(c)


@when(parsers.parse("the agent {a} answers the message {m} in the conversation {c}"))
def agent_answers(world, a, m, c):
    """The person writes the message m in the conversation c; while the mail client shows the conversation the Givens
    name, the agent's answer lands, held back until then when c is another conversation; with no mail client shown,
    it lands once the person has quit the mail client, started again afterwards."""
    if world["shows"] is None:
        return progress.write_and_quit(world, c, m)
    kept(world)
    world["answered"] = c
    if c == world["shows"]:
        drive(world, *written(world, c, m))
    else:
        drive(world, gate(world, False), *written(world, c, m), opened(world, world["shows"]), gate(world, True),
              waiting=False)


@when(parsers.parse("the person opens the conversation {c} in the mail client {m}"))
def open_conversation(world, c, m):
    kept(world)
    keep_progress(world)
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
    """Refused: nothing is kept but what the Givens kept, each conversation in the folder they filed it in."""
    assert world["screen"]["status"].startswith("Refused")
    given = [world["ids"][c] for c in world["conversations"]]
    assert [n for n, _ in store().listed(world["dir"])] == given
    for c in world["conversations"]:
        name = world["folders"].get(world["filed"].get(c))
        assert store().folder(world["dir"], world["ids"][c]) == name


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
    assert world["decoy"] not in world["returned"]      # a conversation in another folder than the one listed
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
    assert world["answers"].setdefault(a, answers[-1]) == answers[-1]
    assert store().status(world["dir"], world["ids"][world["answered"]]) == "read"   # read as it lands
    assert answers[-1] in row(world, world["answered"])["last"]                       # and the list's last message
    assert row(world, world["answered"])["status"] == "read"


@then(parsers.parse("the answer {a} follows the message {m}"))
def follows(world, a, m):
    assert world["answers"][a].startswith("Stand-in answer to: " + world["messages"][m] + " ")
    if world["answered"] == world["shows"]:
        shown = world["screen"]["messages"]
        at = shown.index(("person:", world["messages"][m]))
        assert shown[at + 1:at + 2] == [("agent:", world["answers"][a])]
    messages = kept_messages(world, world["answered"])
    at = messages.index(("person", world["messages"][m]))
    assert messages[at + 1:at + 2] == [("agent", world["answers"][a])]


@then(parsers.parse("the mail client service keeps the answer {a}"))
def keeps_answer(world, a):
    answers = [text for author, text in kept_messages(world, world["answered"]) if author == "agent"]
    if a not in world["answers"]:
        assert answers and answers[-1].startswith("Stand-in answer to: "), answers
        world["answers"][a] = answers[-1]
    assert world["answers"][a] in answers


@then(parsers.parse("the mail client service returns the last message {l}"))
def returns_last_message(world, l):
    assert world["screen"]["rows"] and all(r["last"] for r in world["screen"]["rows"]), world["screen"]["rows"]


@then(parsers.parse("the conversation {c} has the last message {l}"))
def has_last_message(world, c, l):
    author, text = kept_messages(world, c)[-1]
    assert text.splitlines()[0] in row(world, c)["last"]
    assert all(text not in r["last"] for r in world["screen"]["rows"] if r is not row(world, c))


@then(parsers.parse("the mail client service returns the status of the conversation {c}"))
def returns_status(world, c):
    assert row(world, c)["status"] == store().status(world["dir"], world["ids"][c])


@then(parsers.parse("the mail client service sets the status of the conversation {c} to `{value}`"))
def sets_status(world, c, value):
    assert store().status(world["dir"], world["ids"][c]) == value
    assert row(world, c)["status"] == value
    if value == "unread":       # the answer landed while another conversation was shown, or none, and is not shown
        shows = folder(world, world["shows"]) / "subject.txt" if world["shows"] is not None else None
        assert world["screen"]["subject"] == (shows.read_text().strip() if shows else "")
        assert all(not text.startswith("Stand-in answer to: ") for _, text in world["screen"]["messages"])


@then(parsers.parse("the mail client service returns the message {m}"))
def returns_message(world, m):
    assert ("person:", world["messages"][m]) in world["screen"]["messages"]


@then(parsers.parse("the mail client service does not return the message {m}"))
def returns_not_message(world, m):
    assert all(world["messages"][m] not in text for _, text in world["screen"]["messages"])

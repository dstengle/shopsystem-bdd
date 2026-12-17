"""The step bindings of features/threads.feature: a When runs the threads program with the command and options of
spec/adapters/cli.toml; a Then reads its exit and its output, the listing, the conversations and the messages it
returned, and what is kept: the conversations and the mailboxes that hold them. The world is threads_world's."""
from pytest_bdd import given, parsers, scenarios, then, when

from threads_world import boxes, conversation, kept, owner, participant, program, returned, returned_ids
from threads_world import returned_subjects, store, text
from threads_world import tw  # noqa: F401  (the steps' fixture)

scenarios("threads.feature")


@given(parsers.parse("a participant {p}"))
def a_participant(tw, p):
    participant(tw, p)


@given(parsers.parse("a correspondent {c}"))
def a_correspondent(tw, c):
    tw["participants"][c] = "correspondent-" + c


@given(parsers.parse("a conversation {c}"))
def a_conversation(tw, c):
    conversation(tw, c)


@given(parsers.parse("a mailbox {m}"))
def a_mailbox(tw, m):
    owner(tw, m)


@given(parsers.parse("a listing {l}"))
def a_listing(tw, l):
    tw["listings"].setdefault(l, {"of": None, "not": [], "stdout": None})


@given(parsers.parse("a subject {s}"))
def a_subject(tw, s):
    tw["subjects"][s] = "subject-" + s


@given(parsers.parse("a phrase {p}"))
def a_phrase(tw, p):
    tw["phrases"][p] = "phrase-" + p


@given(parsers.parse("a message {m}"))
def a_message(tw, m):
    tw["messages"][m] = None


@given(parsers.re(r"the participant (?P<p>\S+) has the listing (?P<l>\S+)$"))
def has_listing(tw, p, l):
    tw["listings"][l]["of"] = participant(tw, p)


@given(parsers.re(r"the participant (?P<p>\S+) has the mailbox (?P<m>\S+)$"))
def has_mailbox(tw, p, m):
    tw["mailboxes"][m] = participant(tw, p)


@given(parsers.re(r"the conversation (?P<c>\S+) is with the (participant|correspondent) (?P<p>\S+)$"))
def is_with(tw, c, p):
    conversation(tw, c)["with"].append(participant(tw, p))


@given(parsers.re(r"the conversation (?P<c>\S+) is not with the participant (?P<p>\S+)$"))
def is_not_with(tw, c, p):
    assert participant(tw, p) not in conversation(tw, c)["with"]


@given(parsers.re(r"the conversation (?P<c>\S+) has the subject (?P<s>\S+)$"))
def has_subject_already(tw, c, s):
    conversation(tw, c)["subject"] = s


@given(parsers.re(r"the conversation (?P<c>\S+) does not have the subject (?P<s>\S+)$"))
def has_not_subject(tw, c, s):
    assert conversation(tw, c)["subject"] != s


@given(parsers.re(r"the message (?P<m>\S+) contains the phrase (?P<p>\S+)$"))
def contains(tw, m, p):
    tw["contains"].setdefault(m, []).append(p)


@given(parsers.re(r"the conversation (?P<c>\S+) holds the message (?P<m>\S+)$"))
def holds_message(tw, c, m):
    conversation(tw, c)["messages"].append(m)


@given(parsers.re(r"the conversation (?P<c>\S+) does not hold the message (?P<m>\S+)$"))
def holds_not_message(tw, c, m):
    assert m not in conversation(tw, c)["messages"]


@given(parsers.re(r"the mailbox (?P<m>\S+) holds the conversation (?P<c>\S+)$"))
def holds_conversation_already(tw, m, c):
    conversation(tw, c)["boxes"].append(m)


@given(parsers.re(r"the listing (?P<l>\S+) does not hold the conversation (?P<c>\S+)$"))
def listing_holds_not_already(tw, l, c):
    tw["listings"][l]["not"].append(c)


@when(parsers.re(r"the participant (?P<p>\S+) lists the threads$"))
def lists(tw, p):
    kept(tw)
    program(tw, "list", "--participant", participant(tw, p))


@when(parsers.re(r"the participant (?P<p>\S+) searches the threads with the subject (?P<s>\S+)$"))
def searches_subject(tw, p, s):
    kept(tw)
    program(tw, "search", "--participant", participant(tw, p), "--subject", tw["subjects"][s])


@when(parsers.re(r"the participant (?P<p>\S+) searches the threads with the correspondent (?P<c>\S+)$"))
def searches_correspondent(tw, p, c):
    kept(tw)
    program(tw, "search", "--participant", participant(tw, p), "--correspondent", participant(tw, c))


@when(parsers.re(r"the participant (?P<p>\S+) searches the threads with the phrase (?P<f>\S+)$"))
def searches_phrase(tw, p, f):
    kept(tw)
    program(tw, "search", "--participant", participant(tw, p), "--phrase", tw["phrases"][f])


@when(parsers.re(r"the participant (?P<p>\S+) reads the conversation (?P<c>\S+)$"))
def reads(tw, p, c):
    kept(tw)
    program(tw, "read", "--participant", participant(tw, p), "--conversation", tw["ids"][c])


@then(parsers.re(r"the threads service returns the listing (?P<l>\S+)$"))
def returns_listing(tw, l):
    assert returned(tw).splitlines()[0] == "listing of " + tw["listings"][l]["of"]


@then(parsers.re(r"the listing (?P<l>\S+) holds the conversation (?P<c>\S+)$"))
def listing_holds(tw, l, c):
    assert tw["ids"][c] in returned_ids(tw)


@then(parsers.re(r"the listing (?P<l>\S+) does not hold the conversation (?P<c>\S+)$"))
def listing_holds_not(tw, l, c):
    assert store().subject(tw["dir"], tw["ids"][c])         # kept all the same
    assert tw["ids"][c] not in returned_ids(tw)


@then(parsers.re(r"the threads service returns the subject (?P<s>\S+)$"))
def returns_subject(tw, s):
    returned(tw)
    tw["listed"].add(s)


@then(parsers.re(r"the conversation (?P<c>\S+) has the subject (?P<s>\S+)$"))
def has_subject(tw, c, s):
    kept_subject = store().subject(tw["dir"], tw["ids"][c])
    tw["subjects"].setdefault(s, kept_subject)
    assert tw["subjects"][s] == kept_subject
    if s in tw["listed"]:
        line = "%s %s" % (tw["ids"][c], kept_subject)
        assert line in returned(tw).splitlines(), returned(tw)


@then(parsers.re(r"the threads service returns the conversation (?P<c>\S+)$"))
def returns_conversation(tw, c):
    assert tw["ids"][c] in returned_ids(tw), returned(tw)
    assert store().subject(tw["dir"], tw["ids"][c]) in returned_subjects(tw)


@then(parsers.re(r"the threads service does not return the conversation (?P<c>\S+)$"))
def returns_not_conversation(tw, c):
    assert tw["ids"][c] not in returned_ids(tw), returned(tw)


@then(parsers.re(r"the threads service returns the message (?P<m>\S+)$"))
def returns_message(tw, m):
    assert text(tw, m) in returned(tw).splitlines()


@then(parsers.re(r"the threads service does not return the message (?P<m>\S+)$"))
def returns_not_message(tw, m):
    assert text(tw, m) not in returned(tw).splitlines()


@then(parsers.re(r"the mailbox (?P<m>\S+) holds the conversation (?P<c>\S+)$"))
def mailbox_holds(tw, m, c):
    assert tw["ids"][c] in boxes().held(tw["dir"], owner(tw, m))


@then(parsers.re(r"the threads service keeps the conversation (?P<c>\S+)$"))
def keeps_conversation(tw, c):
    returned(tw)
    given = tw["conversations"][c]
    kept_messages = [words for _, words in store().messages(tw["dir"], tw["ids"][c])]
    assert kept_messages == [text(tw, m) for m in given["messages"]]
    assert store().participants(tw["dir"], tw["ids"][c]) == given["with"]

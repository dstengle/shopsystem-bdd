"""The steps of features/mail-client.feature on a message's line breaks (test_mail_client.py): each line break a
message holds starts a line of its own in the message's text, typed with the pilot as the key that starts a new line;
a Then reads each message kept and each message the mail client shows, its lines in the order written."""
from pytest_bdd import given, parsers, then

from mail_client_world import kept_messages


def line(m, l):
    """The line the line break l starts in the message m."""
    return "the line %s starts in %s" % (l, m)


def started(l):
    return "the line %s starts" % l


@given(parsers.parse("a line break {l}"))
def a_line_break(world, l):
    world["breaks"].setdefault(None, []).append(l)


@given(parsers.parse("the message {m} holds the line break {l}"))
def holds_break(world, m, l):
    world["messages"][m] += "\n" + line(m, l)
    world["breaks"].setdefault(m, []).append(l)


@given(parsers.parse("the message {m} does not hold the line break {l}"))
def holds_not_break(world, m, l):
    assert l not in world["breaks"].get(m, [])


def holding(world, l):
    """The message that holds the line break l."""
    return next(m for m, held in world["breaks"].items() if m is not None and l in held)


def whole(world, texts):
    """Each message holding line breaks is among `texts` whole, a line for each line break it holds and one before."""
    for m, held in world["breaks"].items():
        if m is not None:
            assert world["messages"][m] in texts, texts
            assert len(world["messages"][m].split("\n")) == len(held) + 1


def kept_texts(world):
    return [text for c in world["ids"] for author, text in kept_messages(world, c) if author == "person"]


def shown_texts(world):
    return [text for author, text in world["screen"]["messages"] if author == "person:"]


@then(parsers.parse("the mail client service keeps the line break {l}"))
def keeps_break(world, l):
    whole(world, kept_texts(world))
    m = holding(world, l)
    assert "\n" + line(m, l) + "\n" in world["messages"][m] + "\n"


@then(parsers.parse("the mail client service does not keep the line break {l}"))
def keeps_not_break(world, l):
    whole(world, kept_texts(world))
    assert all(started(l) not in text for text in kept_texts(world))


@then(parsers.parse("the mail client service returns the line break {l}"))
def returns_break(world, l):
    whole(world, shown_texts(world))
    m = holding(world, l)
    assert "\n" + line(m, l) + "\n" in world["messages"][m] + "\n"


@then(parsers.parse("the mail client service does not return the line break {l}"))
def returns_not_break(world, l):
    whole(world, shown_texts(world))
    assert all(started(l) not in text for text in shown_texts(world))

"""The step bindings of features/notices.feature: a When runs the notices program with the command and options of
spec/adapters/cli.toml; a Then reads its exit, its output and what it kept: the subscriptions and notices, a file each,
and the participants' mailboxes that hold them. The world is notices_world's."""
from pytest_bdd import given, parsers, scenarios, then, when

from notices_world import kept, milestone, new_notices, owner, program, returned, store
from notices_world import nw  # noqa: F401  (the steps' fixture)

scenarios("notices.feature")


@given(parsers.parse("a participant {p}"))
def a_participant(nw, p):
    nw["participants"][p] = "participant-" + p


@given(parsers.parse("a milestone {m}"))
def a_milestone(nw, m):
    milestone(nw, m)


@given(parsers.parse("a mailbox {m}"))
def a_mailbox(nw, m):
    owner(nw, m)


@given(parsers.parse("a context {c}"))
def a_context(nw, c):
    pass


@given(parsers.parse("a key {k}"))
def a_key(nw, k):
    nw["keys"][k] = "key-" + k


@given(parsers.parse("a subscription {s}"))
def a_subscription(nw, s):
    nw["subscriptions"].setdefault(s, {})


@given(parsers.parse("a notice {n}"))
def a_notice(nw, n):
    nw["notices"].setdefault(n, {})


@given(parsers.parse("the participant {p} has the mailbox {m}"))
def has_mailbox_already(nw, p, m):
    nw["mailboxes"][m] = nw["participants"][p]


@given(parsers.parse("the subscription {s} is to the milestone {m}"))
def is_to_already(nw, s, m):
    nw["subscriptions"].setdefault(s, {})["milestone"] = milestone(nw, m)


@given(parsers.parse("the mailbox {m} holds the subscription {s}"))
def holds_subscription_already(nw, m, s):
    nw["subscriptions"].setdefault(s, {})["mailbox"] = m


@given(parsers.parse("the mailbox {m} holds no subscription"))
def holds_no_subscription(nw, m):
    nw["unsubscribed"].add(m)


@given(parsers.parse("the mailbox {m} holds the notice {n}"))
def holds_notice_already(nw, m, n):
    nw["notices"].setdefault(n, {})["mailbox"] = m


@given(parsers.parse("the notice {n} has the key {k}"))
def has_key_already(nw, n, k):
    nw["notices"].setdefault(n, {})["key"] = nw["keys"][k]


@when(parsers.parse("the participant {p} subscribes to the milestone {m}"))
def subscribes(nw, p, m):
    kept(nw)
    program(nw, "subscribe", "--participant", nw["participants"][p], "--milestone", milestone(nw, m))


@when(parsers.re(r"the context (?P<c>\S+) announces the milestone (?P<m>\S+)$"))
def announces(nw, c, m):
    kept(nw)
    program(nw, "announce", "--milestone", milestone(nw, m))


@when(parsers.re(r"the context (?P<c>\S+) announces the milestone (?P<m>\S+) with the key (?P<k>\S+)$"))
def announces_with_key(nw, c, m, k):
    kept(nw)
    program(nw, "announce", "--milestone", milestone(nw, m), "--key", nw["keys"][k])


@then(parsers.parse("the participant {p} has the mailbox {m}"))
def has_mailbox(nw, p, m):
    nw["mailboxes"][m] = nw["participants"][p]
    assert store().boxes().mailbox(nw["dir"], nw["participants"][p]).is_dir()


@then(parsers.parse("the notices service keeps the subscription {s}"))
def keeps_subscription(nw, s):
    made = list(returned(nw))
    assert len(made) == 1, made
    assert store().subscription(nw["dir"], made[0])
    nw["ids"][s] = made[0]


@then(parsers.parse("the mailbox {m} holds the subscription {s}"))
def holds_subscription(nw, m, s):
    assert store().subscriptions(nw["dir"], nw["mailboxes"][m]) == [nw["ids"][s]]


@then(parsers.parse("the subscription {s} is to the milestone {m}"))
def is_to(nw, s, m):
    assert store().subscription(nw["dir"], nw["ids"][s])["milestone"] == milestone(nw, m)
    assert returned(nw)[nw["ids"][s]]["milestone"] == milestone(nw, m)


@then(parsers.parse("the notices service returns the subscription {s}"))
def returns_subscription(nw, s):
    assert nw["ids"][s] in returned(nw)


@then(parsers.parse("the notices service keeps the notice {n}"))
def keeps_notice(nw, n):
    made = new_notices(nw)
    assert len(made) == 1, made
    nw["ids"][n] = made[0]


@then(parsers.parse("the notices service does not keep the notice {n}"))
def keeps_no_notice(nw, n):
    assert nw["run"].returncode == 0, nw["run"].stderr
    assert not new_notices(nw)
    assert not returned(nw)


@then(parsers.parse("the mailbox {m} holds the notice {n}"))
def holds_notice(nw, m, n):
    assert store().held(nw["dir"], nw["mailboxes"][m]) == [nw["ids"][n]]
    assert store().notice(nw["dir"], nw["ids"][n])["participant"] == nw["mailboxes"][m]


@then(parsers.parse("the notice {n} is for the milestone {m}"))
def is_for(nw, n, m):
    assert store().notice(nw["dir"], nw["ids"][n])["milestone"] == milestone(nw, m)
    assert returned(nw)[nw["ids"][n]]["milestone"] == milestone(nw, m)


@then(parsers.parse("the notice {n} has the key {k}"))
def has_key(nw, n, k):
    assert store().notice(nw["dir"], nw["ids"][n])["key"] == nw["keys"][k]
    assert returned(nw)[nw["ids"][n]]["key"] == nw["keys"][k]


@then(parsers.parse("the notices service returns the notice {n}"))
def returns_notice(nw, n):
    assert list(returned(nw)) == [nw["ids"][n]]

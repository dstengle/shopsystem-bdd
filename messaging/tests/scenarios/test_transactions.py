"""The step bindings of features/transactions.feature: a When runs the transactions program with the command and
options of spec/adapters/cli.toml, or drives the mail client with Textual's pilot; a Then reads its exit, its output and what
it kept: the transactions, a folder each, their conversations, a folder a conversation and a file a message, and the
recipients' mailboxes. The world is transactions_world's."""
from pytest_bdd import given, parsers, scenarios, then, when

from transactions_world import boxes, fields, kept, new_messages, program, shown, store, transaction  # noqa: F401
from transactions_world import OTHER, tw  # noqa: F401  (tw: the steps' fixture)

scenarios("transactions.feature")


@given(parsers.parse("a context {c}"))
def a_context(tw, c):
    tw.setdefault("contexts", []).append(c)


@given(parsers.parse("a work {w}"))
def a_work(tw, w):
    tw["works"][w] = "work-" + w


@given(parsers.parse("a recipient {r}"))
def a_recipient(tw, r):
    tw["recipients"][r] = "recipient-" + r


@given(parsers.parse("a key {k}"))
def a_key(tw, k):
    tw["keys"][k] = "key-" + k


@given(parsers.parse("a message {m}"))
def a_message(tw, m):
    tw["messages"][m] = "The text of " + m


@given(parsers.re(r"a transaction (?P<t>\S+)$"))
def a_transaction(tw, t):
    transaction(tw, t)


@given(parsers.parse("a conversation {c}"))
def a_conversation(tw, c):
    tw["conversations"][c] = None


@given(parsers.parse("a mail client {m}"))
def a_mail_client(tw, m):
    pass


@given(parsers.parse("a transaction message {m}"))
def a_transaction_message(tw, m):
    pass


@given(parsers.parse("the transaction {t} has the key {k}"))
def has_key_already(tw, t, k):
    transaction(tw, t)["key"] = tw["keys"][k]


@given(parsers.parse("the transaction {t} has the recipient {r}"))
def has_recipient_already(tw, t, r):
    transaction(tw, t)["recipient"] = tw["recipients"][r]


@given(parsers.parse("the transaction {t} has the conversation {c}"))
def has_conversation_already(tw, t, c):
    tw["conversations"][c] = t


@given(parsers.parse("the state of the transaction {t} is `{state}`"))
def state_already(tw, t, state):
    transaction(tw, t)["state"] = state


@given(parsers.parse("the state of the transaction {t} is not `{state}`"))
def state_not_already(tw, t, state):
    given = transaction(tw, t)
    if given.get("state") in (None, state):     # a state an earlier "is not" Given chose stands while it is not this one
        given["state"] = OTHER[state]


@given(parsers.parse("the transaction {t} serves the work {w}"))
def serves_already(tw, t, w):
    transaction(tw, t)["work"] = tw["works"][w]


@given(parsers.parse("the transaction {t} does not serve the work {w}"))
def serves_not_already(tw, t, w):
    transaction(tw, t)["work"] = "work-of-" + t


@given(parsers.parse("the transaction {t} holds the transaction message {m}"))
def holds_already(tw, t, m):
    tw["held"].setdefault(t, []).append(m)


@given(parsers.parse("the transaction {t} does not hold the transaction message {m}"))
def holds_not_already(tw, t, m):
    other = "another-than-" + t
    transaction(tw, other)
    tw["held"][other] = ["the opening of " + other, m]


@when(parsers.parse("the context {c} opens a transaction for the work {w} with the recipient {r}"))
def open_with_recipient(tw, c, w, r):
    kept(tw)
    program(tw,"open", "--work", tw["works"][w], "--recipient", tw["recipients"][r])


@when(parsers.parse("the context {c} opens a transaction for the work {w} with the recipient {r} and the key {k}"))
def open_with_key(tw, c, w, r, k):
    kept(tw)
    program(tw,"open", "--work", tw["works"][w], "--recipient", tw["recipients"][r],
            "--key", tw["keys"][k])


@when(parsers.parse("the context {c} opens a transaction for the work {w} without a recipient"))
def open_without_recipient(tw, c, w):
    kept(tw)
    program(tw,"open", "--work", tw["works"][w])


@when(parsers.re(r"the (?:recipient|context) (?P<a>\S+) (?P<verb>accepts|withdraws|delivers) the transaction (?P<t>\S+)$"))
def step_without_message(tw, a, verb, t):
    kept(tw)
    name = {"accepts": "accept", "withdraws": "withdraw", "delivers": "deliver"}[verb]
    args = ["--message", "A delivery by " + a] if name == "deliver" else []
    program(tw,name, "--transaction", tw["ids"][t], *args)


@when(parsers.re(r"the (?:recipient|context) (?P<r>\S+) (?P<verb>counters|delivers) the transaction (?P<t>\S+) "
                 r"with the message (?P<m>\S+)$"))
def step_with_message(tw, r, verb, t, m):
    kept(tw)
    name = {"counters": "counter", "delivers": "deliver"}[verb]
    program(tw,name, "--transaction", tw["ids"][t], "--message", tw["messages"][m])


@when(parsers.parse("the context {c} cancels the work {w}"))
def cancel(tw, c, w):
    kept(tw)
    program(tw,"cancel", "--work", tw["works"][w])


@when(parsers.parse("the context {c} lists the transactions of the work {w}"))
def list_transactions(tw, c, w):
    kept(tw)
    program(tw,"list", "--work", tw["works"][w])


@when(parsers.parse("the person opens the conversation {c} in the mail client {m}"))
def open_in_mail_client(tw, c, m):
    kept(tw)
    shown(tw, c)


def returned(tw):
    """The (id, state, the rest) of each transaction the request returned, a line each."""
    run = tw["run"]
    assert run.returncode == 0, run.stderr
    return {line.split()[0]: line.split(None, 2)[1:] for line in run.stdout.splitlines() if line.strip()}


@then(parsers.parse("the recipient {r} has the mailbox {m}"))
def has_mailbox(tw, r, m):
    tw["mailboxes"][m] = tw["recipients"][r]
    assert boxes().mailbox(tw["dir"], tw["recipients"][r]).is_dir()


@then(parsers.re(r"the transactions service keeps the transaction (?P<t>\S+)$"))
def keeps_transaction(tw, t):
    made = [n for n in store().ids(tw["dir"]) if n not in tw["before"]["transactions"]]
    assert len(made) == 1, made
    assert list(returned(tw)) == made
    tw["ids"][t] = made[0]


@then("the transactions service does not keep a transaction")
def keeps_no_transaction(tw):
    assert store().ids(tw["dir"]) == tw["before"]["transactions"]
    assert not new_messages(tw)


@then(parsers.parse("the mailbox {m} holds the transaction {t}"))
def mailbox_holds(tw, m, t):
    assert store().held(tw["dir"], tw["mailboxes"][m]) == [tw["ids"][t]]
    assert boxes().held(tw["dir"], tw["mailboxes"][m]) == [fields(tw, t)["conversation"]]


@then(parsers.parse("the transactions service keeps the transaction message {m}"))
def keeps_transaction_message(tw, m):
    assert tw["run"].returncode == 0, tw["run"].stderr
    made = new_messages(tw)
    assert len(made) == 1, made
    tw["tmessages"][m] = made[0]


@then(parsers.parse("the transaction {t} holds the transaction message {m}"))
def holds(tw, t, m):
    assert tw["tmessages"][m][0] == fields(tw, t)["conversation"]


@then(parsers.parse("the transactions service sets the type of the transaction message {m} to `{kind}`"))
def sets_type(tw, m, kind):
    assert tw["tmessages"][m][1] == kind


@then(parsers.parse("the transactions service sets the state of the transaction {t} to `{state}`"))
def sets_state(tw, t, state):
    assert tw["run"].returncode == 0, tw["run"].stderr
    assert fields(tw, t)["state"] == state
    assert returned(tw)[tw["ids"][t]][0] == state


@then(parsers.parse("the transaction {t} serves the work {w}"))
def serves(tw, t, w):
    assert fields(tw, t)["work"] == tw["works"][w]
    assert "work=%s" % tw["works"][w] in returned(tw)[tw["ids"][t]][1].split()


@then(parsers.parse("the transaction {t} has the key {k}"))
def has_key(tw, t, k):
    assert fields(tw, t)["key"] == tw["keys"][k]
    assert "key=%s" % tw["keys"][k] in returned(tw)[tw["ids"][t]][1].split()


@then(parsers.re(r"the transactions service returns the transaction (?P<t>\S+)$"))
def returns_transaction(tw, t):
    assert tw["ids"][t] in returned(tw)


@then(parsers.re(r"the transactions service does not return the transaction (?P<t>\S+)$"))
def returns_not_transaction(tw, t):
    assert tw["ids"][t] not in returned(tw)


@then(parsers.parse("the transactions service returns the state of the transaction {t}"))
def returns_state(tw, t):
    assert returned(tw)[tw["ids"][t]][0] == fields(tw, t)["state"]


@then("the transactions service refuses this request")
def refuses(tw):
    assert tw["run"].returncode == 1
    assert not tw["run"].stdout
    assert not new_messages(tw)
    assert store().ids(tw["dir"]) == tw["before"]["transactions"]


@then("the transactions service names the recipient")
def names_recipient(tw):
    assert "--recipient" in tw["run"].stderr


@then(parsers.parse("the transactions service names the transaction {t}"))
def names_transaction(tw, t):
    assert "transaction %s " % tw["ids"][t] in tw["run"].stderr


@then(parsers.parse("the mail client service returns the transaction message {m}"))
def mail_client_returns(tw, m):
    assert tuple(tw["tmessages"][m][1:]) in tw["screen"]["messages"]


@then(parsers.parse("the mail client service does not return the transaction message {m}"))
def mail_client_returns_not(tw, m):
    assert tw["tmessages"][m][2] not in [text for _, text in tw["screen"]["messages"]]


@then(parsers.parse("the mail client service returns the state of the transaction {t}"))
def mail_client_returns_state(tw, t):
    assert tw["screen"]["state"] == "Transaction %s: %s" % (tw["ids"][t], fields(tw, t)["state"])

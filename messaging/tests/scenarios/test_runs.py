"""The step bindings of features/runs.feature: the runs service (scripts/runs.py) is asked in-process, as the watcher
asks it, the stand-in agent in place of a model, and the mail client is driven with Textual's pilot; a Then reads what
the service returned and what it kept: the runs, their logs and effects, the mailboxes and the conversations, a folder
a conversation and a file a message. The world is runs_world's; the steps on what a started run returns and what a
conversation never holds are runs_steps'."""
from pytest_bdd import given, parsers, scenarios, then, when

import runs_answer_steps
import runs_handoff_steps
import runs_shop_file_steps
import runs_steps
from mail_client_world import drive, kept, store, world, written  # noqa: F401  (world: the steps' fixture)
from runs_world import asked, kept_participants, kept_runs, mailboxes, runs, rw, text_of  # noqa: F401  (rw: fixture)
from runs_world import BUDGET, LONG, dead_host, handoff

scenarios("runs.feature")
for steps in (runs_steps, runs_handoff_steps, runs_answer_steps, runs_shop_file_steps):
    globals().update({name: step for name, step in vars(steps).items() if name.startswith("pytestbdd_")})


@given(parsers.parse("a conversation {c}"))
def a_conversation(rw, c):
    rw["conversations"].append(c)


@given(parsers.parse("a message {m}"))
def a_message(rw, m):
    text_of(rw, m)


@given(parsers.parse("a participant {p}"))
def a_participant(rw, p):
    rw["participants"][p] = "participant-" + p


@given(parsers.parse("the conversation {c} is with the participant {p}"))
def is_with(rw, c, p):
    rw["with"].setdefault(c, []).append(rw["participants"][p])


@given(parsers.parse("a mail client {m}"))
def a_mail_client(rw, m):
    pass


@given(parsers.parse("the mail client {m} shows the conversation {c}"))
def shows(rw, m, c):
    rw["shows"] = c


@given(parsers.parse("no answer follows the message {m}"))
def no_answer(rw, m):
    rw["unanswered"] = m


@given(parsers.parse("the conversation {c} holds the message {m}"))
def holds_message(rw, c, m):
    rw["held"].append((c, m))


@given(parsers.re(r"a run (?P<r>\w+)"))
def a_run(rw, r):
    rw["runs"][r] = None


@given(parsers.parse("the run {r} is on the conversation {c}"))
def run_on(rw, r, c):
    rw["on"][r] = c


@given(parsers.parse("the status of the run {r} is `{value}`"))
def run_status(rw, r, value):
    if value == "lost":
        rw["lost"].add(r)


@given(parsers.re(r"a node (?P<n>\w+)"))
def a_node(rw, n):
    pass


@given(parsers.parse("the run {r} has the node {n}"))
def run_has_node(rw, r, n):
    rw["has"][r] = n


@given(parsers.parse("a branch {b}"))
def a_branch(rw, b):
    rw["branches"][b] = "work/" + b


@given(parsers.parse("the conversation {c} has the branch {b}"))
def has_branch(rw, c, b):
    rw["branch_of"] = (c, b)


@given(parsers.parse("an effect {e}"))
def an_effect(rw, e):
    rw["effects"][e] = None


@given(parsers.parse("the run {r} has the effect {e}"))
def has_effect(rw, r, e):
    rw["effects"][e] = r


@given(parsers.parse("the run {r} does not have the effect {e}"))
def has_not_effect(rw, r, e):
    assert rw["effects"][e] != r


@when(parsers.parse("the person writes the message {m} in the mail client {n}"))
def write_in_mail_client(rw, m, n):
    rw["wrote"] = m
    kept(rw)
    kept_participants(rw)
    drive(rw, *written(rw, rw["shows"], m))


@when(parsers.parse("the watcher starts a run on the conversation {c}"))
def watcher_starts(rw, c):
    if rw["shop"]:
        runs_steps.keep_shop(rw)
    kept_runs(rw)
    asked(rw, c)


@when(parsers.parse("the node {n} answers the message {m} in the conversation {c}"))
def node_answers(rw, n, m, c):
    rw["held"].append((c, m))
    kept_runs(rw)
    r = next(iter(rw["runs"]))
    rw["runs"][r] = runs().start(rw["dir"], rw["ids"][c]).run
    rw["answered"] = runs().answer(rw["runs"][r], node=n)


@then(parsers.parse("the participant {p} has the mailbox {b}"))
def has_mailbox(rw, p, b):
    box = mailboxes().mailbox(rw["dir"], rw["participants"][p])
    assert box.is_dir()
    rw["named"][b] = rw["participants"][p]


@then(parsers.parse("the mailbox {b} holds the conversation {c}"))
def mailbox_holds(rw, b, c):
    assert rw["ids"][c] in mailboxes().held(rw["dir"], rw["named"][b])


@then(parsers.parse("the mail client service keeps the conversation {c}"))
def mail_client_keeps(rw, c):
    assert ("person", rw["messages"][rw["wrote"]]) in store().messages(rw["dir"], rw["ids"][c])


@then(parsers.parse("the mail client service notifies the participant {p} of the message {m}"))
def notifies(rw, p, m):
    kept_texts = store().messages(rw["dir"], rw["ids"][rw["shows"]])
    notices = mailboxes().notices(rw["dir"], rw["participants"][p])
    noticed = [kept_texts[number - 1] for conversation, number in notices if conversation == rw["ids"][rw["shows"]]]
    assert ("person", rw["messages"][m]) in noticed


@then(parsers.parse("the runs service keeps the run {r}"))
def keeps_run(rw, r):
    assert rw["refused"] is None, rw["refused"]
    assert runs().status(rw["started"].run) in ("running", "lost")
    rw["runs"][r] = rw["started"].run


@then(parsers.parse("the run {r} is on the conversation {c}"))
def is_on(rw, r, c):
    assert runs().on(rw["runs"][r]) == (rw["dir"], rw["ids"][c])


@then(parsers.parse("the runs service sets the status of the run {r} to `{value}`"))
def sets_status(rw, r, value):
    assert runs().status(rw["runs"][r]) == value


@then("the runs service refuses this request")
def refuses(rw):
    assert rw["refused"] is not None


@then(parsers.parse("the runs service names the run {r}"))
def names_run(rw, r):
    assert rw["refused"].run == rw["runs"][r]
    assert str(rw["runs"][r]) in str(rw["refused"])


@then(parsers.parse("the run {r} has the log {l}"))
def has_log(rw, r, l):
    assert runs().log_file(rw["runs"][r]).is_file()
    rw["named"][l] = rw["runs"][r]


@then(parsers.parse("the runs service keeps the node response {n}"))
def keeps_node_response(rw, n):
    rw["named"][n] = rw["answered"]
    assert rw["answered"]["response"].startswith("Stand-in answer to: ")


@then(parsers.parse("the log {l} holds the node response {n}"))
def log_holds(rw, l, n):
    assert rw["named"][n] in runs().responses(rw["named"][l])


def handoff_of(rw, h, first=None):
    """The handoff h of its conversation, kept past its budget: `first` its first message, the latest turns the Givens
    name its last messages, the key outcomes they name its key outcomes. A conversation has one first message, so each
    first message named is the first of a conversation of its own."""
    c = store().start(rw["dir"], "Subject of " + rw["handoffs"][h])[0]
    turns = [("person" if n % 2 == 0 else "agent", ("Turn %02d: " % n).ljust(400, "w")) for n in range(LONG)]
    head = [("person", text_of(rw, first))] if first else []
    tail = [("person" if n % 2 == 0 else "agent", text_of(rw, t)) for n, t in enumerate(rw.get("latest", []))]
    for author, text in head + turns + tail:
        store().add(rw["dir"], c, author, text)
    handoff().set_budget(rw["dir"], c, BUDGET)
    for k in rw.get("outcomes", []):
        handoff().add_outcome(rw["dir"], c, text_of(rw, k))
    found = handoff().of(rw["dir"], c)
    assert found.references, "the conversation is no longer than its budget"
    return found


@given(parsers.re(r"an? (?:first message|latest turn|key outcome|turn) (?P<m>\w+)"))
def a_part(rw, m):
    text_of(rw, m)


@given(parsers.re(r"the conversation \w+ (?:has the|holds the) (?P<kind>first message|latest turn|key outcome|turn) "
                  r"(?P<m>\w+)"))
def has_part(rw, kind, m):
    rw.setdefault({"first message": "firsts", "latest turn": "latest", "key outcome": "outcomes"}.get(kind, "turns"),
                  []).append(m)


@given(parsers.parse("the status of the turn {t} is `interrupted`"))
def interrupted(rw, t):
    rw.setdefault("interrupted", []).append(t)


def interrupted_handoff(rw):
    """The handoff a run started on the conversation returns, a person's message each turn the Givens name, a run lost
    on each interrupted one after marking its partial work; its checkpoints kept by the run of each turn, by name."""
    if "partials" not in rw:
        c = store().start(rw["dir"], "Subject of the interrupted turns")[0]
        rw["partials"] = {}
        for t in rw["turns"]:
            store().add(rw["dir"], c, "person", text_of(rw, t))
            run = runs().start(rw["dir"], c, host=dead_host() if t in rw.get("interrupted", []) else None).run
            rw["partials"][t] = runs().checkpoint(run, work="The partial work of " + t)
            if t not in rw.get("interrupted", []):
                runs().finish(run)
        rw["started"] = runs().start(rw["dir"], c)
    return rw["started"].handoff


@then(parsers.parse("the turn {t} has the partial work {p}"))
def has_partial(rw, t, p):
    interrupted_handoff(rw)
    rw["named"][p] = rw["partials"][t].work
    assert rw["named"][p] == "The partial work of " + t and rw["partials"][t].message == rw["turns"].index(t) + 1


@then(parsers.parse("the handoff {h} holds the partial work {p}"))
def holds_partial(rw, h, p):
    assert rw["named"][p] in interrupted_handoff(rw).partial


@then(parsers.parse("the handoff {h} holds the first message {f}"))
def holds_first(rw, h, f):
    found = handoff_of(rw, h, first=f)
    assert (found.first.author, found.first.text) == ("person", rw["messages"][f])


@then(parsers.parse("the handoff {h} holds the latest turn {t}"))
def holds_latest(rw, h, t):
    found = rw["named"].get(h) or rw["named"].setdefault(h, handoff_of(rw, h))
    assert rw["messages"][t] in [turn.text for turn in found.turns]


@then(parsers.parse("the handoff {h} holds the key outcome {k}"))
def holds_outcome(rw, h, k):
    found = rw["named"].get(h) or rw["named"].setdefault(h, handoff_of(rw, h))
    assert rw["messages"][k] in found.outcomes

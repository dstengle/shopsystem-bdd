"""The step bindings of features/shop-agent.feature: the runs service (scripts/runs.py) is asked in-process to answer
the last message of a conversation with the shop, as a run started on it does, the stand-in agent in place of Claude
Code; a Then reads the agent run the shop agent (scripts/shop_agent.py) kept, where the agent program ran, what it was
given and the answer kept in the conversation. The world is runs_world's, the shop's repository runs_steps'."""
import dataclasses
from pathlib import Path

from pytest_bdd import given, parsers, scenarios, then, when

from mail_client_world import store, world  # noqa: F401  (world: the steps' fixture)
from runs_steps import keep_shop
from runs_world import kept_runs, mailboxes, runs, rw, text_of  # noqa: F401  (rw: the steps' fixture)

scenarios("shop-agent.feature")


def shop_agent():
    import shop_agent as port
    return port


@given(parsers.parse("a conversation {c}"))
def a_conversation(rw, c):
    rw["conversations"].append(c)


@given(parsers.parse("the conversation {c} is with the shop"))
def with_the_shop(rw, c):
    rw["with"].setdefault(c, []).append("shop")
    rw["shop"]["is"] = True


@given(parsers.parse("a last message {m}"))
def a_last_message(rw, m):
    text_of(rw, m)


@given(parsers.parse("the conversation {c} has the last message {m}"))
def has_last_message(rw, c, m):
    """The conversation opens with a first message of its own, so the handoff holds more than the last message."""
    rw["messages"]["first of " + c] = "The first message of " + c
    rw["held"] += [(c, "first of " + c), (c, m)]


@given(parsers.parse("a handoff {h}"))
def a_handoff(rw, h):
    pass


@given(parsers.parse("an agent run {a}"))
def an_agent_run(rw, a):
    pass


@when(parsers.parse("the runs service answers the last message {m} through the shop agent"))
def answers_through_shop_agent(rw, m, monkeypatch):
    keep_shop(rw)
    kept_runs(rw)
    where = rw["dir"] / "where.txt"
    monkeypatch.setenv("STAND_IN_WHERE", str(where))
    c = next(c for c, held in rw["held"] if held == m)
    rw["started"] = runs().start(rw["dir"], rw["ids"][c])
    rw["where"] = where.read_text().strip() if where.is_file() else None     # no agent program ran


@then(parsers.parse("the shop has the repository {r}"))
def shop_repository(rw, r):
    assert mailboxes().repository(rw["dir"], "shop") == rw["shop"]["repository"]
    rw["named"][r] = rw["shop"]["repository"]


@then(parsers.parse("the conversation {c} has the handoff {h}"))
def has_handoff(rw, c, h):
    found = rw["started"].handoff
    assert found.conversation == rw["ids"][c]
    assert found.first.text == rw["messages"]["first of " + c]
    rw["named"][h] = found


@then(parsers.parse("the shop agent keeps the agent run {a}"))
def keeps_agent_run(rw, a):
    answered = rw["started"].answered
    assert answered is not None and "agent run" in answered, answered
    rw["named"][a] = Path(answered["agent run"])
    assert rw["named"][a].is_dir()


@then(parsers.parse("the repository {r} holds the agent run {a}"))
def repository_holds(rw, r, a):
    repository = rw["named"][r].resolve()
    assert repository in rw["named"][a].resolve().parents
    assert rw["where"] == str(repository), "the agent program ran in %s" % rw["where"]


@then(parsers.parse("the agent run {a} holds the handoff {h}"))
def holds_handoff(rw, a, h):
    assert shop_agent().handoff_of(rw["named"][a]) == dataclasses.asdict(rw["named"][h])


@then(parsers.parse("the agent run {a} holds the last message {m}"))
def holds_last_message(rw, a, m):
    assert shop_agent().message_of(rw["named"][a]) == rw["messages"][m]


@then(parsers.parse("the shop agent keeps the last message {m}"))
def keeps_last_message(rw, m):
    """The agent program was given the last message, last: the stand-in names the last line it read."""
    assert rw["started"].answered["response"].startswith("Stand-in answer to: %s (" % rw["messages"][m])


@then(parsers.parse("the shop agent returns the answer {a}"))
def returns_answer(rw, a):
    rw["named"][a] = rw["started"].answered["response"]
    assert rw["named"][a].startswith("Stand-in answer to: ")
    assert shop_agent().answer_of(Path(rw["started"].answered["agent run"])) == rw["named"][a]


@then(parsers.parse("the answer {a} follows the last message {m}"))
def follows(rw, a, m):
    c = next(c for c, held in rw["held"] if held == m)
    assert store().messages(rw["dir"], rw["ids"][c])[-2:] == [("person", rw["messages"][m]), ("agent", rw["named"][a])]

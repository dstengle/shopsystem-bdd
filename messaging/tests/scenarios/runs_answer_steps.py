"""The steps of features/runs.feature on the shop agent's answer kept in its conversation (test_runs.py binds them):
the runs service asked to answer the last message of a conversation with the shop through the shop agent, as a run
started on it does, the stand-in agent in place of Claude Code; a Then reads the answer the runs service returned and
the messages its conversation holds."""
from pytest_bdd import given, parsers, then, when

from mail_client_world import store
from runs_steps import keep_shop
from runs_world import kept_runs, runs, text_of


@given(parsers.parse("a last message {m}"))
def a_last_message(rw, m):
    text_of(rw, m)


@given(parsers.parse("the runs service answers the last message {m} through the shop agent"))
def asks_shop_agent(rw, m):
    rw.setdefault("asked", []).append(m)


@given(parsers.parse("the conversation {c} has the last message {m}"))
def has_last_message(rw, c, m):
    """The conversation opens with a first message of its own, so the answer follows the last message, not the
    first."""
    rw["messages"]["first of " + c] = "The first message of " + c
    rw["held"] += [(c, "first of " + c), (c, m)]


@when(parsers.parse("the shop agent completes the request to answer the last message {m} through the shop agent"))
def completes(rw, m):
    """The conversation holding the message asked of the shop agent is with the shop: a run started on it answers
    the message through the shop agent, which completes the request with its answer."""
    assert m in rw.get("asked", []), "the runs service was not asked to answer %s" % m
    c = next(c for c, held in rw["held"] if held == m)
    rw["with"].setdefault(c, []).append("shop")
    rw["shop"]["is"] = True
    keep_shop(rw)
    kept_runs(rw)
    rw["started"] = runs().start(rw["dir"], rw["ids"][c])


@then(parsers.parse("the runs service keeps the answer {a}"))
def keeps_answer(rw, a):
    answered = rw["started"].answered
    assert answered is not None and "agent run" in answered, answered
    rw["named"][a] = answered["response"]
    assert rw["named"][a].startswith("Stand-in answer to: "), rw["named"][a]


@then(parsers.parse("the conversation {c} holds the answer {a}"))
def holds_answer(rw, c, a):
    assert ("agent", rw["named"][a]) in store().messages(rw["dir"], rw["ids"][c])


@then(parsers.parse("the answer {a} follows the last message {m}"))
def follows(rw, a, m):
    c = next(c for c, held in rw["held"] if held == m)
    assert store().messages(rw["dir"], rw["ids"][c])[-2:] == [("person", rw["messages"][m]), ("agent", rw["named"][a])]

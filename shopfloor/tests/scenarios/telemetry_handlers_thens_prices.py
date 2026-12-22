"""The prices of a measured batch (measurement r35-r39, i1833), `local`s of work_queue_world's table that take only a
step of their own scenarios: the model names the Givens give a price and the one the batch ran on, or how far its agent
cost is from its node cost, as telemetry_prices_world writes them, and the Thens reading the measurement `measure batch`
kept, its figures and its text: the cost at the Given block's price, the model name said to be unpriced, and the cost
difference with both costs, or none."""
import json
import re
import sys

import pytest
from vocab import handler

W = sys.modules["shop_work_queue_world"]
P = sys.modules["shop_telemetry_prices_world"]
requested = sys.modules["vocab"].vocab4.requested
OWN = {"r35", "r36", "r37", "r38", "r39"}
OVER, WITHIN = 6, 4          # percent apart, on either side of the cost tolerance the lines give, 5


def mine(step):
    found = requested.scenario(step.request.node)
    return found is not None and requested.capability(step.request.node) == "measurement" and bool(
        OWN & set(found.tags))


def local(template):
    """`W.local`, the handler taking only a step of a scenario of its own that it reads."""
    def mark(fn):
        W.local(template)(lambda step: fn(step) if mine(step) else False)
        return fn
    return mark


def figures(step):
    done = step.context["world"]
    assert done.code == 0, done.err
    return done.figures()


def kind_of(np):
    return re.sub(r"^(the|an?|no) ", "", np).rsplit(" ", 1)[0]


def given_block(step):
    """`the model name `claude-opus-5-6` holds:` its price, `the dated id `...` holds:` none."""
    if not mine(step):
        return False
    P.world(step)["names"][step.kind] = step.text.split("`")[1]
    P.world(step)["prices"][step.kind] = json.loads(step.docstring)
    return None


W.local("GivenCodeText")(lambda step: given_block(step) if step.kind in P.MODELS else False)
for _kind in P.MODELS:
    handler("GivenCodeText", _kind)(given_block)     # the key `features vocab --check` reads


@local("GivenK")
def introduced(step):
    """`a price p1`, `a model name m1`, `a cost difference c1`: made by the When; a batch is the batches world's."""
    if step.kind not in (*P.MODELS, "price", "cost difference", "agent cost", "node cost"):
        return False
    P.world(step)
    return None


@local("GivenDoes")
@local("GivenDoesNot")
def linked(step):
    """`the batch b1 has the dated id d1`: its implementer ran on it; `the cost difference c1 exceeds `5``, or does
    not: how far apart the costs are; what a model name or the batch has besides, the blocks and the When give."""
    if step.term == "exceed":
        assert "`5`" in step.text, step.text
        P.world(step)["percent"] = OVER if step.template == "GivenDoes" else WITHIN
    elif step.text.startswith("the batch ") and kind_of(step.nps[-1]) in P.MODELS:
        P.world(step)["has"] = kind_of(step.nps[-1])


def implementer(step):
    """The measurement's entry of the implementer's session."""
    [found] = [s for s in figures(step)["sessions"] if s["agent"] == P.AGENT]
    assert found["requests"] == P.REQUESTS, (step.text, found)
    return found


@handler("ThenDoes", "at")
def at(step):
    """`the cost c1 is at the price p1`."""
    assert mine(step) and [kind_of(np) for np in (step.subject, *step.nps)] == ["cost", "price"], step.text
    at_price(step)


def at_price(step):
    want = P.cost_at(P.world(step)["prices"]["model name"])
    assert implementer(step)["cost"] == want, (step.text, want, implementer(step))
    assert figures(step)["cost_by_role"]["implementing"]["cost"] == want, step.text
    assert figures(step)["unpriced"] == {}, (step.text, figures(step)["unpriced"])


def is_unpriced(step):
    """The further version is among the unpriced names, in the figures and in the text, and has no cost, though the
    model name it is a version of has its price."""
    import measure_cost
    names, price = P.world(step)["names"], P.world(step)["prices"]["model name"]
    assert measure_cost.PRICES[names["model name"]] == tuple(price[k] for k in measure_cost.FIELDS), step.text
    version = names["further version"]
    assert figures(step)["unpriced"] == {version: P.REQUESTS}, (step.text, figures(step)["unpriced"])
    assert implementer(step)["cost"] is None, (step.text, implementer(step))
    assert "%s %d requests" % (version, P.REQUESTS) in step.context["world"].record().read_text(), step.text


@handler("ThenK_A", "model name")
def pricing(step):
    """`the pricing of the further version f1 is `unpriced``, whose kind is that of the model name it is a kind of."""
    assert mine(step) and step.text.startswith("the pricing of the further version "), step.text
    assert step.values[0].strip("`") == "unpriced", step.text
    is_unpriced(step)


def difference(step, kind):
    """The cost difference, or one of its two costs, in the figures and in the text."""
    said, kept = figures(step)["cost_difference"], P.world(step)
    assert said is not None, step.text
    want = {"cost difference": kept["percent"], "agent cost": kept["agent cost"],
            "node cost": kept["node cost"]}[kind]
    key = {"cost difference": "percent", "agent cost": "agent_cost", "node cost": "node_cost"}[kind]
    assert said[key] == pytest.approx(want, abs=1e-6), (step.text, want, said)
    [line] = [x for x in step.context["world"].record().read_text().splitlines() if x.startswith("cost difference: ")]
    assert str(said[key]) in line, (step.text, line)


@local("ThenPrints")
@local("ThenDoes")
def returned(step):
    """`the measurement service returns the cost c1`, `... returns the further version f1`, `... returns the cost
    difference c1`, `the agent cost a1`, `the node cost n1`; `... keeps the measurement m1`, `the batch b1 has the
    measurement m1`: the record of the scenario's batch."""
    if step.term == "at":
        return False        # the registry's, `at`
    kind = kind_of(step.nps[0]) if step.nps else None
    if kind == "measurement":
        batch = figures(step)["batch"]
        assert step.context["world"].written() == [step.context["world"].record().name], step.text
        assert step.context["world"].record().name.endswith("-%s.md" % batch), (step.text, batch)
    elif kind == "cost":
        at_price(step)
    elif kind == "further version":
        is_unpriced(step)
    elif kind in ("cost difference", "agent cost", "node cost"):
        difference(step, kind)
    else:
        return False
    return None


@local("ThenPrintsNot")
def not_returned(step):
    """`the measurement service does not return the cost difference c1`: the costs were compared and none is said."""
    if kind_of(step.nps[0]) != "cost difference":
        return False
    found = figures(step)
    assert "cost_difference" in found and found["cost_difference"] is None, (step.text, found.get("cost_difference"))
    assert found["batch_driver"] == "graph runner", step.text
    assert "cost difference: " not in step.context["world"].record().read_text(), step.text
    return None

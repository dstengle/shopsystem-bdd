"""The readiness bar leaves an operation's graph node binding to the batch (items r253, i1713, i1898): a violation
of `v_graph_unbound` in the specification with the item's lines laid in, or of a node binding of an operation the item
retires, keeps no item from ready, which the batch's finish check refuses (batches r526); a violation of another rule,
or of the binding of an operation the item does not retire, is still named by its rule and violation detail."""

import model_check
import model_facts
import readiness_bar
import readiness_named
from backlog_section import Blocks

CLAIM = "spec/adapters/graph.toml:1: node queue.claim"
DROP = "spec/adapters/graph.toml:5: node queue.drop"


class _Model:
    facts = ()

    def __init__(self, copy):
        self.copy = copy

    def read(self):
        return self


def test_an_unbound_graph_node_is_left_to_the_batch(monkeypatch):
    found = [("v_graph_unbound", ("agent.answer",)), ("v_aggregate_undeclared", ("note", "ledger"))]
    monkeypatch.setattr(model_facts, "Model", _Model)
    monkeypatch.setattr(model_check, "solve", lambda model: (found, {}))
    violations, _ = readiness_bar._violations("copy")
    assert violations == {("v_aggregate_undeclared", ("note", "ledger"))}


def test_the_bar_is_not_where_v_graph_unbound_is_implemented():
    assert "v_graph_unbound" in readiness_bar.SKIPPED_RULES


def test_the_node_binding_of_an_operation_the_item_retires_is_left_to_the_batch():
    new = {("v_graph_binding_no_operation", (CLAIM, "queue.claim")), ("v_graph_binding_unrequested", (CLAIM,))}
    assert readiness_named.reasons(Blocks([]), new, {}, []) == []


def test_the_unrequested_node_binding_of_an_operation_the_item_does_not_retire_is_named():
    new = {("v_graph_binding_no_operation", (CLAIM, "queue.claim")), ("v_graph_binding_unrequested", (CLAIM,)),
           ("v_graph_binding_unrequested", (DROP,)), ("v_aggregate_undeclared", ("note", "ledger"))}
    said = readiness_named.reasons(Blocks([]), new, {}, [])
    assert len(said) == 2 and "v_aggregate_undeclared" in said[0], said
    assert "v_graph_binding_unrequested" in said[1] and DROP in said[1], said


def test_the_bar_is_not_where_the_node_binding_rules_are_implemented():
    assert readiness_named.SKIPPED_RULES == {"v_graph_binding_no_operation", "v_graph_binding_unrequested"}

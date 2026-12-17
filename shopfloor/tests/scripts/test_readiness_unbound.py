"""The readiness bar leaves an operation's graph node binding to the batch (items r176, i1713): a violation of
`v_graph_unbound` in the specification with the item's lines laid in keeps no item from ready, which the batch's
finish check refuses (batches r505); a violation of another rule is still named by its rule and violation detail."""

import model_check
import model_facts
import readiness_bar


class _Model:
    facts = []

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

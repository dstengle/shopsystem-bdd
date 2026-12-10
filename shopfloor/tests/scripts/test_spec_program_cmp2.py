"""A comparison of two things' values in a While condition (i1275, decision 0189): spec_program's `refers` names the
model attribute of both things of `cmp2(x, T, op, y)`, so `unread` refuses it when no read binding supplies it, and
`orders` gives each one's value order. A program evaluates no condition since decision 0193 (i1383): the route
command decides every next request."""
import types

import pytest
import spec_lf_order
import spec_program
from plumbing.shop_refused import Refused
from spec_lf_core import Atom, Box, Ref

X, Y = Ref("x1", "note", "a note"), Ref("x2", "note", "another note")
SAID = Box("while", (X, Y), (Atom("cmp2", (X, "priority", "after", Y)),))


def test_a_comparison_of_two_things_values_refers_to_both_things_attribute():
    task = Ref("x3", "task", "a task")
    said = Box("while", (X, task), (Atom("cmp2", (X, "priority", "before", task)),))
    assert spec_program.refers(SAID, {}) == ["note.priority"]
    assert spec_program.refers(said, {}) == ["note.priority", "task.priority"]


def test_a_comparison_of_two_things_values_no_read_binding_supplies_is_refused():
    with pytest.raises(Refused) as refused:
        spec_program.unread({"r1": {"reads": spec_program.refers(SAID, {})}}, {"note": {"supplies": ["note.status"]}})
    assert refused.value.reason == spec_program.UNREAD and refused.value.names == ["note.priority"]
    spec_program.unread({"r1": {"reads": spec_program.refers(SAID, {})}}, {"note": {"supplies": ["note.priority"]}})


def test_a_comparison_of_two_things_values_has_its_attribute_s_value_order(monkeypatch):
    monkeypatch.setattr(spec_lf_order, "order", lambda t: t.order)
    entry = types.SimpleNamespace(term="priority", values=["`low`", "`high`"], order="as listed")
    vocab = types.SimpleNamespace(ancestors=lambda kind: [kind], attributes=[(entry, ["note"])])
    assert spec_program.orders([SAID], vocab) == {"note.priority": {"order": "as listed", "values": ["low", "high"]}}

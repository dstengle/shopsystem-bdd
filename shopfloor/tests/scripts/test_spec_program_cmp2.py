"""A comparison of two things' values in a While condition (i1275, decision 0189): spec_program's `refers` names the
model attribute of both things of `cmp2(x, T, op, y)`, so `unread` refuses it when no read binding supplies it, and
`orders` gives each one's value order; the runtime's `holds` evaluates it with `after`, `before` and `same` over two
read objects' values, as it does in a program's source."""
import importlib.util
import types

import pytest
import spec_lf_order
import spec_program
import spec_program_runtime as rt
import spec_program_source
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


def ref(name):
    return {"ref": name, "kind": "note", "value": None}


def holds(op, found, env=None):
    said = {"pred": "cmp2", "args": [ref("x1"), "priority", op, ref("x2")]}
    return rt.holds({"op": "while", "refs": [ref("x1"), ref("x2")], "body": [said], "scope": None, "count": None},
                    found, env)


def test_a_comparison_of_two_things_values_holds_in_its_order(monkeypatch):
    orders = {"note.priority": {"order": "as listed", "values": ["low", "medium", "high"]}}
    monkeypatch.setattr(rt, "PROGRAM", {"relations": {}, "orders": orders})
    two = {"note": [{"id": "n1", "priority": "low"}, {"id": "n2", "priority": "high"}]}
    one = {"note": [{"id": "n1", "priority": "medium"}]}
    assert holds("after", two) and holds("before", two)
    assert not holds("after", one) and not holds("before", one)
    low, high = two["note"]
    assert holds("after", two, {"x1": high, "x2": low}) and not holds("after", two, {"x1": low, "x2": high})
    assert holds("before", two, {"x1": low, "x2": high}) and not holds("before", two, {"x1": high, "x2": low})
    assert holds("same", one) and not holds("same", two, {"x1": low, "x2": high})
    assert holds("same", two, {"x1": high, "x2": {"id": "n3", "priority": "high"}})
    assert not holds("same", two, {"x1": {"id": "n4"}, "x2": high})


def test_a_comparison_of_two_things_values_holds_by_number(monkeypatch):
    orders = {"note.release": {"order": "by number", "values": []}}
    monkeypatch.setattr(rt, "PROGRAM", {"relations": {}, "orders": orders})
    found = {"note": [{"id": "n1", "release": "1.10.0"}]}
    said = {"pred": "cmp2", "args": [ref("x1"), "release", "after", ref("x2")]}
    later = {"op": "while", "refs": [ref("x1"), ref("x2")], "body": [said], "scope": None, "count": None}
    assert not rt.holds(later, found)
    found["note"].append({"id": "n2", "release": "1.9.0"})
    assert rt.holds(later, found)
    assert not rt.holds(later, found, {"x1": found["note"][1]})


def test_a_program_s_source_evaluates_a_comparison_of_two_things_values(tmp_path):
    program = {"entry": "a", "nodes": [], "transitions": [], "reads": {}, "relations": {},
               "orders": {"note.priority": {"order": "as listed", "values": ["low", "high"]}}}
    written = tmp_path / "program.py"
    written.write_text(spec_program_source.source(tmp_path, program))
    found_spec = importlib.util.spec_from_file_location("program", written)
    space = importlib.util.module_from_spec(found_spec)
    found_spec.loader.exec_module(space)
    said = {"pred": "cmp2", "args": [ref("x1"), "priority", "after", ref("x2")]}
    found = {"note": [{"id": "n1", "priority": "low"}, {"id": "n2", "priority": "high"}]}
    assert space.holds({"op": "while", "refs": [ref("x1"), ref("x2")], "body": [said], "scope": None,
                           "count": None}, found)

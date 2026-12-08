"""spec_program's conditions (graphs r34, r35, i1244): the model attributes a While box refers to, an attribute's
value compared among them, and the refusal naming one no read binding supplies."""
import pytest
import spec_program
from plumbing.shop_refused import Refused
from spec_lf_core import Atom, Box, Ref


def test_a_compared_attribute_is_one_the_box_refers_to():
    x = Ref("x1", "note", "a note")
    said = Box("while", (x,), (Atom("cmp", (x, "priority", "after", "`low`")),))
    assert spec_program.refers(said, {}) == ["note.priority"]
    with pytest.raises(Refused) as refused:
        spec_program.unread({"r1": {"reads": spec_program.refers(said, {})}}, {"note": {"supplies": ["note.status"]}})
    assert refused.value.names == ["note.priority"]


def test_a_time_clause_comparison_refers_to_no_attribute():
    x = Ref("x1", "note", "a note")
    said = Box("while", (x,), (Atom("cmp", (x, "after", "`the deadline`")),))
    assert spec_program.refers(said, {}) == []

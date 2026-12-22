"""surface_check: what a state said not to apply asks of the surface."""
import pytest
import surface_check
from domain_models import DomainModel
from surface_file import State, Surface

MODEL = DomainModel(frozenset({"note"}), frozenset({"note.status"}), frozenset({"notes.remove"}),
                    frozenset({"notes.remove"}))
UNSAID = "the operation `notes.remove` can be refused and no surface state `refused` concerns it"


@pytest.mark.parametrize("applies", [True, False])
def test_only_a_state_that_applies_asks_for_a_refused_state(applies):
    filled = State("filled", offers=("notes.remove",), applies=applies, reason="" if applies else "No note is kept.")
    surface = Surface("note-list", "notes", "Shows the notes.", (filled, State("empty")))
    assert (UNSAID in surface_check.faults(surface, MODEL)) == applies

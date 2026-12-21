"""channel_check: which states of a surface a page is held to, and every fault of a page given at once."""
import pytest
from channels_world import World
from drawings import Node


@pytest.fixture
def world(tmp_path):
    return World(tmp_path)


def test_only_the_states_of_the_kind_are_held(world):
    world.inside.clear()
    assert world.check("empty").returncode == 0
    assert world.check("filled").returncode == 1 and len(world.faults()) == 3


def test_each_state_of_the_kind_is_held(world):
    world.states += [{"kind": "refused", "concerns": "notes.remove", "shows": ["note"]},
                     {"kind": "refused", "concerns": "notes.list", "shows": ["note.status"]}]
    world.inside.clear()
    world.check("refused")
    assert len(world.faults()) == 2


def test_a_state_that_does_not_apply_is_not_held(world):
    world.states[0].update(applies=False, reason="There is always a note.")
    world.states.append({"kind": "filled", "shows": []})     # one of the kind that does apply
    world.inside.clear()
    assert world.check().returncode == 0


def test_a_state_the_surface_does_not_have_is_a_fault_beside_the_others(world):
    world.place_drawn = False
    world.check("refused")
    state, place = world.faults()
    assert state == "- the surface `note-list` in the place `list` has no state of the kind `refused`"
    assert "the place `list` is not drawn" in place


def test_a_state_said_not_to_apply_is_told_from_one_the_surface_does_not_have(world):
    world.states[1].update(applies=False, reason="There is always a note.")
    world.check("empty")
    assert world.faults() == ["- the surface `note-list` in the place `list` says its state of the kind `empty` does "
                              "not apply"]


def test_an_operation_offered_that_is_not_drawn_is_a_fault(world):
    del world.inside["notes.remove"]
    world.check()
    assert world.faults() == ["- the element `notes.remove` is not drawn in the place `list`: nothing of the role "
                              "`button` named `Remove`"]


def test_an_element_shown_and_offered_is_one_fault(world):
    world.states[0]["offers"].append("note")
    del world.inside["note"]
    world.check()
    assert len(world.faults()) == 1


def test_a_place_not_drawn_hides_no_element_the_channel_leaves_unsaid(world):
    world.place_drawn = False
    del world.said["note"]
    world.check()
    said, place = world.faults()
    assert "no role and name for the element `note`" in said and "the place `list` is not drawn" in place


def test_what_the_page_has_beside_is_no_fault(world):
    world.inside["more"] = Node("button", "Print")
    assert world.check().returncode == 0

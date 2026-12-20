"""spec_compose and spec_compose_slots where a line form says several things (i1751), beyond composition's scenarios and
over test_spec_compose's wider context: a list of things a response returns or names, each with its owner, several
parameters of one request, parameters it is made without, and each of those slots refused and listed with what it
accepts."""
import pytest
import spec_compose
from plumbing.shop_refused import Refused
from test_spec_compose import NO_ACT, REFUSES, SHOWN, composed, refused, root, wide  # noqa: F401
from test_spec_compose_slots import (
    listed,
    test_a_slot_is_listed_with_what_its_refusal_names,
)

ASKED = "When the person shows a roadmap %s, the epics service shall return %s."
PARAMETERS = ["draft", "heading", "note", "size"]


@pytest.mark.parametrize("slots, line", [
    ({"response_object": ["item"]}, SHOWN + "return an item."),
    ({"response_object": ["item", "roadmap", "note"]}, SHOWN + "return an item, the roadmap and a note."),
    ({"response_object": ["item", "note"], "response_owner": [None, "item"]},
     SHOWN + "return an item and the note of the item."),
    ({"response_object": ["item", "note"], "response_owner": "roadmap"},       # one owner is the first thing's
     SHOWN + "return the item of the roadmap and a note."),
    ({"second_verb": "keep", "second_object": ["note", "item"]}, SHOWN + "return an item and keep a note and the item."),
    ({**REFUSES, "refusal_object": ["roadmap", "item"], "refusal_owner": [None, "roadmap"]},
     ("If the person shows a roadmap, then the epics service shall refuse the request and name the roadmap, the item of "
      "the roadmap and the `no items` reason.")),
    ({**REFUSES, "missing_parameter": "heading", "refusal_object": ["heading", "roadmap"]},
     ("If the person shows a roadmap without a heading, then the epics service shall refuse the request and name the "
      "heading, the roadmap and the `no items` reason.")),
    ({**REFUSES, "missing_parameter": "note", "refusal_object": "note"},       # no thing the line names has a note
     ("If the person shows a roadmap without a note, then the epics service shall refuse the request and name a note "
      "and the `no items` reason.")),
    ({**REFUSES, "condition_thing": "item", "condition_value": "idea", "missing_parameter": "note",
      "refusal_object": "note"},                                               # the item's note
     ("While the status of an item is `idea`, if the person shows a roadmap without a note, then the epics service shall "
      "refuse the request and name the note and the `no items` reason.")),
    ({"parameter": "heading", "parameter_value": "x", "second_parameter": "size", "second_parameter_value": "wide",
      "third_parameter": "note", "third_parameter_value": "note", "third_parameter_owner": "item",
      "fourth_parameter": "draft"},
     ASKED % ("with the heading `x` and the size `wide` and the note of an item and the draft", "the item")),
    ({"missing_parameter": ["heading", "draft"]}, ASKED % ("without a heading and the draft", "an item")),
    ({"parameter": "size", "parameter_value": "wide", "missing_parameter": ["note"]},
     ASKED % ("with the size `wide` and without a note", "an item")),
])
def test_a_form_of_several_things_is_composed(wide, slots, line):  # noqa: F811
    assert composed(wide, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    ({"second_verb": "show", "second_object": ["roadmap", "item"]}, "second object", ["roadmap"]),
    ({"response_verb": "show", "response_object": []}, "response object", ["roadmap"]),
    ({"response_verb": "show", "response_object": ["roadmap", ""]}, "response object", ["roadmap"]),
    ({"response_object": ["note", "item"], "response_owner": ["item", "note"]}, "response owner", ["roadmap"]),
    ({"parameter": "size", "second_parameter": "size"}, "second parameter", ["draft", "heading", "note"]),
    ({"parameter": "size", "second_parameter_value": "x"}, "second parameter", ["draft", "heading", "note"]),
    ({"second_parameter": "size", "second_parameter_value": "tall"}, "second parameter value", ["`narrow`", "`wide`"]),
    ({"missing_parameter": "tier"}, "missing parameter", PARAMETERS),
    ({"missing_parameter": ""}, "missing parameter", PARAMETERS),
    ({"parameter": "size", "missing_parameter": "size"}, "missing parameter", ["draft", "heading", "note"]),
    ({"missing_parameter": ["size", "size"]}, "missing parameter", ["draft", "heading", "note"]),
    ({"trigger_verb": "rest", "trigger_object": None, "missing_parameter": "size"}, "missing parameter", []),
])
def test_a_slot_of_several_is_refused_and_listed_with_what_it_accepts(wide, slots, slot, accepts):  # noqa: F811
    assert refused(wide, **slots) == (slot, accepts)
    test_a_slot_is_listed_with_what_its_refusal_names(wide, {k.replace("_", " "): v for k, v in slots.items()})


def test_an_owner_of_no_thing_of_the_list_is_refused(wide):  # noqa: F811
    assert refused(wide, response_object=["item"], response_owner=["roadmap", "item"]) == ("response owner", [])


@pytest.mark.parametrize("owner", [["roadmap"], [None], [], "roadmap", ""])
@pytest.mark.parametrize("slots, slot", [
    ({"response_verb": "rest", "response_object": None}, "response owner"),
    ({"second_verb": "rest"}, "second owner"),
])
def test_an_owner_beside_a_verb_of_no_object_is_refused(wide, slots, slot, owner):  # noqa: F811
    assert refused(wide, **slots, **{slot.replace(" ", "_"): owner}) == (slot, [])


def test_a_list_in_a_slot_a_refusal_leaves_nothing_is_refused(wide):  # noqa: F811
    slots = {**REFUSES, "response_object": ["item", "note"]}
    assert refused(wide, **slots) == ("response object", [])


@pytest.mark.parametrize("form, slot, accepts, necessity", [
    ({}, "second parameter", PARAMETERS, "optional"),
    ({"parameter": "size"}, "second parameter", ["draft", "heading", "note"], "optional"),
    ({"second parameter value": "x"}, "second parameter", PARAMETERS, "required"),
    ({"second parameter": "note"}, "second parameter value", ["note"], "required"),
    ({}, "missing parameter", PARAMETERS, "optional"),
    ({"parameter": "size", "fourth parameter": "note"}, "missing parameter", ["draft", "heading"], "optional"),
    ({"response object": ["item", "note"]}, "response owner", ["bug", "item", "roadmap"], "optional"),
])
def test_a_slot_of_several_is_listed(wide, form, slot, accepts, necessity):  # noqa: F811
    got = listed(wide, form)[slot]
    assert (got.accepts, got.necessity) == (accepts, necessity)


@pytest.mark.parametrize("text", [
    '{"trigger object": ["item"]}', '{"parameter": ["size"]}', '{"response object": ["item", null]}',
    '{"response object": ["item", 1]}'])
def test_a_list_is_taken_by_a_slot_of_several_alone(text):
    with pytest.raises(Refused, match="holds no text"):
        spec_compose.read(text)

"""spec_compose_slots: the slots of a line form (i1743) beyond composition's scenarios, over test_spec_compose's context:
what each slot an element is in narrows the slots after it to, when a slot is required, and that a slot listed accepts
what `spec compose` names when it refuses it."""
import json

import pytest
import spec_compose
import spec_compose_slots
from plumbing.shop_refused import Refused
from test_spec_compose import FORM, root  # noqa: F401

VALUES = ["`high`", "`idea`", "`low`"]


def listed(root, form):  # noqa: F811
    return {s.name: s for s in spec_compose_slots.slots(root, json.dumps(form))}


def test_an_empty_form_lists_every_slot_in_the_line_s_order(root):  # noqa: F811
    slots = listed(root, {})
    assert tuple(slots) == spec_compose.SLOTS
    assert {n for n, s in slots.items() if s.necessity == "required"} == {
        "trigger actor", "trigger verb", "response service", "response verb"}   # a verb may take no object
    assert slots["trigger verb"].accepts == ["rest", "show"]
    assert slots["trigger object"].accepts == ["roadmap"]
    assert {"return", "refuse", "show"} <= set(slots["response verb"].accepts)
    assert set(VALUES) <= set(slots["condition value"].accepts)


@pytest.mark.parametrize("form, slot, accepts, necessity", [
    ({"trigger verb": "show"}, "trigger object", ["roadmap"], "required"),
    ({"trigger verb": "rest"}, "trigger object", [], "optional"),
    ({"trigger verb": "fly"}, "trigger object", ["roadmap"], "optional"),       # narrows nothing
    ({"response verb": "show"}, "response object", ["roadmap"], "required"),
    ({"condition thing": "item"}, "condition thing", ["bug", "item", "response"], "required"),
    ({"condition thing": "bug"}, "condition attribute", ["status", "value"], "optional"),
    ({"condition thing": "bug"}, "condition value", VALUES, "required"),
    ({"condition thing": "bug"}, "condition state", ["stall"], "optional"),
    ({"condition attribute": "value"}, "condition value", ["`high`", "`low`"], "required"),
    ({"condition thing": "item", "condition value": "low"}, "condition attribute", ["status", "value"], "required"),
    ({"condition thing": "item", "condition value": "idea"}, "condition attribute", ["status", "value"], "optional"),
    ({"condition thing": "item", "condition state": "stall"}, "condition value", [], "optional"),
    ({"condition thing": "item", "condition state": "stall"}, "condition state", ["stall"], "required"),
])
def test_a_filled_slot_narrows_the_slots_after_it(root, form, slot, accepts, necessity):  # noqa: F811
    got = listed(root, form)[slot]
    assert (got.accepts, got.necessity) == (accepts, necessity)


@pytest.mark.parametrize("slots", [
    {"trigger actor": "the driver"}, {"trigger actor": None}, {"trigger verb": "return"}, {"trigger object": "item"},
    {"trigger object": None}, {"trigger verb": "rest"}, {"response service": "the person"}, {"response verb": "rests"},
    {"condition value": "idea"}, {"condition thing": "item"}, {"condition thing": "item", "condition value": "low"},
    {"condition thing": "item", "condition attribute": "status", "condition value": "high"},
    {"condition thing": "item", "condition state": "show"},
    {"condition thing": "item", "condition state": "stall", "condition value": "idea"},
    {"condition thing": "item", "condition attribute": "", "condition value": "idea"}])
def test_a_slot_is_listed_with_what_its_refusal_names(root, slots):  # noqa: F811
    form = {k: v for k, v in {**FORM, **slots}.items() if v is not None}
    with pytest.raises(Refused) as why:
        spec_compose.compose(root, json.dumps(form))
    slot, *elements = (name.split(":", 1)[1] for name in why.value.names)
    got = listed(root, form)[slot]
    assert got.accepts == elements
    assert slot in form or got.necessity == "required"


def test_a_text_that_is_no_line_form_is_refused(root):  # noqa: F811
    with pytest.raises(Refused, match="no slot verb"):
        spec_compose_slots.slots(root, '{"verb": "show"}')

"""spec_compose_slots: the slots of a line form (i1743, i1745, i1749) beyond composition's scenarios, over
test_spec_compose's contexts: what each slot an element is in narrows the slots after it to, when a slot is
required, and that a slot listed accepts
what `spec compose` names when it refuses it."""
import json

import pytest
import spec_compose
import spec_compose_slots
import spec_modules
from plumbing import layout
from plumbing.shop_refused import Refused
from test_spec_compose import FORM, INDEX, MODEL, TERMS, composed, root, wide  # noqa: F401

VALUES = ["`high`", "`idea`", "`low`"]


def listed(root, form):  # noqa: F811
    return {s.name: s for s in spec_compose_slots.slots(root, json.dumps(form))}


def test_an_empty_form_lists_every_slot_in_the_line_s_order(root):  # noqa: F811
    slots = listed(root, {})
    assert tuple(slots) == spec_compose.SLOTS
    assert {n for n, s in slots.items() if s.necessity == "required"} == {
        "trigger actor", "trigger verb", "response service", "response verb"}   # a verb may take no object
    assert slots["trigger verb"].accepts == ["rest", "show", "start"]
    assert slots["trigger object"].accepts == ["roadmap"]
    assert {"return", "show"} <= set(slots["response verb"].accepts)
    assert "refuse" not in slots["response verb"].accepts       # a refusal is the refusal slots' (r49, i1766)
    assert set(VALUES) <= set(slots["condition value"].accepts)


@pytest.mark.parametrize("verb", ["rests", None])
def test_a_refusal_of_the_response_verb_does_not_name_refuse(root, verb):  # noqa: F811
    with pytest.raises(Refused) as why:
        composed(root, response_verb=verb)
    assert "form slot:response verb" in why.value.names
    assert not [name for name in why.value.names if name.endswith(":refuse")]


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


@pytest.mark.parametrize("form, slot, accepts, necessity", [
    ({}, "parameter", ["draft", "heading", "note", "size"], "optional"),
    ({}, "parameter value", [], "optional"),                        # nothing until the parameter is held
    ({"trigger verb": "rest"}, "parameter", [], "optional"),
    ({"parameter value": "wide"}, "parameter", ["draft", "heading", "note", "size"], "required"),
    ({"parameter": "size"}, "parameter value", ["`narrow`", "`wide`"], "optional"),
    ({"parameter": "note"}, "parameter value", ["note"], "required"),
    ({"parameter": "heading"}, "parameter owner", ["roadmap"], "optional"),
    ({"parameter": "heading", "parameter value": "x"}, "parameter owner", [], "optional"),
    ({"response object": "note"}, "response owner", ["bug", "item"], "optional"),
    ({}, "response owner", [], "optional"),
    ({}, "response negation", ["not"], "optional"),
    ({}, "setting thing", ["bug", "item", "response"], "optional"),
    ({}, "setting value", [], "optional"),                          # nothing until the thing is held
    ({"setting thing": "item"}, "setting value", VALUES, "required"),
    ({"setting thing": "item", "setting value": "low"}, "setting attribute", ["status", "value"], "required"),
    ({"setting thing": "item"}, "response verb", [], "optional"),
    ({"second object": "roadmap", "second verb": "show"}, "second verb", None, "required"),
    ({"second verb": "show"}, "second object", ["roadmap"], "required"),
    ({}, "second verb", None, "optional"),
    ({}, "refusal reason", [spec_compose.ANY], "optional"),
    ({"refusal reason": "no items"}, "refusal object", None, "required"),
    ({"refusal object": "item"}, "refusal reason", [spec_compose.ANY], "optional"),        # a refusal may name none
    ({"refusal object": "item"}, "refusal owner", ["roadmap"], "optional"),
    ({"refusal object": "item"}, "response verb", [], "optional"),
    ({"refusal object": "item"}, "second verb", [], "optional"),
])
def test_a_wider_slot_is_listed(wide, form, slot, accepts, necessity):  # noqa: F811
    got = listed(wide, form)[slot]
    assert got.necessity == necessity
    assert got.accepts == accepts if accepts is not None else got.accepts


@pytest.mark.parametrize("slots", [
    {"response owner": "note"}, {"parameter": "tier"}, {"parameter value": "wide"}, {"parameter": "note"},
    {"parameter": "size", "parameter value": "tall"}, {"parameter": "heading", "parameter owner": "item"},
    {"parameter": "heading", "parameter value": "x", "parameter owner": "roadmap"}, {"response negation": "never"},
    {"second verb": "show"}, {"second object": "item"},
    {"response verb": None, "response object": None, "setting thing": "item", "setting value": "low"},
    {"refusal object": "item", "refusal reason": "x"},
    {"response verb": None, "response object": None, "refusal object": "item", "refusal reason": ""},
    {"response verb": None, "response object": None, "refusal reason": "x"}])
def test_a_wider_slot_is_listed_with_what_its_refusal_names(wide, slots):  # noqa: F811
    test_a_slot_is_listed_with_what_its_refusal_names(wide, slots)


def test_a_verb_beside_a_setting_is_listed_accepting_nothing_where_its_refusal_names_the_second_act(wide):  # noqa: F811
    form = {**FORM, "setting thing": "item", "setting value": "idea"}
    with pytest.raises(Refused) as why:
        spec_compose.compose(wide, json.dumps(form))
    assert why.value.names == ["form slot:response verb", "form slot:second verb"]
    assert listed(wide, form)["response verb"].accepts == []


def test_a_text_that_is_no_line_form_is_refused(root):  # noqa: F811
    with pytest.raises(Refused, match="no slot verb"):
        spec_compose_slots.slots(root, '{"verb": "show"}')


DESK = ("\nservice desk\n  operation close(item)  outcomes: done\n  operation draft(bug)  outcomes: done\n"
        "\nactor the person")
DESK_TERMS = (
    "- **close** (verb, action) → operation epics.close. Forms: closes, closed. Frame: <actor> closes <roadmap>.\n"
    "- **close** (verb, action) → operation desk.close. Forms: closes, closed. Frame: <actor> closes <item>.\n"
    "- **draft** (verb, action) → operation desk.draft. Forms: drafts, drafted. Frame: <actor> drafts <bug>.\n"
    "- **the desk service** (proper noun) → service desk.\n")


@pytest.fixture(scope="module")
def two(tmp_path_factory):
    """`root`'s context with a second service, the desk, whose close is of an item and the epics' of a roadmap."""
    repo = tmp_path_factory.mktemp("two")
    lay = layout.located(repo)
    model = MODEL.replace("\nactor the person", DESK).replace(
        "  operation rest()", "  operation close(roadmap)  outcomes: done\n  operation rest()")
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), model),
                       (lay.vocabulary / "tickets.md", TERMS + DESK_TERMS)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return repo


EPICS, OF_THE_DESK = {"response service": "the epics service"}, {"response service": "the desk service"}


@pytest.mark.parametrize("form, slot, listed_there, not_there", [
    ({}, "response verb", {"return", "show", "close", "draft"}, set()),
    (EPICS, "response verb", {"return", "show", "close", "rest"}, {"draft"}),
    (OF_THE_DESK, "response verb", {"return", "close", "draft"}, {"show", "rest"}),
    (OF_THE_DESK, "second verb", {"return", "close", "draft"}, {"show", "rest"}),
    (OF_THE_DESK, "trigger verb", {"show", "close", "draft", "rest"}, set()),
    ({"response verb": "close"}, "response object", {"item", "bug", "roadmap"}, set()),
    ({**EPICS, "response verb": "close"}, "response object", {"roadmap"}, {"item", "bug"}),
    ({**OF_THE_DESK, "response verb": "close"}, "response object", {"item", "bug"}, {"roadmap"}),
    ({**OF_THE_DESK, "second verb": "close"}, "second object", {"item", "bug"}, {"roadmap"}),
    ({**EPICS, "response verb": "draft"}, "response object", {"bug"}, {"item", "roadmap"}),   # the desk's verb, held
])
def test_a_response_s_service_lists_the_verbs_of_its_own_operations(two, form, slot, listed_there, not_there):
    accepts = set(listed(two, form)[slot].accepts)
    assert listed_there <= accepts and not not_there & accepts


def test_a_verb_of_another_service_is_not_listed_and_is_still_composed(two):
    line = "When the person shows a roadmap, the epics service shall %s."
    assert composed(two, response_verb="draft", response_object="bug") == line % "draft a bug"
    assert composed(two, response_verb="close", response_object="item") == line % "close an item"

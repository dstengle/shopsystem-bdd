"""spec_compose and spec_compose_slots of two conditions, a negated one and one of a relation between two things
(i1746), and the determiner of its container (i1763), beyond composition's scenarios: over a context whose epics hold items and whose shelves hold epics, each
composed, each slot refused and listed with what it accepts, and the second condition narrowed by its own thing."""
import pytest
import spec_modules
from plumbing import layout
from plumbing.shop_refused import Refused
from test_spec_compose import INDEX, MODEL, TERMS, composed, refused, root  # noqa: F401
from test_spec_compose_slots import (
    listed,
    test_a_slot_is_listed_with_what_its_refusal_names,
)

ROADMAP = "object roadmap\n"
EPICS = ("object epic\n  relations: holds → item (many); holds → epic (many); has → item (many)\n\nobject shelf\n"
         "  relations: holds → epic (many)\n\nobject roadmap\n  relations: has → item (many)\n")
WORDS = ("- **epic** (noun) → object epic. Items under one aim. Plural: epics.\n"
         "- **shelf** (noun) → object shelf. Where epics are kept. Plural: shelves.\n")
TAIL = "w" + "hen the person shows a roadmap, the epics service shall return "
IDEA = {"condition_thing": "item", "condition_value": "idea"}
IN = {"condition_thing": "item", "condition_container": "epic"}
HOLDS = {"condition_thing": "epic", "condition_member": "item"}
STALLS = {"condition_thing": "item", "condition_state": "stall"}
NOT = {"condition_negation": "not"}
VALUES = ["`high`", "`idea`", "`low`"]


def second(slots):
    return {"second_" + slot: held for slot, held in slots.items()}


@pytest.fixture(scope="module")
def holding(tmp_path_factory):
    """test_spec_compose's context with an epic that holds items and epics, and a shelf that holds epics."""
    repo = tmp_path_factory.mktemp("holding")
    lay = layout.located(repo)
    assert ROADMAP in MODEL
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), MODEL.replace(ROADMAP, EPICS)),
                       (lay.vocabulary / "tickets.md", TERMS + WORDS)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return repo


@pytest.mark.parametrize("slots, line", [
    (IN, "While an item is in an epic, " + TAIL + "the item."),
    (HOLDS, "While an epic holds an item, " + TAIL + "the item."),
    ({**HOLDS, "condition_member": "bug"}, "While an epic holds a bug, " + TAIL + "an item."),     # a kind of item
    ({**IN, "condition_thing": "bug"}, "While a bug is in an epic, " + TAIL + "an item."),
    ({**IN, **NOT, "condition_owner": "epic"}, "While the item of an epic is not in the epic, " + TAIL + "the item."),
    ({**IN, **second({"condition_thing": "shelf", **NOT, "condition_member": "epic"})},
     "While an item is in an epic and a shelf does not hold the epic, " + TAIL + "the item."),
    ({**STALLS, **NOT}, "While an item does not stall, " + TAIL + "the item."),
    ({**IDEA, **NOT}, "While the status of an item is not `idea`, " + TAIL + "the item."),
    ({**IN, "condition_owner": "roadmap", "response_object": "epic"},
     ("While the item of a roadmap is in an epic, when the person shows the roadmap, the epics service shall return the "
      "epic.")),
    ({**IDEA, **second(IN)}, "While the status of an item is `idea` and the item is in an epic, " + TAIL + "the item."),
    ({**IN, **second({**IDEA, **NOT})},
     "While an item is in an epic and the status of the item is not `idea`, " + TAIL + "the item."),
    ({**IN, **second({"condition_thing": "shelf", "condition_member": "epic"})},
     "While an item is in an epic and a shelf holds the epic, " + TAIL + "the item."),
    ({**STALLS, **NOT, **second({**HOLDS, **NOT})},
     "While an item does not stall and an epic does not hold the item, " + TAIL + "the item."),
])
def test_a_condition_is_composed(holding, slots, line):
    assert composed(holding, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    (second(IDEA), "condition thing", ["bug", "epic", "item", "response", "shelf"]),       # no second without a first
    ({**IDEA, "second_condition_value": "idea"}, "second condition thing",
     ["bug", "epic", "item", "response", "shelf"]),
    ({**IDEA, "second_condition_thing": "item"}, "second condition value", VALUES),
    ({**IDEA, "second_condition_thing": "shelf"}, "second condition member", ["epic"]),
    ({**IDEA, **second({**IDEA, "condition_value": "low"})}, "second condition attribute", ["status", "value"]),
    ({**IDEA, **second(STALLS), "second_condition_value": "idea"}, "second condition value", []),
    ({**IDEA, **second(IDEA), "second_condition_negation": "no"}, "second condition negation", ["not"]),
    ({**IDEA, "condition_negation": "never"}, "condition negation", ["not"]),
    (NOT, "condition thing", ["bug", "epic", "item", "response", "shelf"]),
    ({**IN, "condition_container": "shelf"}, "condition container", ["epic"]),
    ({**IN, "condition_container": ""}, "condition container", ["epic"]),
    ({**HOLDS, "condition_member": "shelf"}, "condition member", ["bug", "epic", "item"]),
    ({**HOLDS, "condition_thing": "item"}, "condition member", []),
    ({"condition_thing": "epic"}, "condition member", ["bug", "epic", "item"]),             # it has no value, no state
    ({**IN, "condition_value": "idea"}, "condition value", []),
    ({**HOLDS, "condition_container": "shelf"}, "condition container", []),
    ({**IN, **STALLS}, "condition container", []),
    ({**IN, **NOT}, "condition container", []),                         # "is not in an epic" reads two ways
    ({**HOLDS, **NOT}, "condition member", []),
    ({**IDEA, **second({**HOLDS, **NOT, "condition_member": "epic"})}, "second condition member", ["item"]),
])
def test_a_condition_is_refused_and_listed_with_what_it_accepts(holding, slots, slot, accepts):
    assert refused(holding, **slots) == (slot, accepts)
    test_a_slot_is_listed_with_what_its_refusal_names(holding, {k.replace("_", " "): v for k, v in slots.items()})


@pytest.mark.parametrize("form, slot, accepts, necessity", [
    ({}, "condition member", ["bug", "epic", "item"], "optional"),
    ({}, "second condition container", [], "optional"),              # nothing until its thing is held
    ({"second condition thing": "item"}, "second condition container", ["epic"], "optional"),
    ({}, "second condition negation", ["not"], "optional"),
    ({"condition thing": "epic"}, "condition container", ["epic", "shelf"], "optional"),
    ({"condition thing": "epic", "condition container": "shelf"}, "condition member", ["bug", "epic", "item"],
     "optional"),
    ({"condition thing": "epic", "condition container": "shelf"}, "condition container", ["epic", "shelf"], "required"),
    ({"condition thing": "item", "condition container": "epic"}, "condition value", [], "optional"),
    ({"condition thing": "epic", "second condition thing": "item"}, "second condition value", VALUES, "required"),
    ({"condition thing": "item", "second condition thing": "epic"}, "second condition value", [], "optional"),
    ({"condition thing": "item", "second condition thing": "epic"}, "condition value", VALUES, "required"),
])
def test_a_condition_slot_is_listed(holding, form, slot, accepts, necessity):
    got = listed(holding, form)[slot]
    assert (got.accepts, got.necessity) == (accepts, necessity)


def placed(det, **slots):
    return {**IN, "condition_container_determiner": det, **slots}


@pytest.mark.parametrize("slots, line", [
    (placed("no"), "While an item is in no epic, " + TAIL + "the item."),
    (placed("every"), "While an item is in every epic, " + TAIL + "the item."),
    (placed("no", response_object="epic"),
     "While an item is in no epic, when the person shows a roadmap, the epics service shall return an epic."),
    ({**HOLDS, **second(placed("another"))},
     "While an epic holds an item and the item is in another epic, " + TAIL + "the item."),
    ({**IDEA, **second(placed("no"))},
     "While the status of an item is `idea` and the item is in no epic, " + TAIL + "the item."),
])
def test_the_determiner_of_a_container_is_composed(holding, slots, line):
    assert composed(holding, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    (placed("the"), "condition container determiner", ["a", "every", "no", "one", "two"]),     # no epic named before it
    ({**HOLDS, **second(placed("a", **NOT))}, "second condition container determiner", ["every", "no", "one", "the"]),
    ({**IDEA, "condition_container_determiner": "no"}, "condition container determiner", []),
    ({**HOLDS, "condition_container_determiner": "no"}, "condition container determiner", []),
])
def test_the_determiner_of_a_container_is_refused_and_listed(holding, slots, slot, accepts):
    assert refused(holding, **slots) == (slot, accepts)
    test_a_slot_is_listed_with_what_its_refusal_names(holding, {k.replace("_", " "): v for k, v in slots.items()})


@pytest.mark.parametrize("slots", [
    IN, {**IN, "condition_thing": "epic"}, {**IN, "condition_thing_determiner": "no"},
    {**IN, "condition_thing_determiner": "every"}, {**IN, "condition_owner": "epic"},
    {**IN, **NOT, "condition_owner": "epic"}, {**HOLDS, **second(IN)}, {**HOLDS, **second({**IN, **NOT})},
    {**IN, "condition_comparison": "at least", "condition_count": "two"},
], ids=["alone", "own kind", "no", "every", "owner", "owner not", "named", "named not", "count"])
def test_each_determiner_a_container_is_listed_with_is_composed(holding, slots):
    name, bad = ("second_" if "second_condition_container" in slots else "") + "condition_container_determiner", []
    accepts = listed(holding, {k.replace("_", " "): v for k, v in slots.items()})[name.replace("_", " ")].accepts
    for det in accepts:
        try:
            composed(holding, **slots, **{name: det})
        except Refused as why:
            bad.append((det, str(why)))
    assert accepts and not bad, "\n".join(map(str, bad))

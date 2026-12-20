"""spec_compose and spec_compose_slots of a verb whose frame takes a second object after a fixed word (i1756), beyond
composition's scenarios: "joins an item to a roadmap" in the trigger, "notify the person of the item" in the response,
each slot refused and listed with what it accepts, and a verb that takes its object with a second one or without."""
import pytest
import spec_modules
from plumbing import layout
from test_spec_compose import INDEX, MODEL, TERMS, composed, refused, root  # noqa: F401
from test_spec_compose_slots import (
    listed,
    test_a_slot_is_listed_with_what_its_refusal_names,
)

REST = "  operation rest()  outcomes: done\n"
OPERATIONS = (REST + "  operation join(item, roadmap, size: wide | narrow)  outcomes: done\n"
              "  operation notify(item)  outcomes: done\n  operation send(item)  outcomes: done\n")
VERBS = ("- **join** (verb, action) → operation epics.join. Forms: joins, joined. "
         "Frame: <actor> joins <item> to <roadmap>.\n"
         "- **notify** (verb, action) → operation epics.notify. Forms: notifies, notified. "
         "Frame: <actor> notifies <actor> of <item>.\n"
         "- **send** (verb, action) → operation epics.send. Forms: sends, sent. "
         "Frame: <actor> sends <item>. Frame: <actor> sends <item> to <roadmap>. Frame: <actor> sends <roadmap>.\n")
JOIN = {"trigger_verb": "join", "trigger_object": "item"}
JOINED = {**JOIN, "trigger_second_object": "roadmap"}
TOLD = {"response_verb": "notify", "response_object": "the person"}
SEND = {"response_verb": "send", "response_object": "item"}
TAIL = ", the epics service shall return the item."
SHOWN = "When the person shows a roadmap, the epics service shall "


@pytest.fixture(scope="module")
def joining(tmp_path_factory):
    """test_spec_compose's context with a join, a notify and a send that take a second object."""
    repo = tmp_path_factory.mktemp("joining")
    lay = layout.located(repo)
    assert REST in MODEL
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), MODEL.replace(REST, OPERATIONS)),
                       (lay.vocabulary / "tickets.md", TERMS + VERBS)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return repo


@pytest.mark.parametrize("slots, line", [
    (JOINED, "When the person joins an item to a roadmap" + TAIL),
    ({**JOINED, "parameter": "size", "parameter_value": "wide"},
     "When the person joins an item to a roadmap with the size `wide`" + TAIL),
    ({**JOINED, "condition_thing": "item", "condition_value": "idea"},
     "While the status of an item is `idea`, when the person joins the item to a roadmap" + TAIL),
    ({**JOINED, "trigger_object": "bug", "response_object": "roadmap"},         # each thing is "the" once named
     "When the person joins a bug to a roadmap, the epics service shall return the roadmap."),
    ({**TOLD, "response_second_object": "item"}, SHOWN + "notify the person of an item."),
    ({**TOLD, "response_second_object": "bug", "response_negation": "not"}, SHOWN + "not notify the person of a bug."),
    ({**TOLD, "response_second_object": "bug", "second_verb": "return", "second_object": "bug"},
     SHOWN + "notify the person of a bug and return the bug."),
    ({**SEND, "response_second_object": "roadmap"}, SHOWN + "send an item to the roadmap."),
    (SEND, SHOWN + "send an item."),                                            # a frame of it takes no second one
    ({**SEND, "response_object": ["item", "bug"], "response_second_object": "roadmap"},
     SHOWN + "send an item and a bug to the roadmap."),
])
def test_a_second_object_is_composed(joining, slots, line):
    assert composed(joining, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    (JOIN, "trigger second object", ["roadmap"]),
    ({**JOIN, "trigger_second_object": "item"}, "trigger second object", ["roadmap"]),
    ({**JOIN, "trigger_second_object": ""}, "trigger second object", ["roadmap"]),
    ({**JOINED, "trigger_object": None}, "trigger object", ["bug", "item"]),
    ({"trigger_second_object": "item"}, "trigger second object", []),                             # show takes none
    ({"trigger_verb": "rest", "trigger_object": None, "trigger_second_object": "item"}, "trigger second object", []),
    (TOLD, "response second object", ["bug", "item"]),
    ({**TOLD, "response_second_object": "roadmap"}, "response second object", ["bug", "item"]),
    ({**SEND, "response_object": "roadmap", "response_second_object": "roadmap"}, "response second object", []),
])
def test_a_second_object_is_refused_and_listed_with_what_it_accepts(joining, slots, slot, accepts):
    assert refused(joining, **slots) == (slot, accepts)
    test_a_slot_is_listed_with_what_its_refusal_names(joining, {k.replace("_", " "): v for k, v in slots.items()})


@pytest.mark.parametrize("form, slot, accepts, necessity", [
    ({}, "trigger second object", ["bug", "item", "roadmap"], "optional"),
    ({"trigger verb": "show"}, "trigger second object", [], "optional"),
    ({"trigger verb": "join"}, "trigger second object", ["roadmap"], "required"),
    ({"trigger verb": "send", "trigger object": "item"}, "trigger second object", ["roadmap"], "optional"),
    ({"trigger verb": "send", "trigger object": "roadmap"}, "trigger second object", [], "optional"),
    ({"response service": "the epics service", "response verb": "notify"}, "response second object", ["bug", "item"],
     "required"),
    ({"response verb": "notify", "setting thing": "item"}, "response second object", [], "optional"),
    ({"trigger verb": "join"}, "parameter", ["roadmap", "size"], "optional"),
    ({}, "parameter", ["roadmap", "size"], "optional"),
])
def test_a_second_object_slot_is_listed(joining, form, slot, accepts, necessity):
    got = listed(joining, form)[slot]
    assert (got.accepts, got.necessity) == (accepts, necessity)


def test_the_second_act_is_offered_no_verb_of_a_second_object_alone(joining):
    slots = listed(joining, {})
    assert {"join", "notify", "send"} <= set(slots["response verb"].accepts)
    assert {"join", "notify"}.isdisjoint(slots["second verb"].accepts) and "send" in slots["second verb"].accepts

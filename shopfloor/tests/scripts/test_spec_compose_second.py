"""spec_compose and spec_compose_slots of a verb whose frame takes a second object after a fixed word (i1756), beyond
composition's scenarios: "joins an item to a roadmap" in the trigger, "notify the person of the item" in the response,
each slot refused and listed with what it accepts, and a verb that takes its object with a second one or without; and the
second object picked out by its determiner and its relative clause, as the other things are (i1764)."""
import pytest
import spec_modules
from plumbing import layout
from plumbing.shop_refused import Refused
from test_spec_compose import FORM, INDEX, MODEL, TERMS, composed, refused, root  # noqa: F401
from test_spec_compose_slots import (
    listed,
    test_a_slot_is_listed_with_what_its_refusal_names,
)

ROADMAP = "object roadmap\n"
REST = "  operation rest()  outcomes: done\n"
OPERATIONS = (REST + "  operation join(item, roadmap, size: wide | narrow)  outcomes: done\n"
              "  operation notify(item)  outcomes: done\n  operation send(item)  outcomes: done\n")
VERBS = ("- **join** (verb, action) → operation epics.join. Forms: joins, joined. "
         "Frame: <actor> joins <item> to <roadmap>.\n"
         "- **notify** (verb, action) → operation epics.notify. Forms: notifies, notified. "
         "Frame: <actor> notifies <actor> of <item>.\n"
         "- **send** (verb, action) → operation epics.send. Forms: sends, sent. "
         "Frame: <actor> sends <item>. Frame: <actor> sends <item> to <roadmap>. Frame: <actor> sends <roadmap>.\n")
PACE = "- **pace** (attribute) → attribute roadmap.pace. How fast a roadmap is worked through.\n"
JOIN = {"trigger_verb": "join", "trigger_object": "item"}
JOINED = {**JOIN, "trigger_second_object": "roadmap"}
TOLD = {"response_verb": "notify", "response_object": "the person"}
SEND = {"response_verb": "send", "response_object": "item"}
TAIL = ", the epics service shall return the item."
SHOWN = "When the person shows a roadmap, the epics service shall "
SECOND = "trigger_second_object"
TOLD_OF = {**TOLD, "response_second_object": "item"}
HELD = {"condition_thing": "roadmap", "condition_value": "quick"}


@pytest.fixture(scope="module")
def joining(tmp_path_factory):
    """test_spec_compose's context with a join, a notify and a send that take a second object, and a roadmap with items and a pace."""
    repo = tmp_path_factory.mktemp("joining")
    lay = layout.located(repo)
    assert REST in MODEL and ROADMAP in MODEL
    model = MODEL.replace(REST, OPERATIONS).replace(
        ROADMAP, ROADMAP + "  attributes: pace: slow < quick\n  relations: has → item (many)\n")
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), model),
                       (lay.vocabulary / "tickets.md", TERMS + PACE + VERBS)):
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


@pytest.mark.parametrize("slots, line", [
    ({**JOINED, SECOND + "_determiner": "no"}, "When the person joins an item to no roadmap" + TAIL),
    ({**JOINED, SECOND + "_relation": "have", SECOND + "_related_thing": "bug"},
     "When the person joins an item to a roadmap that has a bug" + TAIL),
    ({**JOINED, SECOND + "_relation": "have", SECOND + "_related_thing": "item"},       # named by the object before it
     "When the person joins an item to a roadmap that has the item" + TAIL),
    ({**TOLD_OF, "response_second_object_determiner": "every"}, SHOWN + "notify the person of every item."),
    ({**TOLD_OF, "response_second_object_whose_value": "idea"},
     SHOWN + "notify the person of an item whose status is `idea`."),
    ({**SEND, "response_second_object": "roadmap", "response_second_object_determiner": "different"},
     SHOWN + "send an item to a different roadmap."),
    ({**TOLD_OF, "response_second_object_determiner": "every", "second_verb": "return", "second_object": "item"},
     SHOWN + "notify the person of every item and return an item."),        # "every item" names none after it
])
def test_a_second_object_is_picked_out(joining, slots, line):
    assert composed(joining, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    ({**JOINED, SECOND + "_determiner": "another"}, "trigger second object determiner", ["a", "no", "one"]),
    ({**JOINED, SECOND + "_determiner": "every"}, "trigger second object determiner", ["a", "no", "one"]),
    ({**TOLD_OF, "response_second_object_whose_value": "fast"}, "response second object whose value", None),
    ({**TOLD_OF, "response_second_object_whose_attribute": "status"}, "response second object whose value", None),
    ({**JOINED, SECOND + "_relation": "have"}, "trigger second object related thing", ["bug", "item"]),
    ({**JOIN, SECOND + "_determiner": "no"}, "trigger second object", ["roadmap"]),       # nothing held to pick out
    ({**SEND, "response_second_object_determiner": "no"}, "response second object", ["roadmap"]),
    ({SECOND + "_determiner": "no"}, "trigger second object", []),                        # show takes none
])
def test_a_second_objects_pick_is_refused_and_listed_with_what_it_accepts(joining, slots, slot, accepts):
    named, elements = refused(joining, **slots)
    assert named == slot and (elements == accepts if accepts is not None else elements)
    test_a_slot_is_listed_with_what_its_refusal_names(joining, {k.replace("_", " "): v for k, v in slots.items()})


@pytest.mark.parametrize("before", [{}, HELD], ids=["none", "roadmap named"])
@pytest.mark.parametrize("name, slots", [
    ("trigger second object", JOINED), ("response second object", TOLD_OF),
    ("response second object", {**SEND, "response_second_object": "roadmap"}),
])
def test_each_pick_listed_of_a_second_object_is_composed(joining, before, name, slots):
    slots, bad = {**before, **slots}, []
    form = {k.replace("_", " "): v for k, v in {**FORM, **slots}.items()}
    tries = [{name + " determiner": d} for d in listed(joining, form)[name + " determiner"].accepts]
    for relation in listed(joining, form)[name + " relation"].accepts:
        related = listed(joining, {**form, name + " relation": relation})[name + " related thing"].accepts
        tries += [{name + " relation": relation, name + " related thing": other} for other in related]
    for word in listed(joining, form)[name + " whose attribute"].accepts:
        values = listed(joining, {**form, name + " whose attribute": word})[name + " whose value"].accepts
        tries += [{name + " whose attribute": word, name + " whose value": value} for value in values]
    for one in tries:
        try:
            composed(joining, **slots, **{k.replace(" ", "_"): v for k, v in one.items()})
        except Refused as why:
            bad.append((one, str(why)))
    assert tries and not bad, "\n".join(map(str, bad))


@pytest.mark.parametrize("form, slot, accepts, necessity", [
    ({"trigger verb": "join"}, "trigger second object determiner", [], "optional"),    # nothing until its thing is held
    ({"trigger verb": "send", "trigger object": "item", "trigger second object determiner": "no"},
     "trigger second object", ["roadmap"], "required"),
    ({"trigger verb": "join", "trigger second object": "roadmap", "response object": "roadmap"},
     "response object determiner", ["a", "another", "different", "every", "no", "one", "the", "two"], "optional"),
    ({"response verb": "notify", "response second object": "item", "setting thing": "item"},
     "response second object determiner", [], "optional"),
])
def test_a_second_objects_pick_is_listed(joining, form, slot, accepts, necessity):
    test_a_second_object_slot_is_listed(joining, form, slot, accepts, necessity)

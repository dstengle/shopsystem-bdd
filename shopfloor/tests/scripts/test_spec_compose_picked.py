"""spec_compose and spec_compose_slots of how a thing is picked out (i1750), beyond composition's scenarios: each
determiner and each relative clause on a thing slot and on its owner, what the line has named after one, each slot
refused and listed with what it accepts, over a context whose epics hold items and whose notes cite them."""
import json

import pytest
import spec_compose
import spec_modules
from model_constructs import uses
from model_constructs_table import CONSTRUCTS
from plumbing import layout
from plumbing.shop_refused import Refused
from test_spec_compose import FORM, INDEX, MODEL, TERMS, composed, refused, root  # noqa: F401
from test_spec_compose_slots import (
    listed,
    test_a_slot_is_listed_with_what_its_refusal_names,
)

KINDS = ("object epic\n  relations: holds → item (many); holds → epic (many)\n\n"
         "object note\n  relations: cites → item (many)\n\nobject roadmap\n  relations: has → item (many)\n")
WORDS = ("- **epic** (noun) → object epic. Items under one aim. Plural: epics.\n"
         "- **note** (noun) → object note. Words kept about the work. Plural: notes.\n"
         "- **cite** (verb, state) → relation note.cites. The note names the item. Forms: cites, cited. "
         "Frame: <from> cites <to>.\n")
SHOWN = "hen the person shows a roadmap, the epics service shall return "
IN = {"condition_thing": "item", "condition_container": "epic"}
IDEA = {"condition_thing": "item", "condition_value": "idea"}
SET = {"response_verb": None, "response_object": None, "setting_thing": "item", "setting_value": "idea"}
REFUSE = {"response_verb": None, "response_object": None, "refusal_object": "item"}
VALUES = ["`high`", "`idea`", "`low`"]
RELATIONS = ["cited by", "conform", "had by", "held by", "in"]       # an item's: "conform" is the request pack's
NEW = ["a", "every", "no", "one", "two"]
NAMED = ["a", "another", "different", "every", "no", "one", "the", "two"]


def of(slot, **picks):
    """The slots beside `slot`: `of("response object", relation="in")`."""
    return {"%s_%s" % (slot, name): held for name, held in picks.items()}


@pytest.fixture(scope="module")
def citing(tmp_path_factory):
    """test_spec_compose's context with an epic that holds items and epics, and a note that cites items."""
    repo = tmp_path_factory.mktemp("citing")
    lay = layout.located(repo)
    assert "object roadmap\n" in MODEL
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), MODEL.replace("object roadmap\n", KINDS)),
                       (lay.vocabulary / "tickets.md", TERMS + WORDS)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return repo


@pytest.mark.parametrize("slots, line", [
    (of("response_object", determiner="a"), "W" + SHOWN + "an item."),
    (of("response_object", determiner="no"), "W" + SHOWN + "no item."),
    (of("response_object", determiner="every"), "W" + SHOWN + "every item."),
    (of("response_object", determiner="one"), "W" + SHOWN + "one item."),
    (of("response_object", determiner="two"), "W" + SHOWN + "two items."),
    ({**IN, **of("response_object", determiner="the")}, "While an item is in an epic, w" + SHOWN + "the item."),
    ({**IN, **of("response_object", determiner="another")}, "While an item is in an epic, w" + SHOWN + "another item."),
    ({**IN, **of("response_object", determiner="different")},
     "While an item is in an epic, w" + SHOWN + "a different item."),
    ({**IN, **of("condition_thing", determiner="no")}, "While no item is in an epic, w" + SHOWN + "an item."),
    ({**IN, **of("condition_thing", determiner="every")}, "While every item is in an epic, w" + SHOWN + "an item."),
    ({**IDEA, **of("condition_thing", determiner="no")}, "While the status of no item is `idea`, w" + SHOWN + "an item."),
    ({**IDEA, **of("condition_thing", determiner="every")},
     "While the status of every item is `idea`, w" + SHOWN + "an item."),
    ({**IN, "second_condition_thing": "item", "second_condition_value": "idea",
      **of("second_condition_thing", determiner="another")},
     "While an item is in an epic and the status of another item is `idea`, w" + SHOWN + "the item."),
    (of("trigger_object", determiner="one"), "When the person shows one roadmap, the epics service shall return an item."),
    ({**SET, **of("setting_thing", determiner="every")},
     "When the person shows a roadmap, the epics service shall set the status of every item to `idea`."),
    ({**REFUSE, **of("refusal_object", determiner="every")},
     "If the person shows a roadmap, then the epics service shall refuse the request and name every item."),
    ({"response_owner": "roadmap", **of("response_object", determiner="every")},
     "W" + SHOWN + "every item of the roadmap."),
    ({"response_owner": "roadmap", **of("response_owner", determiner="every")},
     "W" + SHOWN + "the item of every roadmap."),
])
def test_a_determiner_is_composed(citing, slots, line):
    assert composed(citing, **slots) == line


@pytest.mark.parametrize("slots, line", [
    (of("response_object", determiner="every", whose_value="idea"), "W" + SHOWN + "every item whose status is `idea`."),
    (of("response_object", whose_attribute="value", whose_value="low"), "W" + SHOWN + "an item whose value is `low`."),
    (of("trigger_object", relation="have", related_thing="item"),
     "When the person shows a roadmap that has an item, the epics service shall return the item."),
    (of("response_object", determiner="every", relation="cited by", related_thing="note"),
     "W" + SHOWN + "every item that a note cites."),
    ({"response_object": "note", **of("response_object", determiner="every", relation="cite", related_thing="item")},
     "W" + SHOWN + "every note that cites an item."),
    (of("response_object", determiner="every", relation="in", related_thing="epic"),
     "W" + SHOWN + "every item that is in an epic."),
    (of("response_object", determiner="every", relation="held by", related_thing="epic"),
     "W" + SHOWN + "every item that an epic holds."),
    (of("response_object", determiner="every", relation="had by", related_thing="roadmap"),
     "W" + SHOWN + "every item that the roadmap has."),
    ({"response_object": "epic", **of("response_object", relation="hold", related_thing="epic")},
     "W" + SHOWN + "an epic that holds an epic."),
    ({**IN, **of("condition_thing", whose_value="idea")},
     "While an item whose status is `idea` is in an epic, w" + SHOWN + "the item."),
    ({**IDEA, **of("condition_thing", determiner="no", relation="in", related_thing="epic")},
     "While the status of no item that is in an epic is `idea`, w" + SHOWN + "an item."),
    ({**SET, **of("setting_thing", relation="in", related_thing="epic")},
     "When the person shows a roadmap, the epics service shall set the status of an item that is in an epic to `idea`."),
    ({**REFUSE, **of("refusal_object", determiner="every", whose_value="idea")},
     ("If the person shows a roadmap, then the epics service shall refuse the request and name every item whose status is "
      "`idea`.")),
    ({"response_owner": "roadmap", **of("response_owner", relation="have", related_thing="bug")},
     "W" + SHOWN + "the item of the roadmap that has a bug."),
    ({"response_object": ["item", "epic"], "response_object_determiner": ["every", "no"],
      "response_object_whose_value": ["idea"]},
     "W" + SHOWN + "every item whose status is `idea` and no epic."),
    ({"response_object": ["item", "item"], "response_object_determiner": [None, "another"]},
     "W" + SHOWN + "an item and another item."),
])
def test_a_relative_clause_is_composed(citing, slots, line):
    assert composed(citing, **slots) == line


@pytest.mark.parametrize("slots, code", [
    ({}, "the-noun"), *((of("response_object", determiner=d), c) for d, c in (
        ("a", "a-noun"), ("the", "the-noun"), ("no", "no-noun"), ("every", "every"), ("another", "another"),
        ("different", "different"), ("one", "one"), ("two", "two"))),
    (of("response_object", whose_value="idea"), "rc-whose"),
    (of("response_object", relation="in", related_thing="epic"), "rc-subject"),
    (of("response_object", relation="cited by", related_thing="note"), "rc-object"),
])
def test_a_slot_uses_its_construct(citing, slots, code):
    form = {**FORM, **{k.replace("_", " "): v for k, v in {**IN, **slots}.items()}}
    tree = spec_compose.compose(citing, json.dumps(form)).tree
    assert uses(next(e for e in CONSTRUCTS if e["code"] == code), tree, {}), tree


@pytest.mark.parametrize("slots, slot, accepts", [
    (of("response_object", determiner="the"), "response object determiner", NEW),          # no item named before it
    (of("response_object", determiner="another"), "response object determiner", NEW),
    ({**IN, **of("response_object", determiner="this")}, "response object determiner", NAMED),
    (of("trigger_object", determiner="every"), "trigger object determiner", ["a", "no", "one"]),
    ({**IN, **of("condition_thing", determiner="no"), **of("response_object", determiner="the")},
     "response object determiner", NEW),                                                    # named inside "no item" alone
    ({**IN, **of("condition_thing", determiner="two"), **of("response_object", determiner="the")},
     "response object determiner", ["a", "another", "different", "every", "no", "one", "two"]),
    (of("response_owner", determiner="no"), "response owner determiner", []),               # no owner held
    ({"response_object": "the person", **of("response_object", determiner="every")}, "response object determiner", []),
    (of("response_object", whose_value="fast"), "response object whose value", VALUES),
    (of("response_object", whose_attribute="status"), "response object whose value", ["`idea`", "`low`"]),
    (of("response_object", whose_value="low"), "response object whose attribute", ["status", "value"]),
    (of("response_object", relation="cite", related_thing="note"), "response object relation", RELATIONS),
    (of("response_object", related_thing="note"), "response object relation", RELATIONS),
    (of("response_object", relation="cited by"), "response object related thing", ["note"]),
    (of("response_object", relation="cited by", related_thing="epic"), "response object related thing", ["note"]),
    (of("response_object", whose_value="idea", relation="in"), "response object relation", []),
    ({"response_owner": "roadmap", **of("response_object", whose_value="idea")}, "response object whose value", []),
    ({"response_object": None, **of("response_object", determiner="no")}, "response object", None),
    (of("condition_thing", determiner="no"), "condition thing", None),
    ({"response_object": ["item", "epic"], "response_object_determiner": ["no", "the"]},
     "response object determiner", NEW),
    ({"response_object_determiner": ["no", "every"]}, "response object determiner", []),
])
def test_a_slot_is_refused_and_listed_with_what_it_accepts(citing, slots, slot, accepts):
    named, elements = refused(citing, **slots)
    assert named == slot and (elements == accepts if accepts is not None else elements)
    if slots != {"response_object_determiner": ["no", "every"]}:     # one more than its things
        test_a_slot_is_listed_with_what_its_refusal_names(citing, {k.replace("_", " "): v for k, v in slots.items()})


def test_a_verb_beside_a_setting_s_determiner_is_refused_naming_the_second_act(citing):
    slots = of("setting_thing", determiner="no")
    with pytest.raises(Refused) as why:
        composed(citing, **slots)
    assert why.value.names == ["form slot:response verb", "form slot:second verb"]
    form = {**FORM, **{k.replace("_", " "): v for k, v in slots.items()}}
    assert listed(citing, form)["response verb"].accepts == []


@pytest.mark.parametrize("before", [{}, IN, IDEA, {**IDEA, "condition_negation": "not"}], ids=["none", "in", "idea", "not"])
@pytest.mark.parametrize("base, slots", [
    ("condition_thing", IN), ("condition_thing", IDEA), ("condition_thing", {**IDEA, "condition_negation": "not"}),
    ("condition_owner", {**IDEA, "condition_owner": "roadmap"}),
    ("condition_owner", {**IN, "condition_owner": "roadmap"}),
    ("second_condition_thing", {"second_condition_thing": "item", "second_condition_value": "low",
                                "second_condition_attribute": "status"}),
    ("trigger_object", {}), ("response_object", {}), ("response_object", {"response_object": "note"}),
    ("response_object", {"response_negation": "not"}), ("response_owner", {"response_owner": "roadmap"}),
    ("setting_thing", SET), ("setting_owner", {**SET, "setting_owner": "roadmap"}),
    ("refusal_object", REFUSE), ("refusal_owner", {**REFUSE, "refusal_owner": "roadmap"}),
])
def test_each_element_a_slot_is_listed_with_is_composed(citing, before, base, slots):
    """No element listed gives a line the language refuses, whose refusal would name no slot."""
    if base.startswith("condition" if before else "second"):
        return      # a first condition is the slots' own, and a second needs one before it
    slots, bad = {**before, **slots}, []
    form = {k.replace("_", " "): v for k, v in {**FORM, **slots}.items() if v is not None}
    name = base.replace("_", " ")
    tries = [{name + " determiner": d} for d in listed(citing, form)[name + " determiner"].accepts]
    for relation in listed(citing, form)[name + " relation"].accepts:
        related = listed(citing, {**form, name + " relation": relation})[name + " related thing"].accepts
        tries += [{name + " relation": relation, name + " related thing": other} for other in related]
    tries += [{name + " whose value": "idea", name + " whose attribute": "status"}] * bool(
        listed(citing, form)[name + " whose value"].accepts)
    for one in tries:
        try:
            composed(citing, **{k.replace(" ", "_"): v for k, v in {**slots, **one}.items()})
        except Refused as why:
            bad.append((one, str(why)))
    assert not bad, "\n".join(map(str, bad))


@pytest.mark.parametrize("form, slot, accepts, necessity", [
    ({}, "trigger object determiner", [], "optional"),                  # nothing until its thing is held
    ({"trigger object": "roadmap"}, "trigger object determiner", ["a", "no", "one"], "optional"),
    ({"trigger object": "roadmap"}, "trigger object relation", ["conform", "have"], "optional"),
    ({"trigger object": "roadmap", "response object": "roadmap"}, "response object determiner", NAMED, "optional"),
    ({"response object": "item"}, "response object whose value", VALUES, "optional"),
    ({"response object": "item", "response object whose attribute": "value"}, "response object whose value",
     ["`high`", "`low`"], "required"),
    ({"response object": "item", "response object relation": "in"}, "response object related thing", ["epic"], "required"),
    ({"response object": "item", "response object relation": "in"}, "response object whose value", [], "optional"),
    ({"response object": "item", "response owner": "roadmap"}, "response owner relation", ["have"], "optional"),
    ({"response object": "item", "response owner": "roadmap"}, "response owner determiner", ["a", "every", "no", "one"],
     "optional"),
    ({"response object": "item", "response owner": "roadmap"}, "response object determiner",
     ["a", "every", "no", "one", "the", "two"], "optional"),
])
def test_a_slot_is_listed(citing, form, slot, accepts, necessity):
    got = listed(citing, form)[slot]
    assert (got.accepts, got.necessity) == (accepts, necessity)

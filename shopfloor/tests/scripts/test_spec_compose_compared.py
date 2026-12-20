"""spec_compose and spec_compose_slots of a condition's comparison and of a response object's order (i1752), beyond
composition's scenarios: each comparison and each order composed and using its construct, each slot refused and listed
with what it accepts, and every element listed composed to a line the language reads, over a context whose items have
values in an order and whose epics hold them."""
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

ITEM = "object item\n  attributes: status: idea | low; value: low | high\n"
KINDS = ("object item\n  attributes: status: idea | low; value: low < high; size: small < large < huge\n")
EPICS = ("object epic\n  attributes: size: small < large < huge; rank: first < last\n  relations: holds → item (many)\n\n"
         "object note\n  attributes: value: high < low\n\nobject roadmap\n  relations: has → item (many)\n")
WORDS = ("- **epic** (noun) → object epic. Items under one aim. Plural: epics.\n"
         "- **note** (noun) → object note. Words kept about the work. Plural: notes.\n"
         "- **size** (attribute) → attribute item.size. How much work an item is.\n"
         "- **size** (attribute) → attribute epic.size. How much work an epic is.\n"
         "- **rank** (attribute) → attribute epic.rank. Which epic goes first.\n"
         "- **value** (attribute) → attribute note.value. What a note is worth.\n")
TAIL = "when the person shows a roadmap, the epics service shall return "
SHOWN = "W" + TAIL[1:]
NUMBERS = sorted(["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"])
COUNTS = ["at least", "at most", "exactly", "fewer than", "more than"]
EVERY_ONE = sorted([*COUNTS, "after", "before", "none of", "one of"])
IDEA = {"condition_thing": "item", "condition_value": "idea"}


def of(slot, **picks):
    return {"%s_%s" % (slot, name): held for name, held in picks.items()}


def when(comparison, thing="item", **slots):
    return {"condition_thing": thing, "condition_comparison": comparison, **of("condition", **slots)}


def order(attribute="size", direction="ascending", thing="item", **slots):
    return {"response_object": thing, **of("response_object", order_attribute=attribute, order_direction=direction),
            **slots}


@pytest.fixture(scope="module")
def sized(tmp_path_factory):
    """test_spec_compose's context with an item and an epic that holds items, each with a size of one value order."""
    repo = tmp_path_factory.mktemp("sized")
    lay = layout.located(repo)
    assert ITEM in MODEL and "object roadmap\n" in MODEL
    model = MODEL.replace(ITEM, KINDS).replace("object roadmap\n", EPICS)
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), model),
                       (lay.vocabulary / "tickets.md", TERMS + WORDS)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return repo


@pytest.mark.parametrize("slots, line", [
    (when("one of", value=["idea", "low"], attribute="status"), "the status of an item is one of `idea` or `low`, | the item."),
    (when("none of", value=["small", "large", "huge"]),
     "the size of an item is not `small`, `large` or `huge`, | the item."),
    (when("after", compared_thing="item", attribute="size"),
     "the size of an item is after the size of another item, | the item."),
    (when("before", compared_thing="epic"), "the size of an item is before the size of an epic, | the item."),
    (when("after", compared_thing="epic", negation="not"),
     "the size of an item is not after the size of an epic, | the item."),
    (when("after", thing="bug", compared_thing="item", attribute="value"),
     "the value of a bug is after the value of an item, | the item."),
    ({**when("after", compared_thing="epic"), "condition_owner": "roadmap", "response_object": "epic"},
     ("the size of the item of a roadmap is after the size of an epic, when the person shows the roadmap, the epics "
      "service shall return the epic.")),
    ({**IDEA, **{"second_" + k: v for k, v in when("after", compared_thing="item", attribute="size").items()},
      "second_condition_thing_determiner": "another"},
     "the status of an item is `idea` and the size of another item is after the size of the item, | the item."),
    (when("more than", count="ten"), "the number of items is more than ten, | an item."),
    (when("fewer than", thing="roadmap", count="two"), "the number of roadmaps is less than two, | an item."),
    (when("exactly", count="one"), "the number of items is one, | an item."),
    (when("at most", count="`limit`"), "the number of items is at most `limit`, | an item."),
    ({**when("at least", count="two"), "condition_thing_whose_value": "idea"},
     "the number of items whose status is `idea` is at least two, | an item."),
    ({**when("at least", count="two"), **of("condition_thing", relation="in", related_thing="epic")},
     "the number of items that are in an epic is at least two, | an item."),
    (when("at least", count="two", owner="roadmap"), "the number of items of a roadmap is at least two, | an item."),
    (when("at least", count="two", container="epic"), "at least two items are in an epic, | an item."),
    (when("more than", thing="epic", count="three", member="item"), "more than three epics hold an item, | an item."),
    (when("exactly", count="one", state="stall"), "exactly one item stalls, | an item."),
])
def test_a_comparison_is_composed(sized, slots, line):
    assert composed(sized, **slots) == "While " + line.replace("| ", TAIL)


@pytest.mark.parametrize("slots, line", [
    (order(response_object_determiner="every"), "every item, ordered by size, in ascending order."),
    (order("value", "descending", response_object_determiner="every", response_object_whose_value="idea"),
     "every item whose status is `idea`, ordered by value, in descending order."),
    (order(response_object_determiner="every", response_owner="roadmap"),
     "every item of the roadmap, ordered by size, in ascending order."),
    (order("value", thing="epic"), "an epic, ordered by value, in ascending order."),
    ({**when("before", compared_thing="epic"), **order("value", thing="epic")},
     "the epic, ordered by value, in ascending order."),
    (order("value", thing="epic", **of("response_object", relation="hold", related_thing="item")),
     "an epic that holds an item, ordered by value, in ascending order."),
    (order("rank", thing="epic", response_object_determiner="every"),     # by size it would read of its items too
     "every epic, ordered by rank, in ascending order."),
    ({**order(response_object_determiner="every"), "second_verb": "keep", "second_object": "note"},
     "every item, ordered by size, in ascending order, and keep a note."),
    (order(["size"], ["ascending"], ["item", "note"], response_object_determiner=["every"]),
     "every item, ordered by size, in ascending order, and a note."),
])
def test_an_order_is_composed(sized, slots, line):
    assert composed(sized, **slots).endswith("shall return " + line)


@pytest.mark.parametrize("slots, code", [
    (when("one of", value=["small", "large"]), "value-set"), (when("none of", value=["small", "large"]), "value-set"),
    (when("after", compared_thing="epic"), "value-compare"), (when("before", compared_thing="epic"), "value-compare"),
    *((when(word, count="two"), "number-of") for word in COUNTS),
    *((when(word, count="two", container="epic"), "count") for word in COUNTS),
    (order("value", thing="epic"), "order-by"), (order(response_object_determiner="every"), "order-by-every"),
])
def test_a_slot_uses_its_construct(sized, slots, code):
    form = {**FORM, **{k.replace("_", " "): v for k, v in slots.items()}}
    tree = spec_compose.compose(sized, json.dumps(form)).tree
    assert uses(next(e for e in CONSTRUCTS if e["code"] == code), tree, {}), tree


@pytest.mark.parametrize("slots, slot, accepts", [
    (when("above", count="two"), "condition comparison", EVERY_ONE),
    (when("", count="two"), "condition comparison", EVERY_ONE),
    (when(None, count="two"), "condition comparison", COUNTS),
    (when(None, compared_thing="item"), "condition comparison", ["after", "before"]),
    (when(None, value=["idea", "low"]), "condition comparison", ["none of", "one of"]),
    (when("one of", container="epic"), "condition comparison", COUNTS),
    (when("after", thing="roadmap", compared_thing="item"), "condition thing", ["bug", "epic", "item", "note", "response"]),
    (when("one of", value=["idea", "low"], negation="not"), "condition comparison", ["after", "before"]),
    ({**when("more than", count="two"), "condition_thing_determiner": "every"}, "condition comparison",
     ["after", "before", "none of", "one of"]),
    (when("one of", value="small"), "condition value", ["`huge`", "`large`"]),
    (when("one of", value=["small", "small"]), "condition value", ["`huge`", "`large`"]),
    (when("one of", value=["small", "fast"]), "condition value", ["`huge`", "`large`"]),
    (when("one of", value=["idea", "low", "high"]), "condition value", []),
    (when("one of"), "condition value", ["`high`", "`huge`", "`idea`", "`large`", "`low`", "`small`"]),
    (when("one of", value=["small", "large"], count="two"), "condition count", []),
    (when("one of", value=["small", "large"], attribute="status"), "condition value", ["`idea`", "`low`"]),
    (when("one of", value=["small", "large"], compared_thing="item"), "condition compared thing", []),
    (when("after", compared_thing="item"), "condition attribute", ["size", "value"]),
    (when("after", attribute="status", compared_thing="item"), "condition attribute", ["size", "value"]),
    (when("after", compared_thing="roadmap"), "condition compared thing", ["bug", "epic", "item"]),
    (when("after", attribute="value", compared_thing="note"), "condition compared thing", ["bug", "item"]),
    (when("after", compared_thing="epic", value="idea"), "condition value", []),
    (when("more than"), "condition count", sorted([*NUMBERS, spec_compose.ANY])),
    (when("more than", count="`limit`", container="epic"), "condition count", NUMBERS),
    (when("more than", count="two", value="idea"), "condition value", []),
    (order(), "response object determiner", ["every"]),
    (order("status", response_object_determiner="every"), "response object order attribute", ["size", "value"]),
    (order("size", response_object_determiner="no"), "response object order attribute", []),
    (order("status", thing="epic", response_object_determiner="a"), "response object order attribute", ["size", "value"]),
    (order("size", thing="epic", response_object_determiner="every"), "response object order attribute", ["rank"]),
    (order(None, response_object_determiner="every"), "response object order attribute", ["size", "value"]),
    (order("size", None, response_object_determiner="every"), "response object order direction",
     ["ascending", "descending"]),
    (order("size", "up", response_object_determiner="every"), "response object order direction",
     ["ascending", "descending"]),
    (order(response_object_determiner="every", response_negation="not"), "response object order attribute", []),
    (order(thing=None, response_object_determiner=None), "response object", None),
])
def test_a_slot_is_refused_and_listed_with_what_it_accepts(sized, slots, slot, accepts):
    named, elements = refused(sized, **slots)
    assert named == slot and (elements == sorted(accepts, key=lambda a: a.strip("`")) if accepts is not None else elements)
    test_a_slot_is_listed_with_what_its_refusal_names(sized, {k.replace("_", " "): v for k, v in slots.items()})


@pytest.mark.parametrize("form, slot, accepts, necessity", [
    ({}, "condition comparison", EVERY_ONE, "optional"),
    ({}, "condition count", [], "optional"),                              # nothing until a comparison takes it
    ({}, "second condition comparison", [], "optional"),                  # nothing until its thing is held
    ({"condition thing": "epic"}, "condition comparison", EVERY_ONE, "optional"),
    ({"condition attribute": "status", "condition thing": "item"}, "condition comparison", ["none of", "one of"], "optional"),
    ({"condition thing": "item", "condition comparison": "after"}, "condition compared thing", ["bug", "epic", "item"],
     "required"),
    ({"condition thing": "item", "condition comparison": "after"}, "condition value", [], "optional"),
    ({"condition thing": "item", "condition comparison": "more than"}, "condition count",
     sorted([*NUMBERS, spec_compose.ANY]), "required"),
    ({"condition thing": "item", "condition comparison": "more than"}, "condition container", ["epic"], "optional"),
    ({"condition comparison": "more than"}, "condition thing", None, "required"),
    ({}, "response object order attribute", [], "optional"),              # nothing until its thing is held
    ({"response object": "item"}, "response object order attribute", ["size", "value"], "optional"),
    ({"response object": "epic", "response object determiner": "a"}, "response object order attribute", ["size", "value"],
     "optional"),
    ({"response object": "item", "response object order attribute": "size"}, "response object order direction",
     ["ascending", "descending"], "required"),
])
def test_a_slot_is_listed(sized, form, slot, accepts, necessity):
    got = listed(sized, form)[slot]
    assert got.necessity == necessity and (got.accepts == accepts if accepts is not None else "roadmap" in got.accepts)


@pytest.mark.parametrize("before", [{}, IDEA], ids=["none", "idea"])
@pytest.mark.parametrize("picks", [
    {}, {"owner": "roadmap"}, *({"thing_determiner": d} for d in (
        "a", "the", "no", "every", "another", "different", "one", "two")),
    *({"owner": "roadmap", "owner_determiner": d} for d in ("a", "no", "every", "one")),
    {"thing_whose_value": "idea"}, {"thing_relation": "in", "thing_related_thing": "epic"}], ids=str)
def test_each_comparison_a_slot_is_listed_with_is_composed(sized, before, picks):
    """No comparison listed gives a line the language refuses, whose refusal would name no slot."""
    nth = "second condition " if before else "condition "
    form = {**FORM, **{k.replace("_", " "): v for k, v in before.items()}, nth + "thing": "item",
            **{nth + k.replace("_", " "): v for k, v in picks.items()}}
    if listed_unfit(sized, form, nth, picks):
        return      # a determiner the thing does not take there
    bad = []
    for comparison in listed(sized, form)[nth + "comparison"].accepts:
        one = {**form, nth + "comparison": comparison}
        tries = [{nth + "value": ["idea", "low"]}] if comparison.endswith(" of") else [
            {nth + "count": "two"}, {nth + "count": "two", nth + "container": "epic"}] if comparison in COUNTS else [
            {nth + "compared thing": other, nth + "attribute": "size"}
            for other in listed(sized, {**one, nth + "attribute": "size"})[nth + "compared thing"].accepts]
        assert tries
        for more in tries:
            try:
                composed(sized, **{k.replace(" ", "_"): v for k, v in {**one, **more}.items()})
            except Refused as why:
                bad.append((comparison, more, str(why)))
    assert not bad, "\n".join(map(str, bad))


def listed_unfit(sized, form, nth, picks):
    slots = listed(sized, form)
    return any(held not in slots[nth + k.replace("_", " ")].accepts for k, held in picks.items() if "determiner" in k)


@pytest.mark.parametrize("before", [{}, when("after", compared_thing="epic")], ids=["none", "named"])
@pytest.mark.parametrize("thing", ["item", "epic"])
@pytest.mark.parametrize("owner", [None, "roadmap"])
def test_each_order_a_slot_is_listed_with_is_composed(sized, before, thing, owner):
    form = {**FORM, **{k.replace("_", " "): v for k, v in before.items()}, "response object": thing}
    if owner and thing == "item":
        form["response owner"] = owner
    bad = []
    for determiner in [None, *listed(sized, form)["response object determiner"].accepts]:
        one = {**form, **({"response object determiner": determiner} if determiner else {})}
        for attribute in listed(sized, one)["response object order attribute"].accepts:
            two = {**one, "response object order attribute": attribute, "response object order direction": "ascending"}
            if listed(sized, two)["response object determiner"].necessity == "required":
                continue        # "every" to be given
            try:
                composed(sized, **{k.replace(" ", "_"): v for k, v in two.items()})
            except Refused as why:
                bad.append((determiner, attribute, str(why)))
    assert not bad, "\n".join(map(str, bad))

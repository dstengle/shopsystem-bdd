"""spec_compose: a requirement composed from a line form (i1741), beyond composition's scenarios: a condition by a state,
a value two attributes share, a thing of a kind above, "the request" of a response, a verb that takes no object, and
each slot refused naming what it accepts; and (i1745), over a wider context, the refusal, setting, negation, second act,
owner and parameter slots, alone and together."""
import json

import pytest
import spec_compose
import spec_grammar4
import spec_modules
from plumbing import layout
from plumbing.shop_refused import Refused

INDEX = ("---\nid: bounded-context/example.org/fixture/composed\nkind: bounded-context\ntitle: Composed\n"
         "language: codified-2\nimports: [request]\n---\n\n# Composed\n")
MODEL = """---
id: module/example.org/fixture/tickets
kind: module
imports: []
---

# Tickets

## Purpose

Items and the roadmap.

```model
object item
  attributes: status: idea | low; value: low | high
  relations: waits on → item (many)

object bug kind of item

object roadmap

service epics
  operation show(roadmap)  outcomes: done
  operation rest()  outcomes: done

actor the person kind of agent
```
"""
TERMS = """---
id: vocabulary/example.org/fixture/tickets
kind: vocabulary
module: tickets
---

# The words of tickets

## Terms

- **the person** (proper noun) → actor the person. The human who runs the tools.
- **item** (noun) → object item. Work to do. Plural: items.
- **bug** (noun) → object bug. An item that mends a fault. Plural: bugs.
- **status** (attribute) → attribute item.status. Where an item is.
- **value** (attribute) → attribute item.value. What an item is worth.
- **stall** (verb, state) → relation item.waits on. The item waits. Forms: stalls, stalled. Frame: <from> stalls.
- **roadmap** (noun) → object roadmap. The items in their order. Plural: roadmaps.
- **show** (verb, action) → operation epics.show. Forms: shows, shown. Frame: <actor> shows <roadmap>.
- **rest** (verb, action) → operation epics.rest. Forms: rests, rested. Frame: <actor> rests.
- **the epics service** (proper noun) → service epics.
"""
FORM = {"trigger actor": "the person", "trigger verb": "show", "trigger object": "roadmap",
        "response service": "the epics service", "response verb": "return", "response object": "item"}
TAIL = "hen the person shows a roadmap, the epics service shall return "


@pytest.fixture(scope="module")
def root(tmp_path_factory):
    repo = tmp_path_factory.mktemp("composed")
    lay = layout.located(repo)
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), MODEL),
                       (lay.vocabulary / "tickets.md", TERMS)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return repo


def composed(root, **slots):
    """The line of FORM with `slots` (an underscore a space), one set to None left out; it reads back as its tree."""
    form = {**FORM, **{k.replace("_", " "): v for k, v in slots.items()}}
    made = spec_compose.compose(root, json.dumps({k: v for k, v in form.items() if v is not None}))
    assert spec_grammar4.parse(root, made.requirement).tree == made.tree
    return made.requirement


def refused(root, **slots):
    """(the slot named, the elements it accepts) of the refusal of FORM with `slots`."""
    with pytest.raises(Refused) as why:
        composed(root, **slots)
    slot, *elements = why.value.names
    assert all(name.split(":", 1)[1] in str(why.value) for name in why.value.names)
    return slot.removeprefix("form slot:"), [e.removeprefix("element:") for e in elements]


@pytest.mark.parametrize("slots, line", [
    ({}, "W" + TAIL + "an item."),
    ({"condition_thing": "item", "condition_value": "idea"},
     "While the status of an item is `idea`, w" + TAIL + "the item."),
    ({"condition_thing": "item", "condition_attribute": "value", "condition_value": "`low`"},
     "While the value of an item is `low`, w" + TAIL + "the item."),
    ({"condition_thing": "bug", "condition_value": "high"},
     "While the value of a bug is `high`, w" + TAIL + "an item."),
    ({"condition_thing": "item", "condition_state": "stall"}, "While an item stalls, w" + TAIL + "the item."),
    ({"trigger_verb": "rest", "trigger_object": None}, "When the person rests, the epics service shall return an item."),
])
def test_a_form_is_composed(root, slots, line):
    assert composed(root, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    ({"trigger_actor": "the driver"}, "trigger actor", ["the person"]),
    ({"trigger_actor": None}, "trigger actor", ["the person"]),
    ({"trigger_verb": "return"}, "trigger verb", ["rest", "show", "start"]),
    ({"trigger_object": "item"}, "trigger object", ["roadmap"]),
    ({"trigger_object": None}, "trigger object", ["roadmap"]),
    ({"trigger_verb": "rest"}, "trigger object", []),
    ({"response_service": "the person"}, "response service", ["the epics service"]),
    ({"condition_value": "idea"}, "condition thing", ["bug", "item", "response"]),     # the request pack's
    ({"condition_thing": "item"}, "condition value", ["`high`", "`idea`", "`low`"]),
    ({"condition_thing": "item", "condition_value": "low"}, "condition attribute", ["status", "value"]),
    ({"condition_thing": "item", "condition_attribute": "status", "condition_value": "high"},
     "condition value", ["`idea`", "`low`"]),
    ({"condition_thing": "item", "condition_state": "show"}, "condition state", ["stall"]),
    ({"condition_thing": "item", "condition_state": "stall", "condition_value": "idea"}, "condition value", []),
    # a blank slot is one the form has, holding nothing: never taken as left out
    ({"condition_thing": "", "condition_value": ""}, "condition thing", ["bug", "item", "response"]),
    ({"condition_thing": " "}, "condition thing", ["bug", "item", "response"]),
    ({"condition_thing": "item", "condition_value": ""}, "condition value", ["`high`", "`idea`", "`low`"]),
    ({"condition_thing": "item", "condition_attribute": "", "condition_value": "idea"},
     "condition attribute", ["status", "value"]),
    ({"condition_thing": "item", "condition_value": "idea", "condition_state": ""}, "condition state", ["stall"]),
    ({"trigger_verb": "rest", "trigger_object": ""}, "trigger object", []),
])
def test_a_slot_is_refused_naming_what_it_accepts(root, slots, slot, accepts):
    assert refused(root, **slots) == (slot, accepts)


WIDER = {"tickets": (("  relations: waits on → item (many)", "  relations: waits on → item (many); has → note (many)"),
                     ("object roadmap\n", ("object note\n\nobject roadmap\n  attributes: heading\n"
                                           "  relations: has → item (many)\n")),
                     ("show(roadmap)", "show(roadmap, heading, size: wide | narrow, note, draft (flag))")),
         "terms": (("- **roadmap** (noun)",
                    ("- **note** (noun) → object note. What is said of an item. Plural: notes.\n"
                     "- **heading** (attribute) → attribute roadmap.heading. What a roadmap is called.\n"
                     "- **roadmap** (noun)")),)}


def _changed(text, changes):
    for old, new in changes:
        assert old in text
        text = text.replace(old, new)
    return text


@pytest.fixture(scope="module")
def wide(tmp_path_factory):
    """`root`'s context with an item's notes, a roadmap's items and heading, and a show of four parameters (i1745)."""
    repo = tmp_path_factory.mktemp("wider")
    lay = layout.located(repo)
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, "tickets"), _changed(MODEL, WIDER["tickets"])),
                       (lay.vocabulary / "tickets.md", _changed(TERMS, WIDER["terms"]))):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return repo


SHOWN = "When the person shows a roadmap, the epics service shall "
NO_ACT = {"response_verb": None, "response_object": None}
REFUSES = {**NO_ACT, "refusal_object": "roadmap", "refusal_reason": "no items"}


@pytest.mark.parametrize("slots, line", [
    (REFUSES,
     ("If the person shows a roadmap, then the epics service shall refuse the request and name the roadmap and "
      "the `no items` reason.")),
    ({**REFUSES, "refusal_object": ["roadmap", "bug"], "refusal_owner": [None, "roadmap"], "refusal_reason": None},
     ("If the person shows a roadmap, then the epics service shall refuse the request and name the roadmap and the bug "
      "of the roadmap.")),
    ({**REFUSES, "refusal_object": "bug", "refusal_owner": "roadmap"},
     ("If the person shows a roadmap, then the epics service shall refuse the request and name the bug of the roadmap "
      "and the `no items` reason.")),
    ({**REFUSES, "parameter": "size", "refusal_object": "size"},
     ("If the person shows a roadmap with a size, then the epics service shall refuse the request and name the size "
      "and the `no items` reason.")),
    ({**NO_ACT, "setting_thing": "item", "setting_owner": "roadmap", "setting_value": "idea"},
     SHOWN + "set the status of the item of the roadmap to `idea`."),
    ({**NO_ACT, "setting_thing": "item", "setting_value": "high", "response_negation": "not",
      "second_verb": "return", "second_object": "item"},
     SHOWN + "not set the value of an item to `high` and return the item."),
    ({"response_negation": "not", "second_verb": "keep", "second_object": "note", "second_owner": "item"},
     SHOWN + "not return an item and keep the note of the item."),
    ({"condition_thing": "item", "condition_owner": "roadmap", "condition_value": "idea"},
     ("While the status of the item of a roadmap is `idea`, when the person shows the roadmap, the epics service shall "
      "return the item.")),
    ({"condition_thing": "item", "condition_owner": "roadmap", "condition_state": "stall"},
     "While the item of a roadmap stalls, when the person shows the roadmap, the epics service shall return the item."),
    ({"parameter": "size", "parameter_value": "`wide`"},
     "When the person shows a roadmap with the size `wide`, the epics service shall return an item."),
    ({"parameter": "heading"}, "When the person shows a roadmap with a heading, the epics service shall return an item."),
    ({"parameter": "draft"}, "When the person shows a roadmap with the draft, the epics service shall return an item."),
    ({"parameter": "note", "parameter_value": "note", "parameter_owner": "item"},
     "When the person shows a roadmap with the note of an item, the epics service shall return the item."),
    ({"condition_thing": "item", "condition_owner": "roadmap", "condition_value": "idea", "parameter": "heading",
      "parameter_owner": "roadmap"},
     ("While the status of the item of a roadmap is `idea`, when the person shows the roadmap with the heading of the "
      "roadmap, the epics service shall return the item.")),
])
def test_a_wider_form_is_composed(wide, slots, line):
    assert composed(wide, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    ({"response_owner": "note"}, "response owner", ["roadmap"]),
    ({"trigger_owner": "item"}, "trigger owner", []),
    ({"condition_owner": "roadmap"}, "condition thing", ["bug", "item", "response"]),
    ({"parameter": "tier"}, "parameter", ["draft", "heading", "note", "size"]),
    ({"parameter_value": "wide"}, "parameter", ["draft", "heading", "note", "size"]),
    ({"parameter": "size", "parameter_value": "tall"}, "parameter value", ["`narrow`", "`wide`"]),
    ({"parameter": "draft", "parameter_value": "yes"}, "parameter value", []),
    ({"parameter": "note"}, "parameter value", ["note"]),
    ({"parameter": "heading", "parameter_value": ""}, "parameter value", [spec_compose.ANY]),
    ({"parameter": "heading", "parameter_value": "idea"}, "parameter value", [spec_compose.ANY]),     # a value's word
    ({"parameter": "heading", "parameter_owner": "item"}, "parameter owner", ["roadmap"]),
    ({"parameter": "heading", "parameter_value": "x", "parameter_owner": "roadmap"}, "parameter owner", []),
    ({"response_negation": "never"}, "response negation", ["not"]),
    ({**NO_ACT, "setting_thing": "item"}, "setting value", ["`high`", "`idea`", "`low`"]),
    ({**NO_ACT, "setting_thing": "item", "setting_value": "low"}, "setting attribute", ["status", "value"]),
    ({**NO_ACT, "setting_value": "low"}, "setting thing", ["bug", "item", "response"]),
    ({"second_verb": "show"}, "second object", ["roadmap"]),
    ({**REFUSES, "response_negation": "not"}, "response negation", []),
    ({**REFUSES, "second_verb": "return"}, "second verb", []),
    ({**REFUSES, "refusal_reason": ""}, "refusal reason", [spec_compose.ANY]),
    ({**REFUSES, "refusal_reason": "a `b` c"}, "refusal reason", [spec_compose.ANY]),
    ({**REFUSES, "refusal_owner": "item"}, "refusal owner", []),
])
def test_a_wider_slot_is_refused_naming_what_it_accepts(wide, slots, slot, accepts):
    assert refused(wide, **slots) == (slot, accepts)


@pytest.mark.parametrize("verb, names", [
    ("return", ["form slot:response verb", "form slot:second verb"]),
    ("keep", ["form slot:response verb", "form slot:second verb"]),
    ("show", ["form slot:response verb", "form slot:second verb"]),
    ("item", ["form slot:response verb"]),     # no verb, so no act to add
])
def test_a_verb_beside_a_setting_is_refused_naming_the_second_act(wide, verb, names):
    with pytest.raises(Refused) as why:
        composed(wide, setting_thing="item", setting_value="idea", response_verb=verb)
    assert why.value.names == names
    assert all(name.split(":", 1)[1] in str(why.value) for name in names)


@pytest.mark.parametrize("slots", [
    {"response_object": "request"}, {"response_object": None}, {"response_object": "item"},
    {"response_object": "request", "second_verb": "name", "second_object": "roadmap"},
    {"response_object": None, "refusal_object": "roadmap"}])
def test_refuse_as_the_response_verb_is_refused_naming_the_refusal_slot(wide, slots):     # r49, i1766
    assert refused(wide, response_verb="refuse", **slots) == ("refusal object", [])


def test_a_refusal_names_no_parameter_of_another_request_and_no_bare_reason(wide):
    _, accepts = refused(wide, **{**REFUSES, "refusal_object": None})
    assert {"roadmap", "item", "the person", "heading", "size"} <= set(accepts) and "reason" not in accepts
    _, accepts = refused(wide, **{**REFUSES, "trigger_verb": "rest", "trigger_object": None, "refusal_object": None})
    assert "heading" not in accepts


def test_a_null_slot_is_one_left_out():
    form = {"condition thing": None, "condition value": "", "trigger verb": "rest"}
    assert spec_compose.read(json.dumps(form)) == {"condition value": "", "trigger verb": "rest"}


@pytest.mark.parametrize("text, said", [
    ("{", "no JSON"), ("[]", "no JSON object"), ('{"verb": "show"}', "no slot verb"),
    ('{"trigger verb": ["show"]}', "trigger verb holds no text")])
def test_a_text_that_is_no_line_form_is_refused(text, said):
    with pytest.raises(Refused, match=said):
        spec_compose.read(text)

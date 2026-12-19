"""spec_compose: a requirement composed from a line form (i1741), beyond composition's scenarios: a condition by a state,
a value two attributes share, a thing of a kind above, "the request" of a response, a verb that takes no object, and
each slot refused naming what it accepts."""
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
    ({"response_verb": "refuse", "response_object": "request"},
     "When the person shows a roadmap, the epics service shall refuse the request."),
    ({"trigger_verb": "rest", "trigger_object": None}, "When the person rests, the epics service shall return an item."),
])
def test_a_form_is_composed(root, slots, line):
    assert composed(root, **slots) == line


@pytest.mark.parametrize("slots, slot, accepts", [
    ({"trigger_actor": "the driver"}, "trigger actor", ["the person"]),
    ({"trigger_actor": None}, "trigger actor", ["the person"]),
    ({"trigger_verb": "return"}, "trigger verb", ["rest", "show"]),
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


def test_a_null_slot_is_one_left_out():
    form = {"condition thing": None, "condition value": "", "trigger verb": "rest"}
    assert spec_compose.read(json.dumps(form)) == {"condition value": "", "trigger verb": "rest"}


@pytest.mark.parametrize("text, said", [
    ("{", "no JSON"), ("[]", "no JSON object"), ('{"verb": "show"}', "no slot verb"),
    ('{"trigger verb": ["show"]}', "trigger verb holds no text")])
def test_a_text_that_is_no_line_form_is_refused(text, said):
    with pytest.raises(Refused, match=said):
        spec_compose.read(text)

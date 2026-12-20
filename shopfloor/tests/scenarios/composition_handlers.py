"""Handlers of features/composition.feature (i1741, i1743, i1745, i1749, i1751, i1755, i1756), each a
`work_queue_world.local` that takes only a step of that feature. The world is the smallest context importing the request
pack whose words the line forms use: the module `tickets` with an item whose status and size have values, an epic whose
title has none, the roadmap, which has epics, and a board (a kind of roadmap), whose pace has values; the epics service,
which shows the roadmap under a heading, closes it and joins an item to it, the desk service, which closes an item,
drafts an epic and prunes one, the driver, the person, the only one who prunes, and a session, an object that is a kind
of agent.

The Givens say only what the world is; the When composes the group's line form (`FORMS`) with `spec compose --json`, or
lists its slots with `spec slots --json`; in g10 it parses, with `spec parse`, the line the form composes. The Thens of
a composition read its response against what `spec parse` says of the line the form is to give (`LINES`): its tree is the
tree t1, its logical form the logical form l2, its While clause the precondition p1, its refusal the service's acts of
the logical form (`REFUSAL`); a construct it uses is told in its tree as `spec constructs` tells it. In g3 the form slot
f1 is the trigger object, which holds an item: the verb show takes a roadmap (e1) or a board (e2), and no epic (e3).
In g17 the response object holds the roadmap e1 and the epic e2; in g18 the parameter slots p1 and p2 give the show's
heading and its scale, and in g19 the missing parameter slot m1 its heading. In g20 the refusal names the roadmap and
no reason. In g24 the trigger second object s1 holds the roadmap r2 the item is joined to.

`LISTED` says which slot, necessity and element each name of g4 and g5 is. In g4 the form holds nothing: no slot is
named f3, and no slot accepts the title e3, an attribute with no values. In g5 its condition attribute holds the status
e1, which admits its own values e2 and e3 and not the size's e4. In g13 and g14 the condition (and the setting) thing
holds the item m1, which admits its own status and `ready` and not the roadmap's pace `quick`. In g15 the response
service holds the epics service m1, whose operations are show, close and join; draft is the desk's; in g16 the response
verb also holds its close m1, which takes a roadmap or a board, and the item is the desk's close's: the slots of the
trigger and of a refusal accept these still, so `absent` names the one slot that may not. In g21 the trigger slot t1 is
the trigger actor, which accepts the session a1; in g22 and g23 it holds it, and the session shows and closes (m1, m2)
and never prunes (m3). In g25 the trigger verb f1 holds the epics' join m1, whose frame takes a roadmap or a board after
`to`, and no epic."""
import json
import re
import sys

import model_constructs
import spec_modules
from model_constructs_table import CONSTRUCTS
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
STATE, TREE, MODULE = "composition", "composition tree", "tickets"
INDEX = ("---\nid: bounded-context/example.org/fixture/composed\nkind: bounded-context\ntitle: Composed\n"
         "language: codified-2\nimports: [request]\n---\n\n# Composed\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# Tickets\n\n## Purpose\n\n"
         "Items, epics and the roadmap.\n\n```model\nobject item\n  attributes: status: idea | ready; "
         "size: large | small\n\n"
         "object epic\n  attributes: title\n\nobject roadmap\n  attributes: pace: quick | slow\n"
         "  relations: has → epic (many)\n\n"
         "object board kind of roadmap\n\nservice epics\n  operation show(roadmap, heading, scale)  outcomes: done\n"
         "  operation close(roadmap)  outcomes: done\n  operation join(item, roadmap)  outcomes: done\n\n"
         "service desk\n  operation close(item)  outcomes: done\n"
         "  operation draft(epic)  outcomes: done\n  operation prune(epic)  outcomes: done\n\n"
         "object session kind of agent\n\n"
         "actor the person kind of agent\n\nactor the driver kind of agent\n```\n" % MODULE)
TERMS = ("---\nid: vocabulary/example.org/fixture/%s\nkind: vocabulary\nmodule: %s\n---\n\n# The words of %s\n\n"
         "## Terms\n\n"
         "- **the person** (proper noun) → actor the person. The human who runs the tools.\n"
         "- **the driver** (proper noun) → actor the driver. The session that runs a batch.\n"
         "- **item** (noun) → object item. Work to do. Plural: items.\n"
         "- **status** (attribute) → attribute item.status. Where an item is.\n"
         "- **size** (attribute) → attribute item.size. How much work an item is.\n"
         "- **epic** (noun) → object epic. Items under one aim. Plural: epics.\n"
         "- **title** (attribute) → attribute epic.title. What an epic is called.\n"
         "- **roadmap** (noun) → object roadmap. The epics in their order. Plural: roadmaps.\n"
         "- **board** (noun) → object board. A roadmap drawn in columns. Plural: boards.\n"
         "- **pace** (attribute) → attribute roadmap.pace. How fast a roadmap is worked through.\n"
         "- **close** (verb, action) → operation epics.close. Forms: closes, closed. Frame: <actor> closes <roadmap>.\n"
         "- **close** (verb, action) → operation desk.close. Forms: closes, closed. Frame: <actor> closes <item>.\n"
         "- **join** (verb, action) → operation epics.join. Forms: joins, joined. "
         "Frame: <actor> joins <item> to <roadmap>.\n"
         "- **draft** (verb, action) → operation desk.draft. Forms: drafts, drafted. Frame: <actor> drafts <epic>.\n"
         "- **prune** (verb, action) → operation desk.prune. Forms: prunes, pruned. Frame: the person prunes <epic>.\n"
         "- **session** (noun) → object session. One sitting of an agent. Plural: sessions.\n"
         "- **the desk service** (proper noun) → service desk.\n"
         "- **show** (verb, action) → operation epics.show. Forms: shows, shown. Frame: <actor> shows <roadmap>.\n"
         "- **the epics service** (proper noun) → service epics.\n" % (MODULE, MODULE, MODULE))
FORM = {"trigger actor": "the person", "trigger verb": "show", "trigger object": "roadmap",
        "response service": "the epics service", "response verb": "return", "response object": "roadmap"}
ASKED = {slot: FORM[slot] for slot in FORM if slot not in ("response verb", "response object")}
FORMS = {"g1": FORM,
         "g2": {"condition thing": "item", "condition value": "ready", **FORM},
         "g3": {**FORM, "trigger object": "item"},
         "g4": {},
         "g5": {"condition thing": "item", "condition attribute": "status"},
         "g6": {**FORM, "response negation": "not"},
         "g7": {**FORM, "second verb": "keep", "second object": "epic"},
         "g8": {**FORM, "response object": "epic", "response owner": "roadmap"},
         "g9": {**FORM, "parameter": "heading", "parameter value": "This autumn"},
         "g10": {"condition thing": "item", "condition value": "ready", **FORM},
         "g11": {**ASKED, "refusal object": "roadmap", "refusal reason": "roadmap not drawn"},
         "g12": {"condition thing": "item", "condition value": "idea", **ASKED,
                 "setting thing": "item", "setting attribute": "status", "setting value": "ready"},
         "g13": {"condition thing": "item"},
         "g14": {"condition thing": "item", "setting thing": "item"},
         "g15": {"response service": "the epics service"},
         "g16": {"response service": "the epics service", "response verb": "close"},
         "g17": {**FORM, "response object": ["roadmap", "epic"]},
         "g18": {**FORM, "parameter": "heading", "parameter value": "This autumn",
                 "second parameter": "scale", "second parameter value": "1:2"},
         "g19": {**FORM, "missing parameter": "heading"},
         "g20": {**ASKED, "refusal object": "roadmap"},
         "g21": {},
         "g22": {**FORM, "trigger actor": "session"},
         "g23": {"trigger actor": "session"},
         "g24": {**FORM, "trigger verb": "join", "trigger object": "item", "trigger second object": "roadmap"},
         "g25": {"trigger verb": "join"}}
LINE = "hen the person shows a roadmap, the epics service shall return the roadmap."
SHOWN = "When the person shows a roadmap, the epics service shall "
LINES = {"g1": "W" + LINE, "g2": "While the status of an item is `ready`, w" + LINE,
         "g6": SHOWN + "not return the roadmap.",
         "g7": SHOWN + "return the roadmap and keep an epic.",
         "g8": SHOWN + "return the epic of the roadmap.",
         "g9": "When the person shows a roadmap with the heading `This autumn`, the epics service shall return the "
               "roadmap.",
         "g10": "While the status of an item is `ready`, w" + LINE,
         "g11": "If the person shows a roadmap, then the epics service shall refuse the request and name the roadmap "
                "and the `roadmap not drawn` reason.",
         "g12": "While the status of an item is `idea`, when the person shows a roadmap, the epics service shall set "
                "the status of the item to `ready`.",
         "g17": SHOWN + "return the roadmap and an epic.",
         "g18": "When the person shows a roadmap with the heading `This autumn` and the scale `1:2`, the epics service "
                "shall return the roadmap.",
         "g19": "When the person shows a roadmap without a heading, the epics service shall return the roadmap.",
         "g20": "If the person shows a roadmap, then the epics service shall refuse the request and name the roadmap.",
         "g22": "When a session shows a roadmap, the epics service shall return the roadmap.",
         "g24": "When the person joins an item to a roadmap, the epics service shall return the roadmap."}
PARAMETERS = {"g9": r"_Request \(.*\(q_\w+ .*\(o_\w+_With \(o_\w+_P1 ",     # request-params as each group's line uses it
              "g18": r"_Request \(.*\(q_\w+ .*\(o_\w+_With \(o_\w+_P2 ",
              "g19": r"_Request \(.*\(q_\w+ .*\(o_\w+_Without \(o_\w+_A1 "}
REFUSAL = {"g11": ("refuse(", "name(", "roadmap not drawn"), "g20": ("refuse(", "name(")}
RECIPIENT = r"(?s)x2: item, x3: roadmap.*request\(e1, epics\.join, subject: x1, object: x2, to: x3\)"
SLOT, ACCEPTED, OTHER = "trigger object", {"e1": "roadmap", "e2": "board"}, "epic"
LISTED = {"g4": {"f1": "condition thing", "f2": "response object", "f3": "trigger value",
                 "f4": ("condition value", "optional"), "f5": ("trigger verb", "required"),
                 "e1": ("trigger actor", "the driver"), "e2": ("trigger object", "board"), "e3": "title"},
          "g5": {"e2": ("condition value", "`idea`"), "e3": ("condition value", "`ready`"), "e4": "`large`"},
          "g13": {"e1": ("condition attribute", "status"), "e2": ("condition value", "`ready`"), "e3": "`quick`"},
          "g14": {"e1": ("setting attribute", "status"), "e2": ("setting value", "`ready`"), "e3": "`quick`"},
          "g15": {"m2": ("response verb", "show"), "m3": ("response verb", "close"), "m4": ("response verb", "draft")},
          "g16": {"m2": ("response object", "roadmap"), "m3": ("response object", "board"),
                  "m4": ("response object", "item")},
          "g21": {"t1": "trigger actor", "a1": ("trigger actor", "session")},
          "g23": {"m1": ("trigger verb", "show"), "m2": ("trigger verb", "close"), "m3": ("trigger verb", "prune")},
          "g25": {"r1": ("trigger second object", "roadmap"), "r2": ("trigger second object", "board"),
                  "r3": ("trigger second object", "epic")}}


def group(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    if found is None or not found.feature.filename.endswith("composition.feature"):
        return None
    return next(g for g in FORMS if g in found.tags)


def build(repo):
    lay = layout.located(repo)
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, MODULE), MODEL),
                       (lay.vocabulary / ("%s.md" % MODULE), TERMS)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)


def given(step):
    """Each Given: the world the When writes says it."""
    return None if group(step) else False


def runs(step):
    """`the person composes the line form l1`: `spec compose` of the group's form; `lists the form slots`: `spec
    slots` of it; `parses the requirement r1`: `spec parse` of the line the group's form composes."""
    if group(step) is None or step.term not in ("`spec compose`", "`spec slots`", "`spec parse`"):
        return False
    build(step.repo)
    command = step.term.strip("`").split()
    if command[1] == "parse":
        step.context[STATE] = step.run("spec", "compose", json.dumps(FORMS[group(step)]), "--json", timeout=300)
        made = response(step, "returned")["content"]
        assert made["requirement"] == LINES[group(step)], made
        step.context[TREE] = made["tree"]
        step.context[STATE] = step.run(*command, made["requirement"], timeout=300)
        return
    step.context[STATE] = step.run(*command, json.dumps(FORMS[group(step)]), "--json", timeout=300)


def response(step, outcome):
    done = step.context[STATE]
    assert done.stdout.strip(), done.stderr
    got = json.loads(done.stdout)
    assert got["outcome"] == outcome, done.stdout + done.stderr
    return got


def parsed(step, *options):
    """What `spec parse` prints of the line the group's form is to give."""
    done = step.run("spec", "parse", LINES[group(step)], *options, timeout=300)
    assert done.gave("done"), done.stdout + done.stderr
    return done.stdout.strip()


def then_returned(step):
    """What the service returns, and what the requirement and the line form have: the line word for word, the tree
    `spec parse` reads it as, its logical form, its precondition, the form's While part, its refusal, and a construct it
    uses; of a line parsed back (g10), the tree its form gave."""
    if group(step) not in LINES:
        return False
    if TREE in step.context:
        done = step.context[STATE]
        assert done.gave("done") and done.stdout.strip() == step.context[TREE], done.stdout + done.stderr
        return
    content = response(step, "returned")["content"]
    if " uses `" in step.text:
        code = step.text.rsplit("`", 2)[1]
        entry = next(e for e in CONSTRUCTS if e["code"] == code)
        if code == "request-params":     # its `uses` is its example's, a parameter given and one absent
            entry = {**entry, "uses": PARAMETERS[group(step)]}
        assert model_constructs.uses(entry, content["tree"], {}), (code, content)
        return
    thing = step.text.rsplit(" the ", 1)[1].rsplit(" ", 1)[0]
    if thing == "requirement":
        assert content["requirement"] == LINES[group(step)], content
    elif thing == "tree":
        assert content["tree"] == parsed(step), content
    elif thing == "logical form":
        assert content["logical form"].strip() == parsed(step, "--form"), content
    elif thing == "precondition":
        parts = [line.strip() for line in content["logical form"].splitlines()]
        assert any(p.startswith("while") for p in parts) and "status(x1) = `ready`" in parts, content
    elif thing == "refusal":
        form = content["logical form"]
        assert all(said in form for said in REFUSAL[group(step)]), content
        assert ("reason" in form) == ("refusal reason" in FORMS[group(step)]), content
    elif thing == "recipient":
        assert re.search(RECIPIENT, content["logical form"]), content
    else:
        raise AssertionError("no reading of the step: %s" % step.text)


def then_listed(step):
    """The slots listed: a slot by its name, the necessity of one, an element where its slot accepts it, and the
    element no slot accepts in none of them, or, where `LISTED` says its slot, not in that one (`absent`)."""
    if group(step) not in LISTED:
        return False
    slots = {s["form slot"]: s for s in response(step, "returned")["content"]["form slots"]}
    name = step.text.rsplit(" ", 1)[1]
    said = LISTED[group(step)][name]
    if "does not return" in step.text and isinstance(said, tuple):
        absent, element = said
        assert slots[absent]["accepts"] and element not in slots[absent]["accepts"], (said, slots)
    elif "does not return" in step.text:
        assert said not in slots and not any(said in s["accepts"] for s in slots.values()), (said, slots)
    elif "the necessity of" in step.text:
        assert slots[said[0]]["necessity"] == said[1], (said, slots)
    elif isinstance(said, str):
        assert said in slots, (said, slots)
    else:
        assert said[1] in slots[said[0]]["accepts"], (said, slots)


def then_refused(step):
    """The refusal: it names the trigger object and every element the slot accepts, and no other element."""
    if group(step) != "g3":
        return False
    errors = response(step, "refused")["errors"]
    assert len(errors) == 1, errors
    named, said = errors[0]["names"], step.context[STATE].stderr
    name = step.names[-1] if step.names else ""
    if "not name" in step.text:
        assert "element:" + OTHER not in named and OTHER not in said, (named, said)
        assert {n for n in named if n.startswith("element:")} == {"element:" + e for e in ACCEPTED.values()}, named
    elif name == "f1":
        assert "form slot:" + SLOT in named and SLOT in said, (named, said)
    elif name in ACCEPTED:
        assert "element:" + ACCEPTED[name] in named and ACCEPTED[name] in said, (named, said)
    else:
        assert step.term in ("refuse", "refuses"), step.text


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
for _template in ("ThenPrints", "ThenK_A", "ThenDoes", "ThenHas"):
    W.local(_template)(then_returned)
for _template in ("ThenPrints", "ThenPrintsNot", "ThenDoes", "ThenDoesNot", "ThenHas"):
    W.local(_template)(then_listed)
for _template in ("ThenDoes", "ThenDoesNot", "ThenExitsErr", "ThenPrintsNot"):
    W.local(_template)(then_refused)


def untaken(step):
    """The registry's key of `the trigger slot t1 accepts the agent object a1`, which `features vocab --check` reads:
    what is left when the locals take no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)


sys.modules["vocab"].handler("ThenDoes", "accept")(untaken)     # `features vocab --check`

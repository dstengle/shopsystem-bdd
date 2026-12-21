"""The context and the line forms of features/composition.feature, which composition_handlers and
drafting_handlers_line_form read (split from composition_handlers, i1746): `build` writes the context, `FORMS` is each
group's line form, `LINES` the line it is to give and `LISTED` what its slots are listed with.

The world is the smallest context importing the request pack, and one of its own, whose words the line forms use: the module `tickets` with
an item whose status and size have values, in an order, an epic, which holds items and whose title has none, the
roadmap, which has epics, and a board (a kind of roadmap), whose pace has values, in an order; the epics service, which shows the roadmap under a
heading, closes it and joins an item to it, the desk service, which closes an item, drafts an epic and prunes one, the
driver, the person, the only one who prunes, and a session, an object that is a kind of agent.

`LISTED` says which slot, necessity and element each name of g4 and g5 is. In g4 the form holds nothing: no slot is
named f3, and no slot accepts the title e3, an attribute with no values. In g5 its condition attribute holds the status
e1, which admits its own values e2 and e3 and not the size's e4, and no thing, whose clause would take its size. In
g14 the setting thing holds the item m1, which admits its own status and `ready` and not the roadmap's pace `quick`. In
g15 the response
service holds the epics service m1, whose operations are show, close and join; draft is the desk's; in g16 the response
verb also holds its close m1, which takes a roadmap or a board, and the item is the desk's close's: the slots of the
trigger and of a refusal accept these still, so `absent` names the one slot that may not. In g21 the trigger slot t1 is
the trigger actor, which accepts the session a1; in g22 and g23 it holds it, and the session shows and closes (m1, m2)
and never prunes (m3). In g25 the trigger verb f1 holds the epics' join m1, whose frame takes a roadmap or a board after
`to`, and no epic. In g30 the second condition thing holds the item m1, beside a first condition of a roadmap, whose
pace `quick` the second condition's value does not accept. In g31 the determiner slot d1 is the condition thing's, which
holds `no`; in g32 the relative clause slot r1 is the trigger object's, a pace and its value (`CONSTRUCT`, the construct
of each). In g33 the thing slot t1 is the condition thing, which holds the item m1: its clause takes the item's status
and not the roadmap's pace. In g34 the comparison slot c1 compares the size of an item with another's; in g35 the order
slot o1 orders every item returned by its status. In g37 the response object holds the item m1, whose order takes its
status and its size and not the roadmap's pace; in g38 the condition thing holds it, which admits its own status and
`ready` and not the pace `quick`. In g40 to g42 and g36 a condition is a relation alone, the form with no value for it; in
g36 and g42 it is the second, beside one of the item's status. In g43 and g39 the determiner slot d1 is the condition
container's, which holds the epic: in g43 it holds `no`, and in g39 it is listed accepting it. In g44, g45 and g46 the second
object slot s1 is the trigger's, the roadmap an item is joined to: `different` from the one the condition names, or
picked out by its pace, the pace it admits and not the item's `ready`. In g47 the trigger verb holds the request pack's
start, which names no operation; in g48 the trigger actor holds the session e1, which starts (i1) and pauses (i2),
and never retires (i3), as the person alone does: the last two are of the context's own pack `sittings` (`PACK`).
In r49 the response verb holds the request pack's refuse, the refusal verb r2, and the second act names the roadmap; the refusal
slot r3 is the refusal object (`REFUSED`).
In g50 the setting thing s1 holds the item e1, and the response verb r1 the epics' close m1 (`BESIDE_SETTING`)."""
import sys

import spec_modules
from plumbing import layout

sys.modules.setdefault("shop_world_composition", sys.modules[__name__])     # what handler modules import
MODULE = "tickets"
INDEX = ("---\nid: bounded-context/example.org/fixture/composed\nkind: bounded-context\ntitle: Composed\n"
         "language: codified-2\nimports: [request, sittings]\n---\n\n# Composed\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# Tickets\n\n## Purpose\n\n"
         "Items, epics and the roadmap.\n\n```model\nobject item\n  attributes: status: idea < ready; "
         "size: small < large\n\n"
         "object epic\n  attributes: title\n  relations: holds → item (many)\n\n"
         "object roadmap\n  attributes: pace: slow < quick\n"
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
PACK = ("# sittings\n\nThe verbs of a sitting, which name no operation.\n\n## Glossary\n\n"
        "- **pause** (verb, action): a session stops for a while. Forms: pauses, paused. Frame: session pauses.\n"
        "- **retire** (verb, action): the person stops for good. Forms: retires, retired. Frame: the person retires.\n")
FORM = {"trigger actor": "the person", "trigger verb": "show", "trigger object": "roadmap",
        "response service": "the epics service", "response verb": "return", "response object": "roadmap"}
ASKED = {slot: FORM[slot] for slot in FORM if slot not in ("response verb", "response object")}
JOINED = {**FORM, "trigger verb": "join", "trigger object": "item", "trigger second object": "roadmap",
          "response object": "item"}
FORMS = {"r1": FORM,
         "r2": {"condition thing": "item", "condition value": "ready", **FORM},
         "r3": {**FORM, "trigger object": "item"},
         "r4": {},
         "r5": {"condition attribute": "status"},
         "r6": {**FORM, "response negation": "not"},
         "r7": {**FORM, "second verb": "keep", "second object": "epic"},
         "r8": {**FORM, "response object": "epic", "response owner": "roadmap"},
         "r9": {**FORM, "parameter": "heading", "parameter value": "This autumn"},
         "r10": {"condition thing": "item", "condition value": "ready", **FORM},
         "r11": {**ASKED, "refusal object": "roadmap", "refusal reason": "roadmap not drawn"},
         "r12": {"condition thing": "item", "condition value": "idea", **ASKED,
                 "setting thing": "item", "setting attribute": "status", "setting value": "ready"},
         "r14": {"condition thing": "item", "setting thing": "item"},
         "r15": {"response service": "the epics service"},
         "r16": {"response service": "the epics service", "response verb": "close"},
         "r17": {**FORM, "response object": ["roadmap", "epic"]},
         "r18": {**FORM, "parameter": "heading", "parameter value": "This autumn",
                 "second parameter": "scale", "second parameter value": "1:2"},
         "r19": {**FORM, "missing parameter": "heading"},
         "r20": {**ASKED, "refusal object": "roadmap"},
         "r21": {},
         "r22": {**FORM, "trigger actor": "session"},
         "r23": {"trigger actor": "session"},
         "r24": {**FORM, "trigger verb": "join", "trigger object": "item", "trigger second object": "roadmap"},
         "r25": {"trigger verb": "join"},
         "r26": {"condition thing": "item", "condition value": "ready",
                 "second condition thing": "roadmap", "second condition value": "quick", **FORM},
         "r27": {"condition thing": "item", "condition negation": "not", "condition value": "ready", **FORM},
         "r28": {"condition thing": "epic", "condition member": "item", **FORM},
         "r29": {"condition thing": "item", "condition container": "epic", **FORM},
         "r30": {"condition thing": "roadmap", "second condition thing": "item"},
         "r31": {"condition thing": "item", "condition thing determiner": "no", "condition container": "epic", **FORM},
         "r32": {**FORM, "trigger object whose attribute": "pace", "trigger object whose value": "quick"},
         "r33": {"condition thing": "item"},
         "r34": {"condition thing": "item", "condition attribute": "size", "condition comparison": "after",
                 "condition compared thing": "item", **FORM},
         "r35": {**FORM, "response object": "item", "response object determiner": "every",
                 "response object order attribute": "status", "response object order direction": "descending"},
         "r37": {"response object": "item"},
         "r38": {"condition thing": "item"},
         "r40": {"condition thing": "epic", "condition member": "item", **FORM},
         "r41": {"condition thing": "item", "condition container": "epic", **FORM},
         "r36": {"condition thing": "item", "condition value": "ready",
                 "second condition thing": "epic", "second condition member": "item", **FORM},
         "r42": {"condition thing": "item", "condition value": "ready",
                 "second condition thing": "item", "second condition container": "epic", **FORM},
         "r43": {"condition thing": "item", "condition container": "epic", "condition container determiner": "no", **FORM},
         "r39": {"condition thing": "item", "condition container": "epic"},
         "r44": {"condition thing": "roadmap", "condition value": "quick", **JOINED,
                 "trigger second object determiner": "different"},
         "r45": {**JOINED, "trigger second object whose attribute": "pace",
                 "trigger second object whose value": "quick"},
         "r46": {"trigger verb": "join", "trigger object": "item", "trigger second object": "roadmap"},
         "r47": {**ASKED, "trigger actor": "session", "trigger verb": "start", "trigger object": None,
                 "response verb": "return", "response object": "roadmap"},
         "r48": {"trigger actor": "session"},
         "r49": {**ASKED, "response verb": "refuse", "response object": "request", "second verb": "name",
                 "second object": "roadmap"},
         "r50": {**ASKED, "response verb": "close", "response object": "roadmap",
                 "setting thing": "item", "setting attribute": "status", "setting value": "ready"}}
LINE= "hen the person shows a roadmap, the epics service shall return the roadmap."
SHOWN = "When the person shows a roadmap, the epics service shall "
LINES = {"r1": "W" + LINE, "r2": "While the status of an item is `ready`, w" + LINE,
         "r6": SHOWN + "not return the roadmap.",
         "r7": SHOWN + "return the roadmap and keep an epic.",
         "r8": SHOWN + "return the epic of the roadmap.",
         "r9": "When the person shows a roadmap with the heading `This autumn`, the epics service shall return the "
               "roadmap.",
         "r10": "While the status of an item is `ready`, w" + LINE,
         "r11": "If the person shows a roadmap, then the epics service shall refuse the request and name the roadmap "
                "and the `roadmap not drawn` reason.",
         "r12": "While the status of an item is `idea`, when the person shows a roadmap, the epics service shall set "
                "the status of the item to `ready`.",
         "r17": SHOWN + "return the roadmap and an epic.",
         "r18": "When the person shows a roadmap with the heading `This autumn` and the scale `1:2`, the epics service "
                "shall return the roadmap.",
         "r19": "When the person shows a roadmap without a heading, the epics service shall return the roadmap.",
         "r20": "If the person shows a roadmap, then the epics service shall refuse the request and name the roadmap.",
         "r22": "When a session shows a roadmap, the epics service shall return the roadmap.",
         "r24": "When the person joins an item to a roadmap, the epics service shall return the roadmap.",
         "r26": "While the status of an item is `ready` and the pace of a roadmap is `quick`, when the person shows the "
                "roadmap, the epics service shall return the roadmap.",
         "r27": "While the status of an item is not `ready`, w" + LINE,
         "r28": "While an epic holds an item, w" + LINE,
         "r29": "While an item is in an epic, w" + LINE,
         "r31": "While no item is in an epic, w" + LINE,
         "r32": "When the person shows a roadmap whose pace is `quick`, the epics service shall return the roadmap.",
         "r34": "While the size of an item is after the size of another item, w" + LINE,
         "r35": SHOWN + "return every item, ordered by status, in descending order.",
         "r40": "While an epic holds an item, w" + LINE, "r41": "While an item is in an epic, w" + LINE,
         "r36": "While the status of an item is `ready` and an epic holds the item, w" + LINE,
         "r42": "While the status of an item is `ready` and the item is in an epic, w" + LINE,
         "r43": "While an item is in no epic, w" + LINE,
         "r44": "While the pace of a roadmap is `quick`, when the person joins an item to a different roadmap, the epics "
                "service shall return the item.",
         "r45": "When the person joins an item to a roadmap whose pace is `quick`, the epics service shall return the "
                "item.",
         "r47": "When a session starts, the epics service shall return a roadmap."}
CONSTRUCT = {"r31": "no-noun", "r32": "rc-whose", "r34": "value-compare", "r35": "order-by-every",
             "r43": "no-noun", "r44": "different", "r45": "rc-whose"}     # of the slot
COMPARED = r"\(t_size_\d+_CmpT "     # value-compare as g34's line uses it, the two sizes of one entry
SLOTTED = {"r31": (" determiner",), "r32": (" whose attribute", " whose value"),      # the names of the group's slot
           "r34": ("condition thing", "condition attribute", " comparison", " compared thing"),
           "r35": (" order attribute", " order direction"), "r43": (" determiner",),
           "r44": (" determiner",), "r45": (" whose attribute", " whose value")}
PARAMETERS = {"r9": r"_Request \(.*\(q_\w+ .*\(o_\w+_With \(o_\w+_P1 ",     # request-params as each group's line uses it
              "r18": r"_Request \(.*\(q_\w+ .*\(o_\w+_With \(o_\w+_P2 ",
              "r19": r"_Request \(.*\(q_\w+ .*\(o_\w+_Without \(o_\w+_A1 "}
REFUSAL = {"r11": ("refuse(", "name(", "roadmap not drawn"), "r20": ("refuse(", "name(")}
RECIPIENT = r"(?s)x2: item, x3: roadmap.*request\(e1, epics\.join, subject: x1, object: x2, to: x3\)"
SLOT, ACCEPTED, OTHER = "trigger object", {"e1": "roadmap", "e2": "board"}, "epic"
REFUSED = "refusal object"     # the slot r49's refusal names
BESIDE_SETTING = {"r1": "response verb", "s2": "second verb"}     # g50's slots: the one refused, the one its act goes in
LISTED = {"r4": {"f1": "condition thing", "f2": "response object", "f3": "trigger value",
                 "f4": ("condition value", "optional"), "f5": ("trigger verb", "required"),
                 "e1": ("trigger actor", "the driver"), "e2": ("trigger object", "board"), "e3": "title"},
          "r5": {"e2": ("condition value", "`idea`"), "e3": ("condition value", "`ready`"), "e4": "`large`"},
          "r14": {"e1": ("setting attribute", "status"), "e2": ("setting value", "`ready`"), "e3": "`quick`"},
          "r15": {"m2": ("response verb", "show"), "m3": ("response verb", "close"), "m4": ("response verb", "draft")},
          "r16": {"m2": ("response object", "roadmap"), "m3": ("response object", "board"),
                  "m4": ("response object", "item")},
          "r21": {"t1": "trigger actor", "a1": ("trigger actor", "session")},
          "r23": {"m1": ("trigger verb", "show"), "m2": ("trigger verb", "close"), "m3": ("trigger verb", "prune")},
          "r25": {"r1": ("trigger second object", "roadmap"), "r2": ("trigger second object", "board"),
                  "r3": ("trigger second object", "epic")},
          "r30": {"e1": ("second condition attribute", "status"), "e2": ("second condition value", "`ready`"),
                  "e3": ("second condition value", "`quick`")},
          "r33": {"d1": "condition thing determiner", "r1": "condition thing whose value",
                  "e1": ("condition thing whose attribute", "status"),
                  "e2": ("condition thing whose value", "`ready`"), "e3": "`quick`"},
          "r37": {"o1": "response object order attribute", "e1": ("response object order attribute", "status"),
                  "e2": ("response object order attribute", "size"), "e3": ("response object order attribute", "pace")},
          "r38": {"c2": "condition comparison", "e1": ("condition attribute", "status"),
                  "e2": ("condition value", "`ready`"), "e3": "`quick`"},
          "r39": {"d1": ("condition container determiner", "no")},
          "r46": {"d1": "trigger second object determiner", "r1": "trigger second object whose value",
                  "e1": ("trigger second object whose attribute", "pace"),
                  "e2": ("trigger second object whose value", "`quick`"),
                  "e3": ("trigger second object whose value", "`ready`")},
          "r48": {"i1": ("trigger verb", "start"), "i2": ("trigger verb", "pause"), "i3": ("trigger verb", "retire")}}


def build(repo):
    lay = layout.located(repo)
    for path, text in ((lay.index, INDEX), (spec_modules.path(repo, MODULE), MODEL),
                       (lay.vocabulary / ("%s.md" % MODULE), TERMS), (lay.packs / "sittings.md", PACK)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

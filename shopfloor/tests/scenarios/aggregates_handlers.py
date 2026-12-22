"""Handlers of features/aggregates.feature (i1599), each a `work_queue_world.local`. The world is the domain-model
fixture's spec (tests/scripts/fixtures/domain-model/: the notes service, its objects note and tag) with the object
link, operations that pin a link, cut one, peel a tag and jot a link, and their words; at the When the notes module holds
the group's lines too (`WORLDS`): an aggregate a1 (the note) that holds the element e1, a use case u1 that adds or
removes e1, and what e1 and e2 are to each other. In g1 a second aggregate, the shelf, has the derived requirement d3;
in g8 no aggregate is declared; in g10 and g13 e1 is linked to a link, which the operation of g13 takes as a citation, a
kind of link. In g11, g12 and g13 (i1609) a second use case adds e1, of an operation that accepts no element: it gives
no requirement, which the Then that reads the whole of them holds. In r14 to r18 (i1884) the use case u1 is a query, of
`notes.read`, which takes a tag of the note and refuses two reasons, and in r15 of `notes.list`, which takes nothing; in r14
a use case that peels a tag has the derived requirement d3, and in r18 no use case is declared.

The Givens say only what the world is; the When runs `spec derive note --json`, or of a use case `spec derive --use-case
notes.read --json` (`ASKED`); the Thens read the derived requirements
it returned: the whole of them are the group's (`GIVEN`), each with its name, its basis and its text."""
import json
import shutil
import sys

from plumbing import layout, plugin_home
from vocab import handler

W = sys.modules["shop_work_queue_world"]
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model")
FENCE, LIST = "```model\n", "  operation list()"
OPERATIONS = "  operation pin(link, tag, citation)  outcomes: done\n  operation cut(link)  outcomes: done\n" \
             "  operation peel(tag)  outcomes: done\n  operation jot(text)  outcomes: done\n" \
             "  operation read(note, tag)  outcomes: returned → the note | " \
             "refused: note that does not exist, tag outside the note\n"
WORDS = """- **link** (noun) → object link. What a note points at. Plural: links.
- **the link form** (proper noun) → object link form. How a link is written.
- **shelf** (noun) → object shelf. Where notes stand. Plural: shelves.
- **citation** (noun) → object citation. A link that a link cites. Plural: citations.
- **cite** (verb, state) → relation link.cites. Forms: cites, cited. Frame: <from> cites <to>.
- **pin** (verb, action) → operation notes.pin. Forms: pins, pinned. Frame: <actor> pins <link>.
- **cut** (verb, action) → operation notes.cut. Forms: cuts, cut. Frame: <actor> cuts <link>.
- **peel** (verb, action) → operation notes.peel. Forms: peels, peeled. Frame: <actor> peels <tag>.
- **jot** (verb, action) → operation notes.jot. Forms: jots, jotted. Frame: <actor> jots <link>.
- **read** (verb, action) → operation notes.read. Forms: reads, read. Frame: <actor> reads <note>.
"""
PINS, CUTS, PEELS = "use case notes.pin: adds link\n", "use case notes.cut: removes link\n", \
                    "use case notes.peel: removes tag\n"
JOTS = "use case notes.jot: adds link\n"     # its operation accepts no element, so no other requirement is given
READS = "use case notes.read: reads note\n"
LINK, BOTH = "object link\n", "aggregate note\n  holds: link; tag\n"
OWN = LINK + "  relations: cites → link (many)\nobject citation kind of link\naggregate note\n  holds: link\n"
CITES = LINK + "  relations: cites → tag (%s)\n"
WORLDS = {"r1": CITES % "many" + BOTH + PINS + PEELS + "object shelf\n  relations: holds → note (many)\n"
                "aggregate shelf\n  holds: note\nuse case notes.archive: removes note\n",
          "r3": CITES % "many" + BOTH + PEELS,
          "r5": "object link kind of text in the link form\nobject link form kind of artifact\n"
                "aggregate note\n  holds: link\n" + PINS,
          "r6": LINK + "aggregate note\n  holds: link\n" + CUTS,
          "r8": LINK + PINS,
          "r10": OWN + CUTS,
          "r11": CITES % "many" + BOTH + PINS + JOTS,
          "r12": CITES % "one or more" + "aggregate note\n  holds: link\n" + PINS + JOTS,
          "r13": OWN + PINS + JOTS,
          "r14": "aggregate note\n  holds: tag\n" + READS + PEELS,
          "r15": "use case notes.list: reads note\n",
          "r16": READS,
          "r17": READS,
          "r18": "aggregate note\n  holds: tag\n"}
ASKED = {**dict.fromkeys(("r14", "r16", "r17", "r18"), ("--use-case", "notes.read")),
         "r15": ("--use-case", "notes.list")}      # else the aggregate, the note
REFUSES = "then the notes service shall refuse the request"
REFERENCE = ("note/reference/notes.pin/tag", "reference",
             "If the person pins a link with a tag that no note holds, %s and name the tag." % REFUSES)
DEPENDENT = ("note/dependent/notes.peel/link-cites", "dependent",
             "While a link cites a tag, if the person peels the tag, %s and name the link." % REFUSES)
PEELED = ("note/presence/notes.peel", "presence",
          "If the person peels a tag that no note holds, %s and name the tag." % REFUSES)
UNHELD = ("note/presence/notes.cut", "presence",
          "If the person cuts a link that no note holds, %s and name the link." % REFUSES)
WHOLE = ("note/whole/notes.read", "whole",
         "When the person reads a note without a tag, the notes service shall return the note.")
PART = ("note/part/notes.read/tag", "part",
        "When the person reads a note with a tag that the note carries, the notes service shall return the tag.")
ABSENT = ("note/absence/notes.read/note", "absence",
          "If the person reads a note that does not exist, %s and name the note." % REFUSES)
OUTSIDE = ("note/absence/notes.read/tag", "absence",
           "If the person reads a note with a tag that the note does not carry, %s and name the tag." % REFUSES)
READ = [WHOLE, PART, ABSENT, OUTSIDE]
GIVEN = {"r1": [REFERENCE, DEPENDENT, PEELED],
         "r3": [DEPENDENT, PEELED],
         "r5": [("note/form/notes.pin/link", "form", "If the person pins a link that does not conform to the link form, "
                 "%s and name the link." % REFUSES)],
         "r6": [UNHELD],
         "r10": [("note/dependent/notes.cut/link-cites", "dependent",
                  "If the person cuts a link that a link cites, %s." % REFUSES), UNHELD],
         "r11": [REFERENCE],
         "r12": [("note/cardinality/notes.pin/tag", "cardinality",
                  "If the person pins a link without a tag, %s." % REFUSES)],
         "r13": [("note/reference/notes.pin/link", "reference",
                  "If the person pins a link with a citation that no note holds, %s and name the citation." % REFUSES)],
         "r14": READ,
         "r15": [("note/whole/notes.list", "whole",
                  "When the person lists the notes, the notes service shall return every note.")],
         "r16": READ,
         "r17": READ}
NAMED = {"d1": 0, "d2": 1}      # the derived requirement of the group's GIVEN each name is
FIRST = {"r16": 1, "r17": 2}      # which of them d1 is in a group whose basis is not the first's
ELSEWHERE = {"r1": ("shelf", "shelf/presence/notes.archive"),      # d3, and the aggregate that has it
             "r14": ("note", "note/presence/notes.peel")}


def group(step):
    vocab4 = sys.modules["vocab"].vocab4
    if vocab4.requested.capability(step.request.node) != "aggregates":
        return None
    return next(t for t in vocab4.requested.scenario(step.request.node).tags if t in WORLDS)


def named(step):
    """Where the derived requirement the step names is in the group's GIVEN."""
    name = next(n for n in step.names if n in NAMED)
    return FIRST.get(group(step), 0) if name == "d1" else NAMED[name]


def asked(step):
    return ASKED.get(group(step), ("note",))


def given(step):
    """Each Given: the world the When writes says it."""
    if group(step) is None:
        return False
    step.context["aggregates"] = group(step)


def runs(step):
    """`the person derives the requirements of the aggregate a1`, or `of the use case u1`: `spec derive` in the world."""
    if group(step) is None or step.term != "`spec derive`":
        return False
    import spec_modules
    lay = layout.located(step.repo)
    shutil.copytree(FIXTURE.spec, lay.spec, dirs_exist_ok=True)
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    text = model.read_text()
    assert FENCE in text and LIST in text, text
    model.write_text(text.replace(FENCE, FENCE + WORLDS[group(step)], 1).replace(LIST, OPERATIONS + LIST, 1))
    words = lay.vocabulary / "notes.md"
    words.write_text(words.read_text() + WORDS)
    step.context["result"] = step.run("spec", "derive", *asked(step), "--json")


def returned(step):
    done = step.context["result"]
    assert done.returncode == 0, (done.stdout, done.stderr)
    return [(d["name"], d["basis"], d["text"]) for d in json.loads(done.stdout)["content"]["derived requirements"]]


def then_returns(step):
    """`the specification service returns the derived requirement d1`: every one of the group's, and d1 among them."""
    if group(step) is None:
        return False
    found, wanted = returned(step), GIVEN[group(step)]
    assert wanted[named(step)] in found and found == wanted, (found, wanted)


def then_returns_not(step):
    """`... does not return the derived requirement d3`: another's, which has it."""
    if group(step) is None:
        return False
    aggregate, name = ELSEWHERE[group(step)]
    assert name not in [found for found, _, _ in returned(step)]
    other = step.run("spec", "derive", aggregate)
    assert name in other.stdout, (other.stdout, other.stderr)


def then_basis(step):
    """`the basis of the derived requirement d1 is `reference``: that of the one it names, as returned."""
    if group(step) is None:
        return False
    wanted = step.values[0].strip("`")
    assert returned(step)[named(step)][1] == wanted, (returned(step), wanted)


def then_refuses(step):
    if group(step) is None or step.term not in ("refuse", "refuses"):
        return False
    done = step.context["result"]
    assert json.loads(done.stdout)["outcome"] == "refused", (done.stdout, done.stderr)


def then_names(step):
    """`the specification service names the aggregate a1`, or the use case u1: the refusal, as a terminal shows it."""
    if group(step) is None or step.term not in ("name", "names"):
        return False
    shown = step.run("spec", "derive", *asked(step)).stderr
    assert ("use case notes.read" if group(step) in ASKED else "aggregate note") in shown, shown


for _template in ("GivenK", "GivenDoes", "GivenDoesNot", "GivenNo", "GivenK_A"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenPrints")(then_returns)
W.local("ThenPrintsNot")(then_returns_not)
W.local("ThenK_A", "derived requirement")(then_basis)
W.local("ThenDoes")(then_refuses)
W.local("ThenDoes")(then_names)


@handler("ThenK_A", "derived requirement")
def untaken(step):
    """The registry's key of a basis Then, which `features vocab --check` reads: what is left when the local above takes
    no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)

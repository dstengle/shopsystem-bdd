"""Handlers of parsing's scenario of a noun value said in the short form "x is `v`", refused naming a full form whose
noun phrase keeps the determiner of the line's (parsing r57, b259), a `work_queue_world.local` that takes only a step
of its group (`mine`). The world is the smallest context importing the request pack whose words the given line uses:
the module `records` with a design-decision whose tier's values `check` and `judgement` are nouns, an epic and the
roadmap, the epics service that shows the roadmap, and the person.

The When runs `spec parse` of the requirement r1 the given block holds. The Thens read its refusal: the noun phrase
n1 in the line ("no design-decision") has the determiner d1 ("no"); every noun phrase n2 the refusal names of the
kind (in "the tier of no design-decision" and "no design-decision whose tier is `check` exists") has d1, never
another ("a design-decision", "the design-decision")."""
import re
import sys

import spec_modules
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUP = "g57"
MODULE = "records"
STATE = "determiner"
KIND = "design-decision"
TEMPLATES = ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenCode")
DETERMINERS = ("a", "an", "the", "this", "every", "no", "another", "one")
SAID = re.compile(r"\b(?P<det>[a-z]+) %s is (?:not )?`" % re.escape(KIND))
INDEX = ("---\nid: bounded-context/example.org/fixture/determiner\nkind: bounded-context\ntitle: Determiners\n"
         "language: codified-2\nimports: [request]\n---\n\n# Determiners\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# Records\n\n## Purpose\n\n"
         "Design-decisions, epics and the roadmap.\n\n```model\nobject design-decision\n"
         "  attributes: tier: check | judgement\n\nobject epic\n\nobject roadmap\n\nservice epics\n"
         "  operation show(roadmap)  outcomes: done\n\nactor the person kind of agent\n```\n" % MODULE)
TERMS = ("---\nid: vocabulary/example.org/fixture/%s\nkind: vocabulary\nmodule: %s\n---\n\n# The words of %s\n\n"
         "## Terms\n\n"
         "- **the person** (proper noun) → actor the person. The human who runs the tools.\n"
         "- **design-decision** (noun) → object design-decision. A choice kept. Plural: design-decisions.\n"
         "- **tier** (attribute) → attribute design-decision.tier. How a design-decision is held.\n"
         "- **check** (noun) → value design-decision.tier check.\n"
         "- **judgement** (noun) → value design-decision.tier judgement.\n"
         "- **epic** (noun) → object epic. Items under one aim. Plural: epics.\n"
         "- **roadmap** (noun) → object roadmap. The epics in their order. Plural: roadmaps.\n"
         "- **show** (verb, action) → operation epics.show. Forms: shows, shown. Frame: <actor> shows <roadmap>.\n"
         "- **the epics service** (proper noun) → service epics.\n" % (MODULE, MODULE, MODULE))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and found.feature.filename.endswith("parsing.feature") and GROUP in found.tags)


def world(step):
    return step.context.setdefault(STATE, {})


def given(step):
    """The given block's requirement line, kept for the When; a requirement r1, a noun phrase n1, a term t1 and what
    they use or have: the world the When writes."""
    if not mine(step):
        return False
    if step.template == "GivenCode" and step.kind == "requirement":
        world(step)["line"] = step.quoted[0].strip('"')
    return None


def build(repo):
    index = layout.located(repo).index
    index.parent.mkdir(parents=True, exist_ok=True)
    index.write_text(INDEX)
    model = spec_modules.path(repo, MODULE)
    model.parent.mkdir(parents=True, exist_ok=True)
    model.write_text(MODEL)
    vocabulary = layout.located(repo).vocabulary / ("%s.md" % MODULE)
    vocabulary.parent.mkdir(parents=True, exist_ok=True)
    vocabulary.write_text(TERMS)


def runs(step):
    if not mine(step) or step.term != "`spec parse`" or "line" not in world(step):
        return False
    build(step.repo)
    world(step)["ran"] = step.run("spec", "parse", world(step)["line"])


def then_ends(step, outcome=None):
    """the language service refuses this request: `spec parse` is refused."""
    if not mine(step) or "ran" not in world(step):
        return False
    done = world(step)["ran"]
    assert done.gave(outcome or "refused"), done.stdout + done.stderr


def then_does(step):
    """The refusal's Thens: the line's noun phrase n1 has the determiner d1; the refusal names noun phrases n2 of the
    kind, each with the determiner d1."""
    if not mine(step) or "ran" not in world(step):
        return False
    if step.term == "refuse":
        return then_ends(step)
    line, done = world(step)["line"], world(step)["ran"]
    said = done.stdout + done.stderr
    hint = said.split("write", 1)[1] if "write" in said else ""
    if step.names == ["n1", "d1"]:                                          # n1 in the line has the determiner d1
        found = SAID.search(line)
        assert found and found["det"] in DETERMINERS, line
        world(step)["d1"] = found["det"]
    elif step.names == ["n2"]:                                              # names the noun phrase n2
        phrases = re.findall(r"\b([a-z]+) %s\b" % re.escape(KIND), hint)
        assert phrases, said
        world(step)["n2"] = phrases
    elif step.names == ["n2", "d1"]:                                        # n2 has the determiner d1
        assert world(step).get("n2") and world(step).get("d1"), said
        assert set(world(step)["n2"]) == {world(step)["d1"]}, "the refusal's hint says %s: %s" % (
            world(step)["n2"], said)
    else:
        raise AssertionError("no Then of r57 reads: %s" % step.text)


for _template in TEMPLATES:
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_ends)
W.local("ThenDoes")(then_does)

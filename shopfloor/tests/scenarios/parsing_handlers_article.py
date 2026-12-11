"""Handlers of parsing's scenario of a comparison of a term with no value order, refused naming the term in a noun
phrase whose indefinite article agrees with its word (parsing r55, b295), and of one of a value with a code the term's
value order does not hold, refused naming the code and the term in such a noun phrase (r56, i1439), a
`work_queue_world.local` that takes only a step of its groups (`mine`). The world is the smallest context importing the
request pack whose words the given line uses: the module `tickets` with an item whose status has values and no value
order and whose priority is ordered (`low < high`, no `urgent`), an epic and the roadmap, the epics service that shows
the roadmap, and the person.

The When runs `spec parse` of the requirement r1 the given block holds. The Thens read its refusal: it names the term
t1 (the attribute the line compares, "the status"); the term's noun phrase n1 in the line ("the status of an item")
has the word w1 ("item"), and the indefinite article i1 is the one w1 takes ("an" before a vowel); the noun phrase n2
the refusal names of the term ("the status of ... item") has that article, never the other ("a item")."""
import re
import sys

import spec_modules
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUPS = ("g55", "g56")
MODULE = "tickets"
STATE = "article"
TEMPLATES = ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenCode")
COMPARED = re.compile(r"\bthe (?P<term>[a-z]+) of (?:an?|another) (?P<word>[a-z]+) is (?:not )?(?:after|before)\b")
INDEX = ("---\nid: bounded-context/example.org/fixture/article\nkind: bounded-context\ntitle: Articles\n"
         "language: codified-2\nimports: [request]\n---\n\n# Articles\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# Tickets\n\n## Purpose\n\n"
         "Items, epics and the roadmap.\n\n```model\nobject item\n  attributes: status: open | done; priority: low < high\n\n"
         "object epic\n\nobject roadmap\n\nservice epics\n  operation show(roadmap)  outcomes: done\n\n"
         "actor the person kind of agent\n```\n" % MODULE)
TERMS = ("---\nid: vocabulary/example.org/fixture/%s\nkind: vocabulary\nmodule: %s\n---\n\n# The words of %s\n\n"
         "## Terms\n\n"
         "- **the person** (proper noun) → actor the person. The human who runs the tools.\n"
         "- **item** (noun) → object item. Work to do. Plural: items.\n"
         "- **status** (attribute) → attribute item.status. Where an item is.\n"
         "- **priority** (attribute) → attribute item.priority. How soon an item is to be done.\n"
         "- **epic** (noun) → object epic. Items under one aim. Plural: epics.\n"
         "- **roadmap** (noun) → object roadmap. The epics in their order. Plural: roadmaps.\n"
         "- **show** (verb, action) → operation epics.show. Forms: shows, shown. Frame: <actor> shows <roadmap>.\n"
         "- **the epics service** (proper noun) → service epics.\n" % (MODULE, MODULE, MODULE))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return (found is not None and found.feature.filename.endswith("parsing.feature")
            and any(group in found.tags for group in GROUPS))


def world(step):
    return step.context.setdefault(STATE, {})


def given(step):
    """The given block's requirement line, kept for the When; a requirement r1, a term t1 and what they use or have:
    the world the When writes."""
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


def taken(word):
    """The indefinite article `word` takes: "an" before a vowel, else "a"."""
    return "an" if word[:1] in "aeiou" else "a"


def then_ends(step, outcome=None):
    """the language service refuses this request: `spec parse` is refused."""
    if not mine(step) or "ran" not in world(step):
        return False
    done = world(step)["ran"]
    assert done.gave(outcome or "refused"), done.stdout + done.stderr


def then_does(step):
    """The refusal's Thens: it names the term t1; t1's noun phrase n1 in the line has the word w1, which the article
    i1 agrees with; the noun phrase n2 the refusal names has the article i1."""
    if not mine(step) or "ran" not in world(step):
        return False
    if step.term == "refuse":
        return then_ends(step)
    done, found = world(step)["ran"], COMPARED.search(world(step)["line"])
    said = done.stdout + done.stderr
    assert found, world(step)["line"]
    term, word = found["term"], found["word"]
    if step.nps == ["the noun phrase n2"] and step.names == ["n2"]:          # names the noun phrase n2
        phrases = re.findall(r"\bthe %s of (an?) (\w+)" % re.escape(term), said)
        assert phrases, said
        world(step)["n2"] = phrases
    elif step.names == ["n2", "i1"]:                                        # n2 has the indefinite article i1
        assert world(step).get("n2"), said
        for article, noun in world(step)["n2"]:
            assert article == taken(noun), "the refusal says %r: %s" % ("%s %s" % (article, noun), said)
        assert (taken(word), word) in world(step)["n2"], said
    elif step.names in (["t1", "n1"], ["n1", "w1"], ["i1", "w1"]):          # t1's noun phrase in the line, its word,
        line = world(step)["line"]                                          # and the article the word takes
        assert re.search(r"\bthe %s of %s %s\b" % (term, taken(word), word), line), line
    elif step.names == ["c1"]:                                              # names the code c1 (r56)
        value = re.search(r"`[^`]+`", world(step)["line"])
        assert value and value[0] in said, said
    else:                                                                   # names the term t1
        assert re.search(r"\bthe %s\b" % re.escape(term), said), said


for _template in TEMPLATES:
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_ends)
W.local("ThenDoes")(then_does)


def untaken(step):
    """The registry's key of `the indefinite article i1 agrees with the word w1`, which `features vocab --check`
    reads: what is left when the local above takes no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)


sys.modules["vocab"].handler("ThenDoes", "agree")(untaken)     # `features vocab --check`

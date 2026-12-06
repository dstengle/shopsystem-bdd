"""Handlers of parsing's scenario of a requirement whose verb does not agree with its subject, a relation's has and
holds among them (parsing r39, b176), a `work_queue_world.local` that takes only a step of its group (`mine`). The
world is the smallest context importing the request pack: the module `tickets` with an item and a batch, a batch that
has and holds items (its relations), the backlog service that shapes an item, the batches service and the person.

The When runs `spec parse` of the requirement r1 the given block holds. The Thens read its outcome, and of its refusal
that it names the verb v1: the relation verb the line uses, in its base form ("the verb hold does not agree")."""
import re
import sys

import spec_modules
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUP = "g39"
MODULE = "tickets"
STATE = "agreement"
TEMPLATES = ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenCode")
RELATIONS = {"has": "have", "have": "have", "holds": "hold", "hold": "hold"}     # a relation's verb: its base form
INDEX = ("---\nid: bounded-context/example.org/fixture/agreement\nkind: bounded-context\ntitle: Agreement\n"
         "language: codified-2\nimports: [request]\n---\n\n# Agreement\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# Tickets\n\n## Purpose\n\n"
         "Items and batches.\n\n```model\nobject item\n\nobject batch\n  relations: has → item (many)\n"
         "  relations: holds → item (many)\n\nservice backlog\n  operation shape(item)  outcomes: done\n\n"
         "service batches\n\nactor the person kind of agent\n```\n" % MODULE)
TERMS = ("---\nid: vocabulary/example.org/fixture/%s\nkind: vocabulary\nmodule: %s\n---\n\n# The words of %s\n\n"
         "## Terms\n\n"
         "- **the person** (proper noun) → actor the person. The human who runs the tools.\n"
         "- **item** (noun) → object item. Work to do. Plural: items.\n"
         "- **batch** (noun) → object batch. Items built together. Plural: batches.\n"
         "- **shape** (verb, action) → operation backlog.shape. Forms: shapes, shaped. "
         "Frame: <actor> shapes <item>.\n"
         "- **the backlog service** (proper noun) → service backlog.\n"
         "- **the batches service** (proper noun) → service batches.\n" % (MODULE, MODULE, MODULE))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("parsing.feature") and GROUP in found.tags


def world(step):
    return step.context.setdefault(STATE, {})


def given(step):
    """The given block's requirement line, kept for the When; a requirement r1, a verb v1, a subject s1 and what they
    use, have or do not agree with: the world the When writes."""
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
    """the language service refuses this request, or names the verb v1: the relation verb the given line uses, in
    its base form, named as the verb that does not agree with its subject."""
    if not mine(step) or "ran" not in world(step):
        return False
    if step.term == "refuse":
        return then_ends(step)
    done = world(step)["ran"]
    verbs = [RELATIONS[w] for w in re.findall(r"[a-z]+", world(step)["line"]) if w in RELATIONS]
    assert verbs, world(step)["line"]
    said = r"\bthe verb %s does not agree\b" % re.escape(verbs[0])
    assert done.gave("refused") and re.search(said, done.stdout + done.stderr), done.stdout + done.stderr


for _template in TEMPLATES:
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_ends)
W.local("ThenDoes")(then_does)

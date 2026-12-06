"""Handlers of parsing's scenario of a requirement that leaves out the preposition of its verb's frame (parsing r38,
b111), a `work_queue_world.local` that takes only a step of its group (`mine`). The world is the smallest context
importing the request pack: the module `tickets` with an item, the backlog service and the person, and the verb v1
`reply` whose frame f1 `<actor> replies to <item>.` has the preposition p1 `to`; the requirement r1 uses the verb and
leaves out `to` ("the person replies the item").

The When runs `spec parse` of the requirement r1. The Thens read its outcome, and of its refusal that it names the
verb and the preposition ("the verb reply takes its object after to")."""
import re
import sys

import spec_modules
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUP = "g38"
MODULE = "tickets"
VERB, PREPOSITION = "reply", "to"
LINE = "When the person replies the item, the backlog service shall complete the request."
TEMPLATES = ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot")
INDEX = ("---\nid: bounded-context/example.org/fixture/preposition\nkind: bounded-context\ntitle: Prepositions\n"
         "language: codified-2\nimports: [request]\n---\n\n# Prepositions\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# Tickets\n\n## Purpose\n\n"
         "Items.\n\n```model\nobject item\n\nservice backlog\n  operation reply(item)  outcomes: done\n\n"
         "actor the person kind of agent\n```\n" % MODULE)
TERMS = ("---\nid: vocabulary/example.org/fixture/%s\nkind: vocabulary\nmodule: %s\n---\n\n# The words of %s\n\n"
         "## Terms\n\n"
         "- **the person** (proper noun) → actor the person. The human who runs the tools.\n"
         "- **item** (noun) → object item. Work to do. Plural: items.\n"
         "- **reply** (verb, action) → operation backlog.reply. Forms: replies, replied. "
         "Frame: <actor> replies to <item>.\n"
         "- **the backlog service** (proper noun) → service backlog.\n" % (MODULE, MODULE, MODULE))


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("parsing.feature") and GROUP in found.tags


def given(step):
    """a frame f1, a verb v1, a preposition p1, a requirement r1; the verb v1 has the frame f1, the frame f1 has the
    preposition p1, the requirement r1 uses the verb v1 and omits the preposition p1: the world the When writes."""
    return None if mine(step) else False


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
    if not mine(step) or step.term != "`spec parse`":
        return False
    build(step.repo)
    step.context["preposition_parse"] = step.run("spec", "parse", LINE)


def then_ends(step, outcome=None):
    """the language service refuses this request: `spec parse` is refused."""
    if not mine(step) or "preposition_parse" not in step.context:
        return False
    done = step.context["preposition_parse"]
    assert done.gave(outcome or "refused"), done.stdout + done.stderr


def then_does(step):
    """the language service refuses this request, or names the verb v1 or the preposition p1: its refusal says the
    verb takes its object after the preposition."""
    if not mine(step) or "preposition_parse" not in step.context:
        return False
    if step.term == "refuse":
        return then_ends(step)
    done = step.context["preposition_parse"]
    said = r"\bthe verb %s takes its object after %s\b" % (re.escape(VERB), re.escape(PREPOSITION))
    assert done.gave("refused") and re.search(said, done.stdout), done.stdout + done.stderr


for _template in TEMPLATES:
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_ends)
W.local("ThenDoes")(then_does)

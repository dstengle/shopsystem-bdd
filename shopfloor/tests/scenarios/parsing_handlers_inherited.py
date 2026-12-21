"""Handlers of parsing's scenario of a noun reached through a relation its kind inherits (parsing r58, i1701), a
`work_queue_world.local` that takes only a step of its group (`mine`). The world is the smallest context importing
the request pack: the model file the given block names, holding the block's lines (a transaction a kind of
conversation, a mailbox that holds conversations) beside the backlog service that shapes an item and the person, and
the vocabulary file the other block names, holding its entries beside theirs.

The When runs `spec parse` of the requirement line the given block holds, which keeps a transaction in a mailbox: the
model object m1 (transaction) inherits the relation r1 (mailbox holds conversation), and the line uses both through
`of-relation`. The Thens read that `spec parse` printed one logical form and completed."""
import re
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUP = "r58"
STATE = "inherited"
TEMPLATES = ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenCode")
INDEX = ("---\nid: bounded-context/example.org/fixture/inherited\nkind: bounded-context\ntitle: Inherited\n"
         "language: codified-2\nimports: [request]\n---\n\n# Inherited\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# %s\n\n## Purpose\n\n"
         "Conversations and where they are kept.\n\n```model\n%s\n\nobject item\n\nservice backlog\n"
         "  operation shape(item)  outcomes: done\n\nactor the person kind of agent\n```\n")
TERMS = ("---\nid: vocabulary/example.org/fixture/%s\nkind: vocabulary\nmodule: %s\n---\n\n# The words of %s\n\n"
         "## Terms\n\n%s\n"
         "- **the person** (proper noun) → actor the person. The human who runs the tools.\n"
         "- **item** (noun) → object item. Work to do. Plural: items.\n"
         "- **shape** (verb, action) → operation backlog.shape. Forms: shapes, shaped. Frame: <actor> shapes <item>.\n"
         "- **the backlog service** (proper noun) → service backlog.\n")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("parsing.feature") and GROUP in found.tags


def world(step):
    return step.context.setdefault(STATE, {})


def given_block(step):
    """the domain model `<path>` holds, the vocabulary file `<path>` holds: the file and the block's lines, kept for
    the When."""
    if not mine(step):
        return False
    key = "vocabulary" if "vocabulary" in step.text.split("`")[0] else "model"
    world(step)[key] = (step.names[0].strip("`"), step.docstring.strip("\n"))


def given(step):
    """The given block's requirement line, kept for the When; a model object m1, a relation r1, a requirement r2 and
    what they inherit, use and have: the world the When writes."""
    if not mine(step):
        return False
    if step.template == "GivenCode" and step.kind == "requirement" and step.quoted[0].startswith('"'):
        world(step)["line"] = step.quoted[0].strip('"')
    return None


def build(step):
    lay, w = layout.located(step.repo), world(step)
    lay.index.parent.mkdir(parents=True, exist_ok=True)
    lay.index.write_text(INDEX)
    (path, lines), (terms, entries) = w["model"], w["vocabulary"]
    model, vocabulary = step.repo / path, step.repo / terms
    module = model.stem
    model.parent.mkdir(parents=True, exist_ok=True)
    model.write_text(MODEL % (module, module.capitalize(), lines))
    vocabulary.parent.mkdir(parents=True, exist_ok=True)
    vocabulary.write_text(TERMS % (module, module, module, entries))


def runs(step):
    if not mine(step) or step.term != "`spec parse`" or "line" not in world(step):
        return False
    build(step)
    world(step)["ran"] = step.run("spec", "parse", world(step)["line"])


def then_one(step):
    """the language service returns one logical form of the requirement r2: `spec parse` printed one tree."""
    if not mine(step) or "ran" not in world(step):
        return False
    done = world(step)["ran"]
    trees = re.findall(r"^(?:\d+: )?(?:When|If|While|Where|NoPre) ", done.stdout, re.MULTILINE)
    assert done.returncode == 0 and len(trees) == 1, done.stdout + done.stderr


def then_completes(step):
    """the language service completes this request: `spec parse` exits 0."""
    if not mine(step) or "ran" not in world(step):
        return False
    done = world(step)["ran"]
    assert done.returncode == 0, done.stdout + done.stderr


for _template in TEMPLATES:
    W.local(_template)(given)
W.local("GivenCodeText")(given_block)
W.local("WhenRuns")(runs)
W.local("ThenPrints")(then_one)
W.local("ThenDoes")(then_one)
W.local("ThenExitsOk")(then_completes)

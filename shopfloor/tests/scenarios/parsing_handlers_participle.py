"""Handlers of parsing's scenarios of a verb whose entry gives no participle form (parsing r35, r36, b93), each a
`work_queue_world.local` that takes only a step of their groups (`mine`). The world is the smallest context importing
the domain-request pack whose words the given block's line uses: the module the vocabulary file is of (its stem), with
a session (a kind of agent), an item and a batch, the backlog service that shapes an item and the batches service, and
the person; the vocabulary file holds their terms and then the given block's entry, and the model the operation the
entry names, on its service, its one parameter the kind the entry's frame takes as object.

The When runs `spec parse` of the requirement r1 the given block holds. The Thens read its outcome, and of a refusal
that it names the verb, as the passive's refusal does ("the verb stop takes a subject")."""
import re
import sys

import spec_modules
from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUPS = {"g35", "g36"}
TEMPLATES = ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot", "GivenCode", "GivenCodeText")
ENTRY = re.compile(r"^\s*- \*\*(?P<verb>[a-z ]+)\*\* \(verb, \w+\) → operation (?P<service>[\w ]+)\.(?P<op>\w+)\..*"
                   r"Frame: <\w+> \S+ <(?P<object>[\w ]+)>")
STATE = "participle"
INDEX = ("---\nid: bounded-context/example.org/fixture/participle\nkind: bounded-context\ntitle: Participles\n"
         "language: codified-2\nimports: [request]\n---\n\n# Participles\n")
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# %s\n\n## Purpose\n\n"
         "Items and batches.\n\n```model\nobject session kind of agent\nobject item\nobject batch\n\n"
         "service backlog\n  operation shape(item)  outcomes: done\n\nservice batches\n\n"
         "actor the person kind of agent\n```\n")
TERMS = ("---\nid: vocabulary/example.org/fixture/%s\nkind: vocabulary\nmodule: %s\n---\n\n# The words of %s\n\n"
         "## Terms\n\n"
         "- **the person** (proper noun) → actor the person. The human who runs the tools.\n"
         "- **session** (noun) → object session. A conversation. Plural: sessions.\n"
         "- **item** (noun) → object item. Work to do. Plural: items.\n"
         "- **batch** (noun) → object batch. Items built together. Plural: batches.\n"
         "- **shape** (verb, action) → operation backlog.shape. Forms: shapes, shaped. Frame: <actor> shapes <item>.\n"
         "- **the backlog service** (proper noun) → service backlog.\n"
         "- **the batches service** (proper noun) → service batches.\n")


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and found.feature.filename.endswith("parsing.feature") and bool(GROUPS & set(found.tags))


def world(step):
    return step.context.setdefault(STATE, {"entries": []})


def given(step):
    """The given block's vocabulary entry and requirement line, kept for the When; a verb v1, a perfect or passive
    form p1, a requirement r1 and what they have or use: the world the When writes."""
    if not mine(step):
        return False
    if step.template == "GivenCodeText":
        world(step)["entries"].append((step.names[0].strip("`"), step.docstring.strip()))
    elif step.template == "GivenCode" and step.kind == "requirement":
        world(step)["line"] = step.quoted[0].strip('"')
    return None


def operation(repo, module, entry):
    """Add the operation the vocabulary entry names to its service in the model file of `module`."""
    found = ENTRY.match(entry)
    assert found, entry
    model = spec_modules.path(repo, module)
    service = "service %s\n" % found["service"]
    text = model.read_text()
    assert service in text, (service, text)
    model.write_text(text.replace(service, "%s  operation %s(%s)  outcomes: done\n" % (
        service, found["op"], found["object"]), 1))
    return found["verb"]


def build(step):
    """The world: its index, the model file of the vocabulary file's module and the vocabulary file, its terms with
    each given entry after them, and the operation each entry names."""
    world(step)["verbs"] = verbs = []
    for rel, entry in world(step)["entries"]:
        vocabulary = step.repo / rel
        module = vocabulary.stem
        if not vocabulary.is_file():
            index = layout.located(step.repo).index
            index.parent.mkdir(parents=True, exist_ok=True)
            index.write_text(INDEX)
            model = spec_modules.path(step.repo, module)
            model.parent.mkdir(parents=True, exist_ok=True)
            model.write_text(MODEL % (module, module.capitalize()))
            vocabulary.parent.mkdir(parents=True, exist_ok=True)
            vocabulary.write_text(TERMS % (module, module, module))
        vocabulary.write_text(vocabulary.read_text() + entry + "\n")
        verbs.append(operation(step.repo, module, entry))


def runs(step):
    if not mine(step) or "line" not in world(step):
        return False
    build(step)
    world(step)["ran"] = step.run("spec", "parse", world(step)["line"])


def then_ends(step, outcome=None):
    """the language service completes this request, or refuses it."""
    if not mine(step) or "ran" not in world(step):
        return False
    done = world(step)["ran"]
    outcome = outcome or ("refused" if step.template == "ThenExitsErr" else "done")
    assert done.gave(outcome), done.stdout + done.stderr


def then_does(step):
    """the language service refuses this request, or names the verb v1: the given entry's verb in what it printed."""
    if not mine(step) or "ran" not in world(step):
        return False
    if step.term in ("refuse", "complete"):
        return then_ends(step, "refused" if step.term == "refuse" else "done")
    done, verb = world(step)["ran"], world(step)["verbs"][0]
    assert re.search(r"\bthe verb %s\b" % re.escape(verb), done.stdout + done.stderr), done.stdout + done.stderr


for _template in TEMPLATES:
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenExitsErr")(then_ends)
W.local("ThenExitsOk")(then_ends)
W.local("ThenDoes")(then_does)
for _key in (("GivenCodeText", "vocabulary file"), ("GivenCode", "requirement")):   # the keys `features vocab --check`
    sys.modules["vocab"].handler(*_key)(given)                                        # reads, which LOCAL takes first

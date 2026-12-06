"""Handlers of checking's scenario of a relation whose phrase stands for no preposition and that no term means (r192,
b186), each a `work_queue_world.local` that takes only a step of its group (`mine`). The world is the smallest
codified-2 context, written at the When: its index and the model file the given block names, holding the block's
lines under its frontmatter, with no vocabulary; the relation r1 is the block's one relation, its phrase r2 (as
`counters`) neither `has`, `holds` nor a preposition. `spec check` is run; the Thens read its exit and its output."""
import re
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUP = "g192"
STATE = "phrase_check"
INDEX = ("---\nid: bounded-context/example.org/fixture/phrases\nkind: bounded-context\ntitle: Phrases\n"
         "language: codified-2\nimports: []\n---\n\n# Phrases\n\nA context whose model holds one relation.\n")
MODULE = "---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# %s\n\n```model\n%s\n```\n"
RELATION = re.compile(r"^object (\S+)\n\s+relations: ([^→]+?) →", re.MULTILINE)


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "checking" and GROUP in found.tags


def given_model(step):
    """the domain model `<path>` holds the block: the model file and its lines, kept for the When."""
    if not mine(step):
        return False
    step.context[STATE] = {"path": step.names[0].strip("`"), "model": step.docstring.strip("\n")}


def given(step):
    """a relation r1, a relation phrase r2; r2 stands for no preposition, r1 has r2, no term means r1: the block's
    relation and its phrase, with no vocabulary entry naming it."""
    return None if mine(step) else False


def runs(step):
    if not mine(step) or step.term != "`spec check`":
        return False
    world = step.context[STATE]
    lay = layout.located(step.repo)
    lay.spec.mkdir(parents=True, exist_ok=True)
    lay.index.write_text(INDEX)
    model = step.repo / world["path"]
    model.parent.mkdir(parents=True, exist_ok=True)
    model.write_text(MODULE % (model.stem, model.stem.capitalize(), world["model"]))
    world["result"] = step.run("spec", "check")


def relation(step):
    """The relation the check names: `<module>.<object>.<phrase>` of the block's relation."""
    world = step.context[STATE]
    obj, phrase = RELATION.search(world["model"]).groups()
    return "%s.%s.%s" % (Path(world["path"]).stem, obj, phrase.strip())


def then_names(step):
    """the specification service names the relation r1: a row of `spec check`'s output names it."""
    if not mine(step) or "result" not in step.context.get(STATE, {}) or step.term != "name":
        return False
    done = step.context[STATE]["result"]
    assert re.search(r"(?m)^\s*%s\b" % re.escape(relation(step)), done.stdout), done.stdout + done.stderr


def then_completes(step):
    """the specification service completes this request: `spec check` exits 0."""
    if not mine(step) or "result" not in step.context.get(STATE, {}):
        return False
    done = step.context[STATE]["result"]
    assert done.returncode == 0, done.stdout + done.stderr


W.local("GivenCodeText")(given_model)
for _template in ("GivenK", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(then_names)
W.local("ThenExitsOk")(then_completes)
sys.modules["vocab"].handler("GivenCodeText", "domain model")(given_model)     # the key `features vocab --check` reads

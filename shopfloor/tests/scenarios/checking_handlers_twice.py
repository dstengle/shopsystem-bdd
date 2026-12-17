"""Handlers of checking's scenario of a relation row declared twice on one model object (r231, i1701), each a
`work_queue_world.local` that takes only a step of its group (`mine`). The world is the smallest codified-2 context,
written at the When: its index and the model file the given block names, holding the block's lines under its
frontmatter, with no vocabulary; the relation row r1 is the block's row its object declares twice, which violates
v_t10. `spec check` is run; the Thens read that it failed and that its v_t10 problem names the row."""
import re
import sys
from pathlib import Path

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
GROUP = "g231"
STATE = "twice_check"
INDEX = ("---\nid: bounded-context/example.org/fixture/twice\nkind: bounded-context\ntitle: Twice\n"
         "language: codified-2\nimports: []\n---\n\n# Twice\n\nA context whose model declares one relation twice.\n")
MODULE = "---\nid: module/example.org/fixture/%s\nkind: module\nimports: []\n---\n\n# %s\n\n```model\n%s\n```\n"
ROW = re.compile(r"^object (\S+)\n((?:\s+relations: .*\n?)+)", re.MULTILINE)
PHRASES = {"holds": "in", "has": "of"}     # a model relation's phrase: the word of the relation row it gives


def mine(step):
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return found is not None and Path(found.feature.filename).stem == "checking" and GROUP in found.tags


def given_model(step):
    """the domain model `<path>` holds the block: the model file and its lines, kept for the When."""
    if not mine(step):
        return False
    step.context[STATE] = {"path": step.names[0].strip("`"), "model": step.docstring.strip("\n")}


def given(step):
    """a relation row r1; the relation row r1 violates `v_t10`: the block's row declared twice."""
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


def twice(step):
    """(from kind, word, to kind) of the block's row its object declares twice."""
    for obj, lines in ROW.findall(step.context[STATE]["model"]):
        said = [re.match(r"\s+relations: (\S+) → (\S+)", line).groups() for line in lines.splitlines() if line]
        for phrase, other in said:
            if said.count((phrase, other)) > 1:
                return other, PHRASES.get(phrase, phrase), obj
    raise AssertionError("the given block declares no relation twice")


def then_names(step):
    """the specification service names the relation row r1: a line under v_t10 in `spec check`'s output names the
    row."""
    if not mine(step) or "result" not in step.context.get(STATE, {}) or step.term != "name":
        return False
    done = step.context[STATE]["result"]
    section = re.search(r"(?m)^v_t10 .*\n((?:[ \t]+.*\n?)*)", done.stdout)
    row = r"\b%s\b" % r"\s+".join(re.escape(w) for w in twice(step))
    assert section and re.search(row, section.group(1)), done.stdout + done.stderr


def then_fails(step):
    """the specification service fails this check: `spec check` exits non-zero."""
    if not mine(step) or "result" not in step.context.get(STATE, {}):
        return False
    done = step.context[STATE]["result"]
    assert done.returncode != 0, done.stdout + done.stderr


W.local("GivenCodeText")(given_model)
for _template in ("GivenK", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRuns")(runs)
W.local("ThenDoes")(then_names)
W.local("ThenExitsErr")(then_fails)

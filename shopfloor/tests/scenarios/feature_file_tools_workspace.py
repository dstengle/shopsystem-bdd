"""The workspace of an audit (scenarios r53, i1437): a feature and its step's handler a workspace holds and the base
checkout does not. The base checkout, the scenario's repository the command is run from, is a context whose feature
`features/shelf.feature` holds one step, `Given a book b1`, and which holds no handler; the workspace (a folder of
the repository named by it, as a task's worktree is) holds the same context and feature and, under its tests' scenarios
folder, a handler module that claims that step's key. `features vocab --check` is run with the workspace as its
`--root`, given before the subcommand (`args`): the base checkout's handlers would leave the step unbound."""
from plumbing import layout

CAPABILITY = ("---\nid: capability/ex.com/prod/ctx/shelf\ntitle: shelf\nnarrator: a client\ngroup: service\n"
              "language: codified-2\nrests_on: []\nretired: []\n---\n# shelf\n## Purpose\nSomething.\n## Terms\n"
              "- **book** (noun): a thing.\n## Behaviour\n## Not yet\n## Dropped\n")
STEP = "a book b1"
FEATURE = ("# generated from spec/capabilities/shelf.md by features generate; do not edit\nFeature: shelf\n"
           "  Narrator: a client\n  @g1 @r1\n  Scenario: Lending\n    Given %s\n" % STEP)
HANDLER = ('import sys\n\n\n@sys.modules["vocab"].handler("GivenK", "book")\ndef given_book(step):\n'
           '    """The step `Given a book b1`."""\n')


def mine(w):
    return any(k == "workspace" for k in w["kinds"].values())


def _context(folder, index):
    """A context at `folder`: its index, the capability shelf and its feature."""
    lay = layout.located(folder)
    for path, text in ((lay.index, index), (lay.capability("shelf"), CAPABILITY), (lay.feature("shelf"), FEATURE)):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return lay


def prepare(step, w, facts, index):
    """The base checkout and the workspace the Givens describe, written; the features arguments the audit runs with:
    the workspace as `--root` before the subcommand, the feature as its path from the workspace."""
    (space,) = [n for n, k in w["kinds"].items() if k == "workspace"]
    assert any(b == ("no", "handler") for v, a, b, pos in w["facts"] if v == "holds" and pos), w["facts"]
    folder = step.repo / space
    _context(step.repo, index)     # the base checkout: no handler
    ws = _context(folder, index)
    feature = ws.relative(ws.feature("shelf"))
    for f, s in facts(w, "has", ("feature",), ("step",)):
        w["values"][f], w["values"][s] = feature, STEP
    for f in [f for s, f in facts(w, "holds", ("workspace",), ("feature",)) if s == space]:
        w["values"][f] = feature
    for h in [h for s, h in facts(w, "holds", ("workspace",), ("handler",)) if s == space]:
        handler = ws.scenarios / "shelf_handlers.py"
        handler.parent.mkdir(parents=True, exist_ok=True)
        handler.write_text(HANDLER)
        w["values"][h] = ws.relative(handler)
    w["values"][space] = str(folder)
    return ["--root", str(folder)], [feature]

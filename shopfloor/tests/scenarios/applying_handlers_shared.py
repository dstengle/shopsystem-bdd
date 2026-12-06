"""Handlers of applying's scenario of an item that holds a term of the shared vocabulary (r70, b398),
`work_queue_world.local`s tried before applying_handlers' own, each taking only a step of a scenario of its group
(`mine`). The world, built at the When (applying_handlers' `applied`) on readiness_world's codified spec with the
domain-model fixture beside it (applying_handlers' `fixture`), so the Givens record nothing: the item i1 (`b1`) holding
a line of notebook and, in its `### shared model` block, the term t1 `the keeper`, an entry of the actor the person.
The Thens read the reply's changed paths and `spec/vocabulary/shared.md`: the entry at the end of its `## Terms`."""
import sys

import spec_vocabulary
from plumbing import layout

A = next(m for m in list(sys.modules.values())
         if str(getattr(m, "__file__", "") or "").endswith("/applying_handlers.py"))   # loaded before this, by name
W, world = A.W, A.world
GROUPS = ("g70",)
ENTRY = "- **the keeper** (proper noun) → actor the person. The human who keeps the notes."
BLOCK = ("### notebook\n\n#### [g10] An active note archived is kept\n- [r10] While a note is `active`, when the "
         "person archives the note, the notes service shall keep the note.\n\n### shared model\n\n" + ENTRY)


def mine(step):
    return A.group(step, GROUPS) is not None


def given(step):
    """A Given of this group: what the world builds at the When."""
    if not mine(step):
        return False
    world(step)


def _world(step):
    A.fixture(step)
    return BLOCK


def requests(step):
    """`the batches service applies the item i1 to the specification s1`: the world built, the item applied."""
    if not mine(step) or step.template != "WhenRequests":
        return False
    A.applied(step, _world)


def then(step):
    """`this shared vocabulary has the term t1`: shared.md's `## Terms` ends with the entry, after the fixture's own;
    `keeps this shared vocabulary`: shared.md, which the apply changed."""
    if not mine(step) or "tree" not in world(step):
        return False
    w, tree = world(step), world(step)["tree"]
    path = layout.located(tree).vocabulary / ("%s.md" % spec_vocabulary.SHARED)
    text = A.kept(step, layout.located(tree).relative(path))
    if "has the term t1" in step.text:
        lines = text.rstrip("\n").split("\n")
        assert lines[-1] == ENTRY and "the person" in text and "## Terms" in lines, text
    elif "keeps this shared vocabulary" not in step.text:
        raise AssertionError("applying_handlers_shared takes no Then %s: %s" % (step.template, step.text))
    assert w["response"].outcome == "done", w["response"]


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
W.local("ThenDoes")(then)

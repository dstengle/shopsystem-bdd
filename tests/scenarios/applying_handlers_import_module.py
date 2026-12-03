"""Handlers of applying's scenario of an item that imports a module (r69, b1061), `work_queue_world.local`s tried
before applying_handlers' own, each taking only a step of a scenario of its group (`mine`). The world, built at the
When (applying_handlers' `applied`) on readiness_world's codified spec with the domain-model fixture beside it
(applying_handlers' `fixture`), so the Givens record nothing: an empty module `plots` beside the fixture's notes, the
module m1 (m2 of the Thens) of the capability c1 `notebook`; the item i1 (`b1`) holding a line of notebook and the
import `- module `plots` into notes`. The Thens read the reply's changed paths and the specification's files: notes'
model file importing `plots`, notebook kept in notes."""
import sys

import backlog_module_move_lay
from plumbing import shop_files

A = next(m for m in list(sys.modules.values())
         if str(getattr(m, "__file__", "") or "").endswith("/applying_handlers.py"))   # loaded before this, by name
W, world = A.W, A.world
GROUPS = ("g69",)
MODULE, TARGET, CAPABILITY = "plots", "notes", "notebook"
NOTEBOOK = ("### notebook\n\n#### [g10] An active note archived is kept\n- [r10] While a note is `active`, when the "
            "person archives the note, the notes service shall keep the note.\n\n### imports\n\n"
            "- module `%s` into %s" % (MODULE, TARGET))
MODEL = ("---\nid: module/example.org/fixture/plots\nkind: module\nimports: []\n---\n\n# Plots\n\n## Purpose\n\n"
         "The plots notes are kept for.\n\n```model\n```\n")


def mine(step):
    return A.group(step, GROUPS) is not None


def given(step):
    """A Given of this group: what the world builds at the When."""
    if not mine(step):
        return False
    world(step)


def _world(step):
    A.fixture(step)
    (step.repo / "spec" / "modules" / ("%s.md" % MODULE)).write_text(MODEL)
    return NOTEBOOK


def requests(step):
    """`the batches service applies the item i1 to the specification s1`: the world built, the item applied."""
    if not mine(step) or step.template != "WhenRequests":
        return False
    A.applied(step, _world)


def then(step):
    """`the module m2 imports `plots``: notes' model file imports it, the apply changed it; `the module m2 holds the
    capability c1`: notebook's `module:` is notes; `keeps the capability c1`: its file kept, which the apply changed."""
    if not mine(step) or "tree" not in world(step):
        return False
    w, tree = world(step), world(step)["tree"]
    assert w["response"].outcome == "done", w["response"]
    changed = w["response"].content["changed"]
    capability = tree / "spec" / "capabilities" / ("%s.md" % CAPABILITY)
    if "imports" in step.text:
        model = tree / "spec" / "modules" / ("%s.md" % TARGET)
        assert MODULE in backlog_module_move_lay._imported(model.read_text()), model.read_text()
        assert "spec/modules/%s.md" % TARGET in changed, w["response"]
    elif "holds the capability c1" in step.text:
        assert shop_files.frontmatter(capability.read_text())[0].get("module") == TARGET, capability.read_text()
    elif "keeps the capability c1" in step.text:
        assert capability.is_file() and "spec/capabilities/%s.md" % CAPABILITY in changed, w["response"]
    else:
        raise AssertionError("applying_handlers_import_module takes no Then %s: %s" % (step.template, step.text))


for _template in ("GivenK", "GivenK_A", "GivenDoes", "GivenDoesNot"):
    W.local(_template)(given)
W.local("WhenRequests")(requests)
W.local("ThenDoes")(then)

"""items#r78's Givens (b1061), `local` handlers loaded after readiness_handlers_givens.py and so tried before it, in a
context with a domain model (tests/scripts/fixtures/domain-model/'s spec, beside it a module `plots` declaring
`object plot` and its layer the noun `plot`, which notes' model file does not import): the item holds a line of
notebook (module notes) that uses `plot` and its `### imports` block imports `plots` into notes, so the line reads the
term once the item is laid and the bar raises no v_m1."""
import importlib.util
import shutil
import sys

import spec_modules
from plumbing import layout, plugin_home


def shared(name, file):
    """A world module loaded once by path, the one the other handler modules load under the same name."""
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, layout.located(plugin_home.PLACE).scenarios / file)
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


W = shared("shop_work_queue_world", "work_queue_world.py")
B = shared("shop_backlog_world", "backlog_world.py")
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model").spec
MODEL = ("---\nid: module/example.org/fixture/plots\nkind: module\nimports: []\n---\n\n# Plots\n\n## Purpose\n\n"
         "The plots notes are kept for.\n\n```model\nobject plot\n  attributes: name (text)\n```\n")
LAYER = ("---\nid: vocabulary/example.org/fixture/plots\nkind: vocabulary\nmodule: plots\n---\n\n# The words of plots"
         "\n\n## Terms\n\n- **plot** (noun) → object plot. A piece of ground a note is kept for.\n")
BLOCK = ("### notebook\n\n#### [g10] A plot is kept when an active note is archived\n- [r10] While a note is `active`, "
         "when the person archives the note, the notes service shall keep a plot.\n\n### imports\n\n"
         "- module `plots` into notes")


def mine(step):
    """True when the step is of items' scenario of r78."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None and "r78" in found.tags


def _spec(step):
    """The fixture's spec over the repository's `spec/`, once, with the module plots and its layer."""
    if step.context.get("model_spec"):
        return
    shutil.copytree(FIXTURE, layout.located(step.repo).spec, dirs_exist_ok=True)
    spec_modules.path(step.repo, "plots").write_text(MODEL)
    (layout.located(step.repo).vocabulary / "plots.md").write_text(LAYER)
    step.context["model_spec"] = True


@W.local("GivenK")
def given_named(step):
    """`a module m1`, `a term t1`, `a requirement r1`: the world laid; the item's block names each."""
    if not mine(step) or step.kind not in ("module", "term", "requirement"):
        return False
    _spec(step)
    return None


@W.local("GivenDoes")
def given_does(step):
    """the item i1 imports the module m1: the item written, its line of notebook using `plot` and its imports block
    importing plots into notes; the module m1 holds the term t1, the requirement r1 uses the term t1, the item i1
    holds the requirement r1: so the world and the item as written do."""
    if not mine(step):
        return False
    if step.term in ("imports", "import") and step.subject.startswith("the item "):
        B.write_item(step, step.names[0], sections={"Requirements": BLOCK})
    elif step.term not in ("holds", "hold", "uses", "use"):
        return False
    return None

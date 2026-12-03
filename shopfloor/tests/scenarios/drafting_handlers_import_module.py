"""drafting's module imported into an item with a capability (drafting r127-r129, b1061), in a context with a domain
model (tests/scripts/fixtures/domain-model/'s spec). Each a `local` handler that takes a step of those scenarios
(`mine`) and returns False on any other: the module m1 `plots`, an empty model file (none, when a Given says the domain
model does not hold it), the capability c1 `beds` of the module `watering`, whose model file imports `plots` when a
Given says so; the item, written at the When, holding a line of notebook; `work line --into beds --module-import plots`
(no `--into` when the When names no capability) run on it; and the Thens read the item back, as committed, or the
refusal and what it names."""
import re
import shutil
import sys

import spec_modules
from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
local = W.local
TAGS = {"r127", "r128", "r129"}
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model").spec
BLOCK = ("### notebook\n\n#### [g10] An active note archived is kept\n- [r10] While a note is `active`, when the person "
         "archives the note, the notes service shall keep the note.")
MODULE, TARGET, CAPABILITY = "plots", "watering", "beds"
KEPT = "- module `%s` into %s" % (MODULE, TARGET)
MODEL = ("---\nid: module/example.org/fixture/%s\nkind: module\nimports: [%s]\n---\n\n# %s\n\n## Purpose\n\n"
         "The %s.\n\n```model\n```\n")
CAPABILITY_FILE = ("---\nid: capability/example.org/fixture/beds\ntitle: Beds\nnarrator: the person\ngroup: service\n"
                   "module: watering\nlanguage: codified-2\nretired: [g1, r1]\nunbuilt: []\n---\n\n# Beds\n\n"
                   "## Purpose\n\nBeds.\n\n## Behaviour\n\n")


def mine(step):
    """True when the step is of drafting's scenarios of r127-r129."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return sys.modules["vocab"].origin(step.request.node) == "drafting" and found is not None \
        and bool(TAGS & set(found.tags))


def _world(step):
    """{absent: whether the domain model does not hold the module, imported: whether watering imports it}, the
    fixture's spec copied once."""
    world = step.context.get("importing module")
    if world is None:
        shutil.copytree(FIXTURE, layout.located(step.repo).spec, dirs_exist_ok=True)
        world = step.context["importing module"] = {"absent": False, "imported": False}
    return world


@local("GivenK")
def given_named(step):
    """a module m1, a capability c1: the fixture's spec, the module and capability written at the When."""
    if not mine(step) or step.kind not in ("module", "capability"):
        return False
    _world(step)
    return None


@local("GivenDoes")
def given_held(step):
    """the `watering` module holds the capability c1; the `watering` module imports `plots`."""
    if not mine(step) or step.term not in ("holds", "hold", "imports", "import"):
        return False
    if step.term in ("imports", "import"):
        _world(step)["imported"] = True
    _world(step)
    return None


@local("GivenDoesNot")
def given_absent(step):
    """this domain model does not hold the module m1: no model file of it."""
    if not mine(step) or step.term not in ("holds", "hold") or "the module m1" not in step.text:
        return False
    _world(step)["absent"] = True
    return None


def _modules(step, world):
    if not world["absent"]:
        spec_modules.path(step.repo, MODULE).write_text(MODEL % (MODULE, "", "Plots", "plots beds stand on"))
    spec_modules.path(step.repo, TARGET).write_text(
        MODEL % (TARGET, MODULE if world["imported"] else "", "Watering", "beds watered"))
    layout.located(step.repo).capability(CAPABILITY).write_text(CAPABILITY_FILE)


@local("WhenRuns")
def import_module(step):
    """`work line <item> --module-import plots [--into beds]` (the request re-keyed by the CLI contract)."""
    options = {code.strip("`") for code, _ in getattr(step, "options", ()) or ()}
    if not mine(step) or "--module-import" not in options:
        return False
    world = _world(step)
    _modules(step, world)
    item = re.search(r"\bthe item (i\d+)", step.text).group(1)
    step.context["declared"] = item
    B.write_item(step, item, status="shaped", sections={"Requirements": BLOCK})
    world["before"] = (step.repo / step.context["items"][item]).read_text()
    into = ("--into", CAPABILITY) if "--into" in options else ()
    B.run_work(step, "line", B.ident(item), *into, "--module-import", MODULE)
    return None


def _item_text(step):
    return (step.repo / step.context["items"][step.context["declared"]]).read_text()


@local("ThenDoes")
def kept(step):
    """the drafting service refuses this request: an error exit that is no usage error, the item unchanged; names the
    module m1 (`plots`): the output names it; keeps the item i1, the item i1 imports the module m1: the run committed
    the item, its `### imports` block holding the module's line."""
    if not mine(step):
        return False
    done, world = step.context["result"], _world(step)
    if step.term == "refuse":
        assert done.returncode != 0 and "usage:" not in done.stderr, (done.stdout, done.stderr)
        assert _item_text(step) == world["before"], _item_text(step)
        return None
    if step.term == "name":
        assert MODULE in done.stdout + done.stderr, (done.stdout, done.stderr)
        return None
    assert done.returncode == 0, (done.stdout, done.stderr)
    rel = step.context["items"][step.context["declared"]]
    assert not W.git(step.repo, "status", "--porcelain", "--", rel).strip(), step.text
    text = W.git(step.repo, "show", "HEAD:%s" % rel).split("\n")
    if step.term in ("import", "imports"):
        assert "### imports" in text and KEPT in text, (step.text, text)
    return None

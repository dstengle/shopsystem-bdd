"""drafting's capability retired in an item (drafting r133-r135, b101), in a context with a domain model
(tests/scripts/fixtures/domain-model/'s spec). Each a `local` handler that takes a step of those scenarios (`mine`)
and returns False on any other: the capability c1 `shelves` of the module notes, holding only retired ids, or the
requirement `shelves#r1` when a Given says it has the requirement r1; the design-decision d1 `shelves-retired` when a
Given names it; the item, written at the When, holding a line of notebook; `work retire capability --capability
shelves --item <item> --design-decision shelves-retired` run (no `--design-decision` when the When says without one);
and the Thens read the item back, as committed, or the refusal and what it names."""
import re
import shutil
import sys

from plumbing import layout, plugin_home

W = sys.modules["shop_work_queue_world"]
B = sys.modules["shop_backlog_world"]
local = W.local
TAGS = {"r133", "r134", "r135"}
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model").spec
BLOCK = ("### notebook\n\n#### [g10] An active note archived is kept\n- [r10] While a note is `active`, when the person "
         "archives the note, the notes service shall keep the note.")
NAME, SLUG = "shelves", "shelves-retired"
NAMES = {"capability": NAME, "requirement": "%s#r1" % NAME}
KEPT = "- capability `%s` by design-decision/%s" % (NAME, SLUG)
KINDS = ("capability", "item", "design-decision", "requirement")
CAPABILITY = ("---\nid: capability/example.org/fixture/domain-model/shelves\nkind: capability\ntitle: Shelves\n"
              "narrator: the person\ngroup: service\nmodule: notes\nspecifies: service notes\nlanguage: codified-2\n"
              "retired: [%s]\nunbuilt: []\n---\n\n# Shelves\n\n## Purpose\n\nShelves.\n\n## Behaviour\n%s")
LINE = "\n### [g1] A note added is kept\n- [r1] When the person adds a note, the notes service shall keep the note.\n"
DECISION = ("---\nid: design-decision/example.org/fixture/domain-model/%s\nkind: design-decision\n"
            "summary: \"Shelves are no longer kept.\"\ndate: 2026-12-06\nstatus: accepted\ntier: judgement\n---\n\n"
            "# Shelves retired\n\n## Decision\n\nShelves are no longer kept.\n" % SLUG)


def mine(step):
    """True when the step is of drafting's scenarios of r133-r135."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return sys.modules["vocab"].origin(step.request.node) == "drafting" and found is not None \
        and bool(TAGS & set(found.tags))


def _world(step):
    """{held: whether shelves has a live requirement, decided: whether the decision is written}, the fixture's spec
    copied once."""
    world = step.context.get("retiring capability")
    if world is None:
        shutil.copytree(FIXTURE, layout.located(step.repo).spec, dirs_exist_ok=True)
        world = step.context["retiring capability"] = {"held": False, "decided": False}
    return world


@local("GivenK")
def given_named(step):
    """a capability c1, an item i1, a design-decision d1, a requirement r1: written at the When."""
    if not mine(step) or step.kind not in KINDS:
        return False
    if step.kind == "design-decision":
        _world(step)["decided"] = True
    _world(step)
    return None


@local("GivenDoes")
def given_held(step):
    """the capability c1 has the requirement r1."""
    if not mine(step) or step.term not in ("has", "have"):
        return False
    _world(step)["held"] = True
    return None


def _spec(step, world):
    lay = layout.located(step.repo)
    lay.capability(NAME).write_text(CAPABILITY % (("", LINE) if world["held"] else ("g1, r1", "")))
    if world["decided"]:
        lay.decisions.mkdir(parents=True, exist_ok=True)
        (lay.decisions / ("0001-%s.md" % SLUG)).write_text(DECISION)


@local("WhenRuns")
def retire(step):
    """`work retire capability --capability shelves --item <item> [--design-decision shelves-retired]`."""
    if not mine(step) or "`work retire capability`" not in step.text:
        return False
    world = _world(step)
    _spec(step, world)
    item = re.search(r"\bthe item (i\d+)", step.text).group(1)
    step.context["declared"] = item
    B.write_item(step, item, status="shaped", sections={"Requirements": BLOCK})
    world["before"] = (step.repo / step.context["items"][item]).read_text()
    decided = () if "without" in step.text or not world["decided"] else ("--design-decision", SLUG)
    B.run_work(step, "retire", "capability", "--capability", NAME, "--item", B.ident(item), *decided)
    return None


def _item_text(step):
    return (step.repo / step.context["items"][step.context["declared"]]).read_text()


@local("ThenDoes")
def kept(step):
    """the drafting service refuses this request: an error exit that is no usage error, the item unchanged; names the
    capability c1 (requirement r1): the output names it; keeps the item i2, the item i2 retires the capability c1: the
    run committed the item, its `### retirements` block holding the capability's line."""
    if not mine(step):
        return False
    done, world = step.context["result"], _world(step)
    if step.term == "refuse":
        assert done.returncode != 0 and "usage:" not in done.stderr, (done.stdout, done.stderr)
        assert _item_text(step) == world["before"], _item_text(step)
        return None
    if step.term == "name":
        name = NAMES[re.search(r"\b(capability|requirement) [cr]\d+", step.text).group(1)]
        assert name in done.stdout + done.stderr, (done.stdout, done.stderr)
        return None
    assert done.returncode == 0, (done.stdout, done.stderr)
    rel = step.context["items"][step.context["declared"]]
    assert not W.git(step.repo, "status", "--porcelain", "--", rel).strip(), step.text
    text = W.git(step.repo, "show", "HEAD:%s" % rel).split("\n")
    if step.term in ("retire", "retires"):
        assert "### retirements" in text and KEPT in text, (step.text, text)
    return None

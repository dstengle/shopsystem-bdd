"""drafting's term written into the shared vocabulary for an item (drafting r131, r132, b398), in a context with a
domain model (tests/scripts/fixtures/domain-model/'s spec, whose `spec/vocabulary/shared.md` holds `the person`). Each
a `local` handler that takes a step of those scenarios (`mine`) and returns False on any other: the term t1 an entry of
the actor the person, `the person` when a Given says this shared vocabulary has it, else `the keeper`; the item,
written at the When, `shaped` with no requirement lines; `work line <item> --shared --term <t1>` run on it; and the
Thens read the item back, as committed, or the refusal, the item unchanged, and what it names."""
import re
import shutil
import sys

from plumbing import layout, plugin_home

W, B = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world"))
local = W.local
TAGS = {"r131", "r132"}
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model").spec
ENTRY = "- **%s** (proper noun) → actor the person. The human who keeps the notes."
HELD, NEW = "the person", "the keeper"
OPERATION = "drafting.write into shared vocabulary"


def mine(step):
    """True when the step is of drafting's scenarios of r131 and r132."""
    found = sys.modules["vocab"].vocab4.requested.scenario(step.request.node)
    return sys.modules["vocab"].origin(step.request.node) == "drafting" and found is not None \
        and bool(TAGS & set(found.tags))


def _world(step):
    """{word: the term's word}, the fixture's spec copied once."""
    world = step.context.get("shared vocabulary")
    if world is None:
        shutil.copytree(FIXTURE, layout.located(step.repo).spec, dirs_exist_ok=True)
        world = step.context["shared vocabulary"] = {"word": NEW}
    return world


@local("GivenK")
def given_named(step):
    """a term t1: the entry above."""
    if not mine(step) or step.kind != "term":
        return False
    _world(step)
    return None


@local("GivenDoes")
def given_has(step):
    """this shared vocabulary has the term t1: the term's word the one shared.md holds."""
    if not mine(step) or step.term not in ("has", "have"):
        return False
    _world(step)["word"] = HELD
    return None


@local("WhenRuns")
def write(step):
    """`work line <item> --shared --term <t1>` (the request re-keyed by the CLI contract to its operation, whose flag
    `--shared` the When names no value of)."""
    if not mine(step) or getattr(step, "operation", None) != OPERATION:
        return False
    world = _world(step)
    item = re.search(r"\bthe item (i\d+)", step.text).group(1)
    step.context["declared"] = item
    B.write_item(step, item, status="shaped")
    world["before"] = (step.repo / step.context["items"][item]).read_text()
    B.run_work(step, "line", B.ident(item), "--shared", "--term", ENTRY % world["word"])
    return None


def _item_text(step):
    return (step.repo / step.context["items"][step.context["declared"]]).read_text()


@local("ThenDoes")
def kept(step):
    """the drafting service refuses this request: an error exit that is no usage error, the item unchanged; names the
    term t1: the output names its word; the item i1 holds the term t1, the drafting service keeps it: committed under
    the item's `### shared model` block."""
    if not mine(step):
        return False
    done, world = step.context["result"], _world(step)
    if step.term == "refuse":
        assert done.returncode != 0 and "usage:" not in done.stderr, (done.stdout, done.stderr)
        assert _item_text(step) == world["before"], _item_text(step)
        return None
    if step.term == "name":
        assert world["word"] in done.stdout + done.stderr, (done.stdout, done.stderr)
        return None
    assert done.returncode == 0, (done.stdout, done.stderr)
    rel = step.context["items"][step.context["declared"]]
    assert not W.git(step.repo, "status", "--porcelain", "--", rel).strip(), step.text
    text = W.git(step.repo, "show", "HEAD:%s" % rel)
    assert "### shared model\n\n%s" % (ENTRY % world["word"]) in text, text
    return None

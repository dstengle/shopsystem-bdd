"""items#r109's Givens (b398), `local` handlers loaded after readiness_handlers_givens.py and so tried before it, in a
context with a domain model (tests/scripts/fixtures/domain-model/'s spec): the item declares the actor the gardener in
its `### notes model` block, holds the term t1 `the gardener` in its `### shared model` block and a line of notebook
(module notes) that uses it, so the line reads the term once the item is laid and the bar refuses nothing."""
import shutil
import sys

from plumbing import layout, plugin_home

W, B = (sys.modules[n] for n in ("shop_work_queue_world", "shop_backlog_world"))
WORDS = ("holds", "hold", "has", "have", "uses", "use", "meets", "meet", "passes", "pass")
FIXTURE = layout.located(layout.located(plugin_home.PLACE).script_tests / "fixtures" / "domain-model").spec
BLOCK = ("### notebook\n\n#### [g10] An active note archived by the gardener is kept\n- [r10] While a note is `active`, "
         "when the gardener archives the note, the notes service shall keep the note.\n\n### notes model\n\n```model\n"
         "actor the gardener kind of agent\n```\n\n### shared model\n\n"
         "- **the gardener** (proper noun) → actor the gardener. The human who tends the notes.")


def mine(step):
    """True when the step is of items' scenario of r109."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None and "r109" in found.tags


def _spec(step):
    """The fixture's spec over the repository's `spec/`, once."""
    if not step.context.get("model_spec"):
        shutil.copytree(FIXTURE, layout.located(step.repo).spec, dirs_exist_ok=True)
        step.context["model_spec"] = True


@W.local("GivenK")
def given_named(step):
    """`a term t1`, `a requirement r1`: the world laid; the item's blocks name each."""
    if not mine(step) or step.kind not in ("term", "requirement"):
        return False
    _spec(step)
    return None


@W.local("GivenDoes")
def given_does(step):
    """the item i1 holds the term t1: the item written with the blocks above; this shared vocabulary has the term t1,
    the requirement r1 uses the term t1, the item i1 holds the requirement r1 and meets (passes) this readiness bar: so
    the item as written does."""
    if not mine(step) or step.term not in WORDS:
        return False
    if step.text == "the item i1 holds the term t1":
        B.write_item(step, step.names[0], sections={"Requirements": BLOCK})
    return None

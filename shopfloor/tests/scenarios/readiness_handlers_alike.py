"""items#r108's Givens (b168), `local` handlers loaded after readiness_handlers_givens.py and so tried before it, in a
context with a domain model (tests/scripts/fixtures/domain-model/'s spec): the module notes holds the term t2, the
noun `shelf` naming an object `shelf` its model is given, whose gloss is two sentences (it violates the rule r1,
`v_t7`), and the item holds the term t1, the proper noun `shelf` naming the service notes, laid into the same layer, its
gloss two sentences too: a different term (an actor, not a kind) whose problem reads the same as t2's, which the bar
names though one alike was there before the item."""
import importlib.util
import shutil
import sys

import backlog_model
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
WORD, RULE = "shelf", "v_t7"
HELD = "- **%s** (noun) → object shelf. A board notes are kept on. It is long." % WORD        # the module's term t2
ITEMS = "- **%s** (proper noun) → service notes. The notes service. It keeps notes." % WORD   # the item's term t1
LINE = ("#### [g10] An active note is kept when it is archived\n- [r10] While a note is `active`, when the person "
        "archives the note, the notes service shall keep the note.")
SAYS = {"t1": WORD, "t2": WORD, "r1": RULE}


def mine(step):
    """True when the step is of items' scenario of r108."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None and "r108" in found.tags


def _spec(step):
    """The fixture's spec over the repository's `spec/`, once."""
    if not step.context.get("model_spec"):
        shutil.copytree(FIXTURE, layout.located(step.repo).spec, dirs_exist_ok=True)
        step.context["model_spec"] = True


@W.local("GivenK")
def given_named(step):
    """`a term t1`, `a rule r1`, `a module m1`: the world laid; each named by what the refusal calls it."""
    if not mine(step) or step.kind not in ("module", "term", "rule"):
        return False
    _spec(step)
    step.context.setdefault("says", {}).update({n: SAYS[n] for n in step.names if n in SAYS})
    return None


@W.local("GivenDoes")
def given_does(step):
    """`the item i1 holds the term t1`: the item written, its block of notebook the term ITEMS and a line LINE that passes; `the module m1 holds
    the term t2`: the object shelf added to notes' model and HELD to its layer; `the term t<n> violates the rule r1`: so each, as written, does."""
    if not mine(step):
        return False
    if step.term in ("holds", "hold") and step.subject.startswith("the item "):
        B.write_item(step, step.names[0], status="shaped", sections={"Requirements": "### notebook\n\n%s\n\n### notes model\n\n```model\n```\n\n%s" % (LINE, ITEMS)})
    elif step.term in ("holds", "hold") and step.subject.startswith("the module "):
        model = spec_modules.path(step.repo, "notes")
        model.write_text(model.read_text().replace("object tag\n", "object shelf\n  attributes: name (text)\n\n"
                                                   "object tag\n", 1))
        layer = backlog_model.vocabulary_path(step.repo, "notes")
        layer.write_text(layer.read_text().rstrip("\n") + "\n" + HELD + "\n")
    elif step.term not in ("violates", "violate"):
        return False
    return None

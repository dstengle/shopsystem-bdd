"""items#r173's Givens (i1702), `local` handlers loaded after readiness_handlers_uncatalogued.py and so tried before it:
a requirement group of the item that has no scenario, its one requirement a line of "always" no step words, in the
fixture's work-queue (`ALWAYS`), so `features generate` writes no scenario of it and spec check would fail it as v_s3;
what `work ready` names each by (the requirement `<capability>#r5`, the construct `always-never`)."""
import importlib.util
import sys

from plumbing import layout, plugin_home


def shared(name, file):
    """A world module loaded once by path, the one the other handler modules load under the same name."""
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, layout.located(plugin_home.PLACE).scenarios / file)
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


W = shared("shop_work_queue_world", "work_queue_world.py")
R = shared("shop_readiness_world", "readiness_world.py")

ALWAYS = "An initiative always fulfils a request."     # a necessity of no `every`: no step words it
CONSTRUCT = "always-never"


def _says(step, name, text):
    step.context.setdefault("says", {})[name] = text


def mine(step):
    """True when the step is of items' scenario of r173."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None and "r173" in found.tags


def _mine(step):
    return mine(step) and "unworded" in step.context


@W.local("GivenK")
def given_construct(step):
    """`a construct c1` of a group with no scenario: what `work ready` names it by."""
    if not _mine(step) or step.kind != "construct":
        return False
    _says(step, step.names[0], CONSTRUCT)
    return None


@W.local("GivenDoes")
def given_group(step):
    """`the item i1 holds the requirement group r1`, `the requirement group r1 has no scenario`, `the requirement group
    r1 has the requirement r2` and `the requirement r2 uses the construct c1`: the item given ALWAYS as its one line."""
    if not mine(step):
        return False
    if step.term in ("hold", "holds") and step.subject.startswith("the item ") and \
            step.nps[0].startswith("the requirement group "):
        step.context["unworded"] = step.names[0]
        return None
    if not _mine(step):
        return False
    if step.subject.startswith("the requirement group ") and step.term in ("has", "have"):
        return None     # no scenario: ALWAYS's; its requirement: the one ALWAYS is laid as
    if step.term in ("use", "uses") and step.nps[0].startswith("the construct "):
        R.give_lines(step, step.context["unworded"], ALWAYS)
        _says(step, step.names[0], "%s#r5" % R.CAPABILITY)
        return None
    return False

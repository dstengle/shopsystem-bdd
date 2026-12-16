"""items#r166's Givens (i1657), `local` handlers loaded after readiness_handlers_givens.py and so tried before it, in
readiness_world's codified spec: the item's only line its `### index` block of one upstream entry, as `work line <item>
--upstream` writes it, of an upstream spec/index.md does not name; it holds no requirement and meets the bar."""
import importlib.util
import sys
from pathlib import Path


def shared(name, file):
    """A world module loaded once by path, the one the other handler modules load under the same name."""
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(file))
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


W = shared("shop_work_queue_world", "work_queue_world.py")
B = shared("shop_backlog_world", "backlog_world.py")
R = shared("shop_readiness_world", "readiness_world.py")
ENTRY = R.PIECES["--upstream"][1]       # an upstream entry of the upstream-entry form


def mine(step):
    """True when the step is of items' scenario of r166."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None and "r166" in found.tags


@W.local("GivenK")
def given_named(step):
    """`an upstream entry u1`: the codified spec laid; the item's block holds it."""
    if not mine(step) or step.kind != "upstream entry":
        return False
    R.codify(step)
    return None


@W.local("GivenDoes")
def given_does(step):
    """the item i1 holds the upstream entry u1: its `### index` block of the one entry, and nothing else; the item i1
    holds no requirement, and meets this readiness bar: so the item as written does."""
    if not mine(step):
        return False
    if step.term in ("holds", "hold") and step.nps and step.nps[0].startswith("the upstream entry "):
        R.codify(step)
        B.write_item(step, step.names[0], sections={"Requirements": "### index\n\n- %s" % ENTRY})
    elif step.term not in ("holds", "hold", "meet", "meets", "pass"):
        return False
    return None

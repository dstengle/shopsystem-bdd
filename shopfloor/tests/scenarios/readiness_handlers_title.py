"""items#r179's Givens (b581, i1777), `local` handlers loaded after readiness_handlers_givens.py and so tried before it: in
readiness_world's codified spec, the capability c1 its work-queue, the requirement r1 its r1 and the requirement
title r2 that one's title (`TITLE`); the item holds the requirement r3, one of work-queue of that title,
readiness_world's PASSING; what `work ready` names the requirement title by."""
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
R = shared("shop_readiness_world", "readiness_world.py")
B = shared("shop_backlog_world", "backlog_world.py")

TITLE = "`work start` starts a proposed initiative"      # the title of the fixture's work-queue#r1


def mine(step):
    """True when the step is of items' scenario of r179."""
    requested = sys.modules["vocab"].vocab4.requested
    found = requested.scenario(step.request.node)
    return requested.capability(step.request.node) == "items" and found is not None and "r179" in found.tags


def _says(step, name, text):
    step.context.setdefault("says", {})[name] = text


@W.local("GivenK")
def given_named(step):
    """`a capability c1`: work-queue; `a requirement r1`: its own; `a requirement title r2`: TITLE."""
    if not mine(step) or step.kind not in ("capability", "requirement", "requirement title"):
        return False
    R.codify(step)
    if step.kind == "capability":
        _says(step, step.names[0], R.CAPABILITY)
    elif step.kind == "requirement title":
        _says(step, step.names[0], TITLE)
    return None


@W.local("GivenDoes")
def given_titled(step):
    """`the capability c1 has the requirement r1` and `the requirement r1 has the requirement title r2`: so the
    fixture's work-queue#r1 does; the item's is given it where the item holds it. `the item i1 holds the
    requirement r3`: the item's block of work-queue, one requirement titled TITLE, PASSING."""
    if not mine(step) or not step.subject.startswith(("the capability ", "the requirement ", "the item ")):
        return False
    if step.subject.startswith("the item "):
        if step.term not in ("holds", "hold") or not step.nps[0].startswith("the requirement "):
            return False
        R.codify(step)
        B.write_item(step, step.names[0], sections={"Requirements": R.block(TITLE, R.PASSING)})
        return None
    return None if step.term in ("has", "have") else False

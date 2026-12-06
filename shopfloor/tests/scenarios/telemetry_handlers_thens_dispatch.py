"""The dispatches of a measured batch (b1156, measurement r15): what the Givens say of a dispatch (a subagent a
session started with its Agent tool), of its dispatch description and of the digression it is, kept in
`step.context["given"]` for telemetry_sessions_world to write the dispatch's transcript with that description."""
import importlib.util
import sys
from pathlib import Path

from vocab import handler


def _shared(name, file):
    """A world module loaded once by path, the one the other handler modules load under the same name."""
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, Path(__file__).parent / file)
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


W = _shared("shop_work_queue_world", "work_queue_world.py")


def _world():
    return _shared("shop_batches_world", "batches_world.py"), W


def _telemetry(step):
    return sys.modules["vocab"].origin(step.request.node) == "telemetry"


@handler("GivenK", "dispatch description")
def given_dispatch_description(step):
    _world()[0].given(step, "dispatch description", step.names[0])


@handler("GivenK", "dispatch")
def given_dispatch(step):
    _world()[0].given(step, "dispatch", step.names[0])


@W.local("GivenDoesNot")
def description_not_mentioning(step):
    """`the dispatch description d2 does not mention the batch b1`."""
    if not _telemetry(step) or step.term != "mention" or not str(step.subject).startswith("the dispatch description "):
        return False
    description, batch = step.names
    _world()[0].given(step, "dispatch description", description).setdefault("not mentioning", []).append(batch)
    return None


@W.local("GivenDoes")
def dispatch_link(step):
    """`the dispatch d1 has the dispatch description d2`, `the dispatch d1 has the digression d3`, `the batch b1 has
    the dispatch d1`; any other `has` is left to the earlier handlers."""
    if not _telemetry(step) or step.term != "has":
        return False
    T = _world()[0]
    one, other = step.names
    if str(step.subject).startswith("the dispatch ") and step.nps[0].startswith("the dispatch description "):
        T.given(step, "dispatch", one)["description"] = other
    elif str(step.subject).startswith("the dispatch ") and step.nps[0].startswith("the digression "):
        T.given(step, "dispatch", one)["digression"] = other
        T.given(step, "digression", other)["dispatch"] = one
    elif step.nps[0].startswith("the dispatch "):
        T.given(step, "dispatch", other)["batch"] = one
    else:
        return False
    return None


@W.local("ThenDoes")
def returns_digression(step):
    """`the measurement service returns the digression d3` of a digression a dispatch has: the dispatch's subagent
    is one of the measurement's digressions, its requests and cost as the world wrote them, and none of the batch's
    sessions (so no role of the batch counts it)."""
    kept = step.context.get("sessions world", {}).get("dispatch", {})
    if not _telemetry(step) or not step.nps or not step.nps[0].startswith("the digression ") or \
            step.names[-1] not in kept:
        return False
    done = step.context["world"]
    assert done.code == 0, done.err
    figures, (agent, count) = done.figures(), kept[step.names[-1]]
    cost = _shared("shop_telemetry_sessions_world", "telemetry_sessions_world.py").request_cost(step, count)
    found = [(d["requests"], d["cost"], d["role"]) for d in figures["digressions"] if d["agent"] == agent]
    assert found == [(count, cost, "digression")], (step.text, figures["digressions"])
    assert agent not in [s["agent"] for s in figures["sessions"]], (step.text, figures["sessions"])
    return None

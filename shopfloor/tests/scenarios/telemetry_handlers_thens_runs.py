"""A batch the graph runner ran, measured (measurement r18-r23, r25, r26, i1474): the node runs the Givens name, each
with the agent operation the Givens give it, the run log that holds them and the batch that has it, a digression a
node run has (the node run's session, which would be a digression of the batch but for the run log), as telemetry_runs_world
writes them, and the Thens reading the measurement `measure batch` kept: the role of a node run's session by its
operation, its cost, no digression of it, and the batch driver. `local`s of work_queue_world's table tried before
telemetry_handlers', each returning False outside a scenario of a run log."""
import sys

from vocab import handler

W = sys.modules["shop_work_queue_world"]
T = sys.modules["shop_batches_world"]


def ours(step):
    """True in a scenario of features/measurement.feature that names a run log."""
    return sys.modules["vocab"].origin(step.request.node) == "telemetry" and any(
        "run log" in text for text in W.scenario_texts(step))


def world(step):
    return step.context.setdefault("runs given", {"role": None})


def figures(step):
    done = step.context["world"]
    assert done.code == 0, done.err
    return done.figures()


@W.local("GivenK")
def given_kind(step):
    """`a node run n1`, `a run log r1`, `a digression d1` (the node run's, kept apart from the digressions the sessions
    world writes)."""
    if not ours(step) or step.kind not in ("node run", "run log", "digression"):
        return False
    if step.kind == "digression":
        world(step)["digression"] = step.names[0]
    else:
        T.given(step, step.kind, step.names[0])
    return None


@W.local("GivenK_A")
def given_operation(step):
    """`the agent operation of the node run n1 is `build``."""
    if not ours(step) or step.kind != "node run":
        return False
    T.given(step, "node run", step.names[0])["operation"] = step.values[0].strip("`")
    return None


@W.local("GivenDoes")
def given_link(step):
    """`the run log r1 holds the node run n1`, `the batch b1 has the run log r1` (`has no run log`), `the node run n1
    has the digression d1`."""
    if not ours(step) or step.term not in ("has", "holds"):
        return False
    first = step.nps[0]
    if first.startswith("the run log "):
        T.given(step, "run log", step.names[1])["batch"] = step.names[0]
    elif first.startswith("the node run ") and step.term == "holds":
        T.given(step, "node run", step.names[1])["log"] = step.names[0]
    elif first.startswith("the digression ") or first == "no run log":
        pass
    else:
        return False
    return None


@handler("ThenK_A", "role")
@handler("ThenK_A", "measurement")
def then_attribute(step):
    """`the activity of the role r2 is `implementing``; `the batch driver of the measurement m1 is `workflow``."""
    assert ours(step) and (step.kind, step.attribute) in (("role", "activity"), ("measurement", "batch driver")), step.text
    value = step.values[0].strip("`")
    if step.kind == "role":
        world(step)["role"] = value
        assert figures(step)["cost_by_role"][value], (step.text, figures(step)["cost_by_role"])
    else:
        assert figures(step)["batch_driver"] == value, (step.text, figures(step).get("batch_driver"))


def _session(step, name):
    """The entry of the measurement's sessions of the node run `name`'s agent."""
    session, count, _ = step.context["runs world"][name]
    found = [s for s in figures(step)["sessions"] if s["session"] == session]
    assert len(found) == 1 and found[0]["requests"] == count, (step.text, figures(step)["sessions"])
    return found[0]


def _role_cost(step):
    activity = world(step)["role"]
    got = figures(step)["cost_by_role"][activity]
    want = sys.modules["shop_telemetry_runs_world"].cost_of(step, activity)
    assert want > 0 and got["cost"] == want, (step.text, activity, got, want)


@W.local("ThenDoes")
def then_does(step):
    """`the role r2 holds the node run n1` (its agent's session is in the role the activity names), `the measurement
    service keeps the node run n1`, `the role r2 has the cost c1`; `... does not return the digression d1`: no digression
    of the measurement is of a node run's session."""
    if not ours(step) or step.term not in ("holds", "write", "has"):
        return False
    np = step.nps[0]
    if step.term == "holds":
        assert _session(step, step.names[1])["role"] == world(step)["role"], (step.text, world(step))
    elif step.term == "write" and np.startswith("the node run "):
        _session(step, step.names[0])
    elif step.term == "has" and np.startswith("the cost "):
        _role_cost(step)
    else:
        return False
    return None


@W.local("ThenPrints")
def returns_cost(step):
    """`the measurement service returns the cost c1` of a node run's role: the cost the role holds."""
    if not ours(step) or not step.nps or not step.nps[0].startswith("the cost ") or world(step)["role"] is None:
        return False
    _role_cost(step)
    return None


@W.local("ThenPrintsNot")
def returns_no_digression(step):
    """`the measurement service does not return the digression d1`: no digression of the measurement is of a node run's
    session, and each node run's session is among the batch's sessions."""
    if not ours(step) or not step.nps or not step.nps[0].startswith("the digression "):
        return False
    kept = step.context["runs world"]
    assert kept, step.text
    assert not {s for s, _, _ in kept.values()} & {d["session"] for d in figures(step)["digressions"]}, (
        step.text, figures(step)["digressions"])
    for name in kept:
        _session(step, name)
    return None

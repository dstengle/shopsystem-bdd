"""features/graph-runner.feature (i1295): the graph the Givens describe built by graph_runner_programs as a program of
today's runtime, run by graph_runner_world, and the Thens read off its final state or its refusal: the node runs it
keeps, the node of each and the read object it takes, what its refusal names. A handler takes a step only in a
scenario of the graph-runner capability (`mine`) and passes on every other."""
import importlib.util
import sys
from pathlib import Path

from vocab import handler

W = sys.modules["shop_work_queue_world"]


def shared(name, file):
    """A world module loaded once by path, beside work_queue_world's, under the name the other handler modules read."""
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, Path(W.__spec__.origin).with_name(file))
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


X = shared("shop_graph_runner_world", "graph_runner_world.py")
P = shared("shop_graph_runner_programs", "graph_runner_programs.py")
UNASKED, EMPTY = "trigger referent the request does not name", "fan-out with no read object"


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "graph-runner"


@W.local("GivenK")
@W.local("GivenCode")
@W.local("GivenCodeText")
@W.local("GivenDoes")
@W.local("GivenDoesNot")
def given(step):
    if not mine(step):
        return False
    X.given(step)
    return None


@W.local("WhenRequests")
def runs(step):
    """The specification service runs the graph g1 (with the shared referent s1, without a shared referent or a
    trigger referent): the program run, its request naming what the step names."""
    if not mine(step):
        return False
    w = X.world(step)
    program, inputs, notes = P.program(step, w)
    X.run(step, program, inputs, notes)
    return None


def refusal(step, w):
    """The run refused for the reason its Givens give: a fan-out's trigger referent or its read objects missing."""
    ran = w["ran"]
    assert ran.get("outcome") == "refused", ran
    if X.facts(w, "holds", "fan-out"):
        want = UNASKED if any(k == "trigger referent" for k in w["kinds"].values()) else EMPTY
        assert [e.get("reason") for e in ran.get("errors", [])] == [want], ran
    if X.facts(w, "bind", "shared referent") and any(" without a shared referent" in n for n in X.names(step)):
        assert "trace" not in ran, ran      # refused before any node ran


@W.local("ThenDoes")
@W.local("ThenDoesNot")
def run_then(step):
    """The graph runner keeps the node run n2, refuses this request, names the requirement r1; the graph node g3 has
    the node run n2; the node run n2 takes the read object r1 (or the question q1, which holds the replied reason r1);
    the node run n4 has the operation outcome o2."""
    if not mine(step):
        return False
    w, positive = X.world(step), step.template == "ThenDoes"
    subject = step.names[0] if step.names else None
    if step.term in ("refuse", "refuses") and positive:
        refusal(step, w)
    elif step.term == "name":
        assert X.named(w, step, step.names[-1]) == positive, (step.text, w["bound"], w["ran"])
    elif step.term in X.keeps():       # keep is tried as each verb of a thing kept, so each fails alike
        assert w["ran"].get("outcome") != "refused" and w["ran"].get("runs"), w["ran"]
        if positive:
            w.setdefault("runs", {})[step.names[-1]] = w["ran"]["runs"]
        elif X.facts(w, "holds", "restriction", of="fan-out"):     # r17: no run of its node takes its read object
            took = [w["bound"][o] for s, o in X.facts(w, "take", "read object") if s == step.names[-1]]
            held = X.kept(w, step.names[-1]) if took else []
            assert took and not [r for r in held if ((r.get("takes") or {}).get("object") or {}).get("id")
                                 in took], (took, w["ran"]["runs"])
        else:
            X.kept(w, step.names[-1], False)
    elif step.term in ("has", "have") and w["kinds"].get(subject) == "graph node":
        held = [r for r in w["runs"][step.names[-1]] if r["node"] == w["bound"][subject]]
        assert held, (w["bound"][subject], w["ran"]["runs"])
        w["runs"][step.names[-1]] = held
    elif step.term in ("has", "have") and w["kinds"].get(subject) == "node run":
        X.has_run(w, step)
    elif step.term in ("take", "takes") and X.kind(w, step, step.names[-1]) == "question":
        asks(w, subject, step.names[-1])
    elif step.term in ("take", "takes"):
        takes(w, subject, step.names[-1])
    elif step.term in ("hold", "holds") and (step.subject or "").startswith("the question ") and positive:
        w["bound"][subject] = w["bound"][step.names[-1]]      # the question q1 holds the replied reason r1 (r11)
    else:
        return False
    return None


def takes(w, run, obj):
    """Each run of the node run's node that takes the read object has it as its argument; no other run does."""
    want = w["bound"][obj]
    held = w["runs"][run]
    taking = [r for r in held if ((r.get("takes") or {}).get("object") or {}).get("id") == want]
    assert taking and all(r["arguments"] == [want] for r in taking), (want, held)
    assert all(r["arguments"] != [want] for r in held if r not in taking), held   # never one fixed per operation


def asks(w, run, question):
    """Each run of the node run's node takes the question, the replied reason it holds, and spells it as its
    `--question` (r11)."""
    want, held = w["bound"][question], w["runs"][run]
    assert held and all(r.get("question") == want and r["arguments"][-2:] == ["--question", want]
                        for r in held), (want, held)


@handler("WhenRequests", "graph runner.run")
def untaken(step):
    """The graph runner's key of its run, which `features vocab --check` reads: what is left when the local above
    takes no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)


handler("ThenDoes", "take")(untaken)        # `the node run n2 takes the read object r1`'s key, as above
for _kind in ("graph", "precondition", "read object", "restriction"):     # the given data of r14, r16, r17
    handler("GivenCode", _kind)(untaken)
handler("GivenCodeText", "fan-out")(untaken)     # `the fan-out `f1` holds:` and its table (r16, r17)

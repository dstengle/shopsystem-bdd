"""features/graph-runner.feature (i1295, i1383): the graph the Givens describe built by graph_runner_programs as a
program of today's runtime and a routing table its stand-in route command answers from, run by graph_runner_world, and
the Thens read off its final state, its refusal or the route calls it made: the node runs it keeps and the agent
model each runs on, the next request each takes with the reply it follows, the tool calls a node run denies, the node
runs it routes, the outcome it returns and what its refusal names. A handler takes a step only in a scenario of the
graph-runner capability (`mine`) and passes on every other."""
import importlib.util
import json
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


def mine(step):
    return sys.modules["vocab"].vocab4.requested.capability(step.request.node) == "graph-runner"


@W.local("GivenK")
@W.local("GivenDoes")
@W.local("GivenDoesNot")
def given(step):
    if not mine(step):
        return False
    X.given(step)
    return None


@W.local("GivenK_A", "agent tool")
def effect(step):
    """`the effect of the agent tool a2 is `read-only``: the tool the scenario's node binding grants, a read-only
    lookup (r27)."""
    if not mine(step):
        return False
    X.world(step).setdefault("effects", {})[step.names[0]] = step.values[0].strip("`")
    return None


@W.local("GivenK_A", "tool call")
def call_effect(step):
    """`the effect of the tool call t1 is `writing``: a call of the read-only tool the node binding grants that writes
    a file (r28)."""
    if not mine(step):
        return False
    X.world(step).setdefault("call effects", {})[step.names[0]] = step.values[0].strip("`")
    return None


@W.local("WhenRequests")
def runs(step):
    """The specification service runs the graph g1 (without a shared referent): the program run with its routing
    table, its request naming nothing."""
    if not mine(step):
        return False
    w = X.world(step)
    program, table, inputs = P.program(step, w)
    X.run(step, program, table, inputs)
    return None


@W.local("ThenDoes")
@W.local("ThenDoesNot")
def run_then(step):
    """The graph runner refuses this request, names the node run n1, keeps the node run n3, routes the node run n1,
    returns the operation outcome o1; the node run n3 takes the next request n2; the node run n4 has the operation
    outcome o2."""
    if not mine(step):
        return False
    w, positive = X.world(step), step.template == "ThenDoes"
    subject = step.names[0] if step.names else None
    ran = w["ran"]
    if step.term in ("refuse", "refuses") and positive:
        assert ran.get("outcome") == "refused" and ran.get("errors"), ran
        if X.facts(w, "take", "shared referent"):
            assert "trace" not in ran, ran      # refused before any node ran (r20)
    elif step.term == "name":
        said = step.names[-1] if step.names else step.nps[-1]     # a code: `run ending with no exit`
        assert X.named(w, step, said) == positive, (step.text, w["bound"], ran)
    elif step.term in ("route", "routes") and positive:
        routes(w, w["bound"][step.names[-1]])
    elif step.term in ("return", "returns") and positive:
        assert not ran.get("errors") and ran.get("outcome") == w["bound"][step.names[-1]], ran
        assert ran.get("reason") and ran.get("exits"), ran
    elif step.term in X.keeps():       # keep is tried as each verb of a thing kept, so each fails alike
        assert not ran.get("errors") and ran.get("runs"), ran
        if positive:
            w.setdefault("kept", {})[step.names[-1]] = ran["runs"]
    elif step.term in ("deny", "denies") and positive:
        X.denied(w, subject, step.names[-1])
    elif step.term in ("take", "takes") and positive:
        takes(w, subject, step.names[-1])
    elif step.term in ("has", "have") and (w["kinds"].get(subject) == "node run"
                                            or step.text.startswith("the node run %s " % subject)):
        X.has_run(w, step)
    elif step.term in ("hold", "holds") and step.text.startswith("the agent prompt ") and positive:
        holds(w, subject, step.names[-1])
    elif step.term in ("has", "have") and w["kinds"].get(subject) == "graph node" and positive:
        ran_of(w, subject, step.names[-1])
    else:
        return False
    return None


def ran_of(w, node, run):
    """`the graph node g2 has the node run n2`: a node run of the graph node's operation kept, the node run bound to
    it."""
    assert any(r.get("node") == w["bound"][node] for r in w["ran"].get("runs") or []), (node, w["ran"])
    w["bound"][run] = w["bound"][node]


@W.local("ThenK_A", "agent model")
def variant(step):
    """`the variant of the agent model a3 is `opus``: the model each agent node run of the graph kept, the agent model
    bound to it (r25)."""
    if not mine(step):
        return False
    w, want = X.world(step), step.values[0].strip("`")
    held = [r for r in w["ran"].get("runs") or [] if r.get("model")]
    assert held and all(r["model"] == want for r in held), (step.text, w["ran"])
    w["bound"][step.names[0]] = want
    return None


def holds(w, prompt, tool):
    """`the agent prompt a3 holds the agent tool a2`: the prompt each agent node run of the graph was given names the
    read-only lookup its binding grants, as one to combine with others in one call; the prompt bound to a3 (r27).
    `the agent prompt a2 holds the slice rule s1`: it tells the agent to find the place first and read only those
    lines, never the whole of a long file (r29)."""
    said = [a["prompt"] for a in w["asked"]]
    if w["kinds"].get(tool) == "slice rule":
        assert said and all(w["bound"][tool] in s and "find the place" in s for s in said), (w["bound"][tool], said)
        w["bound"][prompt] = said[0]
        return
    want = P.LOOKED if w["bound"][tool] == P.LOOKUP else w["bound"][tool]
    assert said and all(want in s and "one call" in s for s in said), (want, said)
    w["bound"][prompt] = said[0]


def routes(w, node):
    """The route command called for the node run of `node`: from its node, with its outcome and the file of its reply,
    the reply the node gave back."""
    run = next(r for r in w["ran"]["runs"] if r["node"] == node)
    calls = [c for c in w["routed"] if c["words"][c["words"].index("--from") + 1] == node]
    assert len(calls) == 1, (node, w["routed"])
    words = calls[0]["words"]
    assert words[words.index("--outcome") + 1] == run["outcome"], (run, words)
    assert json.loads(calls[0]["reply"])["outcome"] == run["outcome"], calls


def takes(w, run, request):
    """The kept node run takes the next request: a run of the request's operation, its request the next request,
    its arguments the note it names, following the node run whose routing returned it, with its reply, errors
    included."""
    want = w["bound"][request]
    held = [r for r in w["kept"][run] if r["node"] == want["operation"]]
    assert held, (want, w["kept"][run])
    before = {r["id"]: r for r in w["ran"]["runs"]}
    for r in held:
        assert r["request"] == want and r["arguments"] == [want["note"]], r
        follows = before.get(r["follows"])
        assert follows and follows["errors"] and follows["errors"][0]["reason"] == P.REASON, (r, follows)
    w["bound"][run] = want["operation"]


@handler("WhenRequests", "graph runner.run")
def untaken(step):
    """The graph runner's key of its run, which `features vocab --check` reads: what is left when the local above
    takes no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)


handler("ThenDoes", "take")(untaken)        # `the node run n3 takes the next request n2`'s key, as above
handler("ThenDoes", "route")(untaken)       # `the graph runner routes the node run n1`'s key
handler("ThenDoes", "deny")(untaken)        # `the node run n2 denies the tool call t1`'s key

"""features/graphs.feature's program run (graphs r44, i1277): the program of a graph transition that binds a shared
referent, compiled as graphs_handlers_wrapped_program compiles it, and run with a request that names no object.

The requirement's line is graphs_handlers' with a shared referent, the note its While clause and its trigger both
name, requesting `notes.file` so that the graph holds its transition, a member of the graph declared for
`notes.archive`, which takes a note (graphs_handlers_wrapped_program's `TAKER`); `spec compile --json --target langgraph
--operation notes.archive` writes the program, and the program runs as `python3 <program> --inputs {}`, its request
naming no note. The requirement and the graph transition are bound to the requirement's id, the shared referent to its
kind, `note`, as the refusal names them. A handler takes a step only in a scenario of the graphs capability that runs a
program (`mine`), and passes on every other; this module loads after
graphs_handlers_wrapped_program and its form's, so its handlers are tried first."""
import json
import subprocess
import sys

from vocab import handler

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
R = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped.py"))]
P = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped_program.py"))]
PROGRAM = "program.py"


def mine(step):
    return G.mine(step) and any(s.name.startswith("the person runs the program") for s in R.steps(step))


def compiled(step, w):
    """The program's source, `spec compile --json --target langgraph --operation notes.archive` of the line."""
    kinds = w["kinds"]
    requirement = next(n for n, k in kinds.items() if k == "requirement")
    for name in [n for n, k in kinds.items() if k == "shared referent"]:
        w["facts"].append((requirement, "has", name, True))
    kinds["_requested"] = "operation"      # the line requests notes.file, so the graph holds its transition
    w["facts"].append((requirement, "request", "_requested", True))
    G.build(step)
    R.write(step, [P.TAKER], [P.TAKER])
    P.contract(step, w)
    done = step.run("spec", "compile", "--json", "--target", "langgraph", "--operation", P.TAKER)
    envelope = json.loads(done.stdout)
    assert envelope["outcome"] == "returned", (w.get("line"), envelope)
    w["bound"].update({n: "%s#r1" % G.CAPABILITY for n, k in kinds.items() if k in ("requirement", "graph transition")})
    w["bound"].update({n: "note" for n, k in kinds.items() if k == "shared referent"})
    return envelope["content"]["source"]


@W.local("WhenRequests")
def runs(step):
    """`python3 <program> --inputs {}`: the program run with a request that names no shared referent."""
    if not mine(step):
        return False
    w = G.world(step)
    path = step.repo / PROGRAM
    path.write_text(compiled(step, w))
    ran = subprocess.run([sys.executable, str(path), "--inputs", "{}"], capture_output=True, text=True,
                         cwd=step.repo, timeout=60)
    try:
        w["ran"] = json.loads(ran.stdout)
    except ValueError:
        w["ran"] = {"outcome": None, "stdout": ran.stdout, "stderr": ran.stderr}
    return None


@W.local("ThenDoes")
def run_then(step):
    """The program runtime refuses this request; it names the requirement r1, the shared referent s1."""
    if not mine(step):
        return False
    w = G.world(step)
    ran = w["ran"]
    if step.term == "refuse":
        assert ran.get("outcome") == "refused", ran
        assert "trace" not in ran, ran      # no node ran
    elif step.term == "name":
        names = [n for e in ran.get("errors", []) for n in e.get("names", [])]
        assert w["bound"][step.names[-1]] in names, (w["bound"], ran)
    else:
        return False
    return None


@handler("WhenRequests", "program runtime.run")
def untaken(step):
    """The program runtime's key of its run, which `features vocab --check` reads: what is left when the local above
    takes no step."""
    raise AssertionError("no handler of this scenario's feature took the step: %s" % step.text)

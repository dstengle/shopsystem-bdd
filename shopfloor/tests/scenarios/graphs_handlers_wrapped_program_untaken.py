"""features/graphs.feature's program run whose node ends with an outcome no transition takes (graphs r50, i1289): a
program of one graph node, the program as spec_program_source writes it, whose node's script command, a stand-in in
the scenario's repository, gives back the operation outcome the node ends with, and no graph transition leaving it.

The graph node is bound to `notes.archive`, the operation outcome to `failed`; the program runs as `python3 <program>
--inputs {}`, and its refusal names both. A handler takes a step only in a scenario of the graphs capability that runs
a program whose node ends with an outcome (`mine`), and passes on every other; this module loads after
graphs_handlers_wrapped_program_run, so its handlers are tried first."""
import json
import subprocess
import sys

import spec_program_source

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
R = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped.py"))]
PROGRAM, NODE = "program.py", "node.py"
OPERATION, OUTCOME = "notes.archive", "failed"


def mine(step):
    names = [s.name for s in R.steps(step)]
    return (G.mine(step) and any(n.startswith("the person runs the program") for n in names)
            and any(" ends with the operation outcome " in n for n in names))


def program(w):
    """The program as data: one node per graph node the program holds, each ending with its outcome by a stand-in
    script command; a transition only where the scenario says one leaves the node."""
    nodes = [o for s, t, o, pos in w["facts"] if pos and t == "holds" and w["kinds"].get(o) == "graph node"]
    w["bound"].update({n: OPERATION for n in nodes})
    w["bound"].update({n: OUTCOME for n, k in w["kinds"].items() if k == "operation outcome"})
    return {"entry": OPERATION, "nodes": [{"operation": OPERATION, "invokes": {"script command": NODE}}],
            "transitions": [], "reads": {}, "relations": {}}


@W.local("WhenRequests")
def runs(step):
    """`python3 <program> --inputs {}`: the program run, its node's script command ending with the outcome."""
    if not mine(step):
        return False
    w = G.world(step)
    (step.repo / NODE).write_text("import json\nprint(json.dumps({'outcome': %r, 'errors': []}))\n" % OUTCOME)
    path = step.repo / PROGRAM
    path.write_text(spec_program_source.source(step.repo, program(w)))
    ran = subprocess.run([sys.executable, str(path), "--inputs", "{}"], capture_output=True, text=True,
                         cwd=step.repo, timeout=60)
    try:
        w["ran"] = json.loads(ran.stdout)
    except ValueError:
        w["ran"] = {"outcome": None, "stdout": ran.stdout, "stderr": ran.stderr}
    return None


@W.local("ThenDoes")
def run_then(step):
    """The program runtime refuses this request; it names the graph node g1, the operation outcome o1."""
    if not mine(step):
        return False
    w = G.world(step)
    ran = w["ran"]
    if step.term == "refuse":
        assert ran.get("outcome") == "refused", ran
    elif step.term == "name":
        names = [n for e in ran.get("errors", []) for n in e.get("names", [])]
        assert w["bound"][step.names[-1]] in names, (w["bound"], ran)
    else:
        return False
    return None

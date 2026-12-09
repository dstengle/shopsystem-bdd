"""features/graphs.feature's program run whose node ends with an outcome no transition takes (graphs r57, i1290): a
program, the program as spec_program_source writes it, whose last graph node's script command, a stand-in in the
scenario's repository, gives back the operation outcome the node ends with, and no graph transition leaving it.

The graph node is bound to `notes.archive`, the operation outcome to `failed`. Each node run the program has (the
Givens' `the program p1 has the node run n1`) is the run of a node before it, in order (`EARLIER`), each a plugin
agent run as `claude -p`, a stand-in `claude` on the run's PATH that gives back the node's own outcome and cost
(`OUTCOMES`, `COSTS`), each node's transition taken on its outcome; a node run the program does not have is bound to
an operation no node runs (`UNRUN`). An operation outcome or a cost a node run has is bound to that run's. The program
runs as `python3 <program> --inputs {}`, and its refusal names the node, the outcome and each node run with its
outcome and cost. A handler takes a step only in a scenario of the graphs capability that runs a program whose node
ends with an outcome (`mine`), and passes on every other; this module loads after graphs_handlers_wrapped_program_run
and graphs_handlers_wrapped_program_takes, so its handlers are tried first."""
import json
import os
import re
import subprocess
import sys

import spec_program_source

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
R = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped.py"))]
PROGRAM, NODE, BIN = "program.py", "node.py", "bin"
OPERATION, OUTCOME, UNRUN = "notes.archive", "failed", "notes.unrun"
EARLIER = ["notes.add", "notes.file", "notes.label", "notes.list", "notes.tag", "notes.link", "notes.sort"]
OUTCOMES = ["done", "added", "filed", "labelled", "listed", "tagged", "linked"]
COSTS = [0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64]
HAS = re.compile(r"^the node run (\w+) has the (operation outcome|cost) (\w+)$")
CLAUDE = """#!%s
import json, sys
said = json.loads(%r)[sys.argv[sys.argv.index("--agent") + 1]]
print(json.dumps({"result": json.dumps({"outcome": said[0]}), "total_cost_usd": said[1]}))
"""


def mine(step):
    names = [s.name for s in R.steps(step)]
    return (G.mine(step) and any(n.startswith("the person runs the program") for n in names)
            and any(" ends with the operation outcome " in n for n in names))


def earlier(step, w):
    """[(operation, outcome, cost)] of each node run the program has, in the Givens' order; each node run, operation
    outcome and cost named bound to its own, a node run the program does not have to an operation no node runs."""
    had = [o for s, t, o, pos in w["facts"] if pos and t in ("has", "have") and w["kinds"].get(o) == "node run"]
    ran = [(EARLIER[i], OUTCOMES[i], COSTS[i]) for i in range(len(had))]
    w["bound"].update({n: run[0] for n, run in zip(had, ran)})
    w["bound"].update({n: UNRUN for n, k in w["kinds"].items() if k == "node run" and n not in had})
    of = dict(zip(had, ran))
    for found in filter(None, (HAS.match(s.name) for s in R.steps(step))):
        run = of.get(found.group(1))
        if run:
            w["bound"][found.group(3)] = run[1] if found.group(2) == "operation outcome" else str(run[2])
    return ran


def program(step, w):
    """The program as data: a node per node run the program has, each a plugin agent whose transition is taken on its
    outcome to the next, then one node per graph node the program holds, ending with its outcome by a stand-in script
    command; a transition only where the scenario says one leaves the node."""
    nodes = [o for s, t, o, pos in w["facts"] if pos and t == "holds" and w["kinds"].get(o) == "graph node"]
    w["bound"].update({n: OPERATION for n in nodes})
    w["bound"].update({n: OUTCOME for n, k in w["kinds"].items() if k == "operation outcome" and n not in w["bound"]})
    ran = earlier(step, w)
    chain = [op for op, _, _ in ran] + [OPERATION]
    transitions = [{"requirement": "notebook#r%d" % (i + 1), "leaves": op, "reaches": chain[i + 1], "exit": None,
                    "outcome": outcome, "reason": None, "fan-outs": [], "forwards": []}
                   for i, (op, outcome, _) in enumerate(ran)]
    agents = [{"operation": op, "invokes": {"plugin agent": op}} for op, _, _ in ran]
    script = {"operation": OPERATION, "invokes": {"script command": NODE}}
    stand_in = step.repo / BIN / "claude"
    stand_in.parent.mkdir(exist_ok=True)
    stand_in.write_text(CLAUDE % (sys.executable, json.dumps({op: [o, c] for op, o, c in ran})))
    stand_in.chmod(0o755)
    return {"entry": chain[0], "nodes": agents + [script], "transitions": transitions, "reads": {}, "relations": {}}


@W.local("WhenRequests")
def runs(step):
    """`python3 <program> --inputs {}`: the program run, its last node's script command ending with the outcome."""
    if not mine(step):
        return False
    w = G.world(step)
    (step.repo / NODE).write_text("import json\nprint(json.dumps({'outcome': %r, 'errors': []}))\n" % OUTCOME)
    path = step.repo / PROGRAM
    path.write_text(spec_program_source.source(step.repo, program(step, w)))
    env = {**os.environ, "PATH": os.pathsep.join([str(step.repo / BIN), os.environ.get("PATH", "")])}
    ran = subprocess.run([sys.executable, str(path), "--inputs", "{}"], capture_output=True, text=True,
                         cwd=step.repo, timeout=60, env=env)
    try:
        w["ran"] = json.loads(ran.stdout)
    except ValueError:
        w["ran"] = {"outcome": None, "stdout": ran.stdout, "stderr": ran.stderr}
    return None


def kind(w, step, name):
    """The kind of the thing `name`: a Given's, else the step's noun phrase's (`the cost c1`)."""
    np = next((n for n in step.nps if n.endswith(" " + name)), "")
    return w["kinds"].get(name) or np[len("the "):-len(name) - 1]


def named(w, step, name):
    """Whether the refusal names `name`'s value: a node run among its node runs, an operation outcome among its names
    or its node runs' outcomes, a cost among its node runs' costs, anything else among its names."""
    ran, of, value = w["ran"], kind(w, step, name), w["bound"][name]
    names, held = [n for e in ran.get("errors", []) for n in e.get("names", [])], ran.get("runs") or []
    if of == "node run":
        return any(r.get("node") == value for r in held)
    if of == "cost":
        return any(r.get("cost") == float(value) for r in held)
    return value in names or (of == "operation outcome" and any(r.get("outcome") == value for r in held))


@W.local("ThenDoes")
@W.local("ThenDoesNot")
def run_then(step):
    """The program runtime refuses this request; it names the graph node g1, the operation outcome o1, the node run
    n1 (not n3) and the cost c1; the node run n4 has the operation outcome o2, n6 the cost c1."""
    if not mine(step):
        return False
    w = G.world(step)
    ran = w["ran"]
    if step.term in ("refuse", "refuses") and step.template == "ThenDoes":
        assert ran.get("outcome") == "refused", ran
    elif step.term == "name":
        assert named(w, step, step.names[-1]) == (step.template == "ThenDoes"), (step.text, w["bound"], ran)
    elif step.term in ("has", "have") and w["kinds"].get(step.names[0]) == "node run":
        field = "cost" if kind(w, step, step.names[-1]) == "cost" else "outcome"
        want = float(w["bound"][step.names[-1]]) if field == "cost" else w["bound"][step.names[-1]]
        held = [r for r in ran.get("runs") or [] if r.get("node") == w["bound"][step.names[0]]]
        assert held and all(r.get(field) == want for r in held), (step.text, w["bound"], ran)
    else:
        return False
    return None

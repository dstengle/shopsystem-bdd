"""features/graphs.feature's program run refused at a fan-out with nothing to range over, keeping the node runs that
already ran (graphs r60, r61, i1294): a program, as spec_program_source writes it, a plugin agent node for each node
run the program has, in order, each one's transition taken on its outcome to the next (graphs_handlers_wrapped_program
_untaken's `earlier` and stand-in `claude` on the run's PATH giving back each one's outcome and cost), the last one's
transition fanning out over notes to a graph node, run as `python3 <program> --inputs {}`.

Where the fan-out holds a trigger referent, its `every` body relates each note to the notebook the line's trigger
names (the transition's `names`), which the run's request does not name, while the stand-in read binding (`READS`)
returns notes; else its body holds of every note and the read binding returns none. Either way the run is refused,
naming the graph node the fan-out reaches (`notes.mark`) and the trigger referent's kind (`notebook`) or the fan-out
(`every note`), with each node run that already ran, its outcome and cost. A handler takes a step only in a scenario
of the graphs capability that runs a program whose transition holds a fan-out and is refused (`mine`); this module
loads after graphs_handlers_wrapped_program_run and graphs_handlers_wrapped_program_takes, so its handlers are tried
first."""
import json
import os
import subprocess
import sys

import spec_program_source

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
R = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped.py"))]
PROGRAM, NODE, READS, BIN = "program.py", "node.py", "reads.py", "bin"
ENTRY, FANNED = "notes.open", "notes.mark"
NOTES = [{"id": "note-1", "of": ["notebook-1"]}, {"id": "note-2", "of": ["notebook-2"]}]
NOTE, NOTEBOOK = {"ref": "x4", "kind": "note", "value": None}, {"ref": "x2", "kind": "notebook", "value": None}
OF = {"pred": "rel", "args": ["of", NOTE, NOTEBOOK]}
UNASKED, EMPTY = "trigger referent the request does not name", "fan-out with no read object"


def untaken():
    """graphs_handlers_wrapped_program_untaken, which loads after this module: its node runs and its Thens' reading."""
    return sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_") and getattr(
        m, "__file__", "").endswith("graphs_handlers_wrapped_program_untaken.py"))]


def mine(step):
    names = [s.name for s in R.steps(step)]
    return (G.mine(step) and any(n.startswith("the person runs the program") for n in names)
            and any(" holds the fan-out " in n and n.startswith("the graph transition") for n in names)
            and any(n.startswith("the program runtime refuses") for n in names))


def asked(w):
    """Whether the fan-out holds a trigger referent: the scenario's Givens name one."""
    return any(k == "trigger referent" for k in w["kinds"].values())


def program(step, w):
    """The program as data: a plugin agent node per node run the program has, each one's transition taken on its
    outcome to the next, the last one's fanning out over notes to `notes.mark`, its body relating each note to the
    trigger's notebook where the fan-out holds a trigger referent, an exit transition leaving that node."""
    kinds, bound, U = w["kinds"], w["bound"], untaken()
    ran = U.earlier(step, w)
    body = [OF] if asked(w) else []
    fan = {"ref": "x4", "kind": "note",
           "logic": {"op": "every", "refs": [NOTE], "body": body, "scope": None, "count": None}}
    bound.update({n: FANNED for n, k in kinds.items() if k == "graph node"})
    bound.update({n: "notebook" for n, k in kinds.items() if k == "trigger referent"})
    bound.update({n: "every note" for n, k in kinds.items() if k == "fan-out"})
    chain = [op for op, _, _ in ran] or [ENTRY]
    transitions = [{"requirement": "notebook#r%d" % (i + 1), "leaves": op, "reaches": chain[i + 1], "exit": None,
                    "outcome": outcome, "reason": None, "fan-outs": [], "forwards": []}
                   for i, (op, outcome, _) in enumerate(ran[:-1])]
    transitions += [{"requirement": "notebook#r8", "leaves": chain[-1], "reaches": FANNED, "exit": None,
                     "outcome": ran[-1][1] if ran else None, "reason": None, "fan-outs": [fan], "forwards": [],
                     "names": [{"ref": "x2", "kind": "notebook"}] if asked(w) else []},
                    {"requirement": "notebook#r9", "leaves": FANNED, "reaches": None, "exit": "done",
                     "outcome": "done", "reason": None}]
    nodes = ([{"operation": op, "invokes": {"plugin agent": op}} for op, _, _ in ran]
             or [{"operation": ENTRY, "invokes": None}])
    nodes.append({"operation": FANNED, "invokes": {"script command": NODE},
                  "parameters": [{"name": "note", "positional": 1, "option": None, "flag": False, "kind": "note"}]})
    stand_in = step.repo / BIN / "claude"
    stand_in.parent.mkdir(exist_ok=True)
    stand_in.write_text(U.CLAUDE % (sys.executable, json.dumps({op: [o, c] for op, o, c in ran})))
    stand_in.chmod(0o755)
    reads = {"note": {"operation": "notes.list", "command": READS, "supplies": ["note.of"]}}
    return {"entry": chain[0], "nodes": nodes, "transitions": transitions, "reads": reads, "relations": {}}


@W.local("WhenRequests")
def runs(step):
    """`python3 <program> --inputs {}`: the program run, its request naming no notebook, or its read naming no note."""
    if not mine(step):
        return False
    w = G.world(step)
    (step.repo / NODE).write_text("import json\nprint(json.dumps({'outcome': 'done', 'errors': []}))\n")
    (step.repo / READS).write_text("import json\nprint(json.dumps({'outcome': 'returned', 'errors': [], "
                                   "'content': %r}))\n" % (NOTES if asked(w) else []))
    path = step.repo / PROGRAM
    path.write_text(spec_program_source.source(step.repo, program(step, w)))
    env = {**os.environ, "PATH": os.pathsep.join([str(step.repo / BIN), os.environ.get("PATH", "")])}
    ran = subprocess.run([sys.executable, str(path), "--inputs", "{}"], capture_output=True, text=True,
                         cwd=step.repo, timeout=120, env=env)
    try:
        w["ran"] = json.loads(ran.stdout)
    except ValueError:
        w["ran"] = {"outcome": None, "stdout": ran.stdout, "stderr": ran.stderr}
    return None


@W.local("ThenDoes")
@W.local("ThenDoesNot")
def run_then(step):
    """The program runtime refuses this request, for its reason; it names the graph node g2, the trigger referent t1
    or the fan-out f1, the node run n1 (not n3), the operation outcome o1 and the cost c1; the node run n4 has the
    operation outcome o1, n6 the cost c1."""
    if not mine(step):
        return False
    w = G.world(step)
    ran = w["ran"]
    if step.term in ("refuse", "refuses") and step.template == "ThenDoes":
        assert ran.get("outcome") == "refused", ran
        assert [e.get("reason") for e in ran.get("errors", [])] == [UNASKED if asked(w) else EMPTY], ran
        return None
    return then(step)


def then(step):
    """A naming Then or a node run's outcome or cost, read as graphs_handlers_wrapped_program_untaken reads it."""
    w, U = G.world(step), untaken()
    ran = w["ran"]
    if step.term == "name":
        assert U.named(w, step, step.names[-1]) == (step.template == "ThenDoes"), (step.text, w["bound"], ran)
    elif step.term in ("has", "have") and w["kinds"].get(step.names[0]) == "node run":
        field = "cost" if U.kind(w, step, step.names[-1]) == "cost" else "outcome"
        want = float(w["bound"][step.names[-1]]) if field == "cost" else w["bound"][step.names[-1]]
        held = [r for r in ran.get("runs") or [] if r.get("node") == w["bound"][step.names[0]]]
        assert held and all(r.get(field) == want for r in held), (step.text, w["bound"], ran)
    else:
        return False
    return None

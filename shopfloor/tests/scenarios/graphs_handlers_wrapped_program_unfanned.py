"""features/graphs.feature's program run whose fan-out has nothing to range over (graphs r58, r59, i1291): a program,
as spec_program_source writes it, whose entry's transition fans out over notes to a graph node, run as `python3
<program> --inputs {}`.

Where the fan-out holds a trigger referent, its `every` body relates each note to the notebook the line's trigger
names (the transition's `names`), which the run's request does not name, while the stand-in read binding (`READS`)
returns notes; else its body holds of every note and the read binding returns none. Either way the run is refused,
naming the graph node the fan-out reaches (`notes.label`) and the trigger referent's kind (`notebook`) or the fan-out
(`every note`). A handler takes a step only in a scenario of the graphs capability that runs a program whose
transition holds a fan-out and names no node run (`mine`); this module loads after graphs_handlers_wrapped_program_run,
so its handlers are tried first."""
import json
import subprocess
import sys

import spec_program_source

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
R = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped.py"))]
PROGRAM, NODE, READS = "program.py", "node.py", "reads.py"
ENTRY, FANNED = "notes.add", "notes.label"
NOTES = [{"id": "note-1", "of": ["notebook-1"]}, {"id": "note-2", "of": ["notebook-2"]}]
NOTE, NOTEBOOK = {"ref": "x4", "kind": "note", "value": None}, {"ref": "x2", "kind": "notebook", "value": None}
OF = {"pred": "rel", "args": ["of", NOTE, NOTEBOOK]}
UNASKED, EMPTY = "trigger referent the request does not name", "fan-out with no read object"


def mine(step):
    names = [s.name for s in R.steps(step)]
    return (G.mine(step) and any(n.startswith("the person runs the program") for n in names)
            and any(" holds the fan-out " in n and n.startswith("the graph transition") for n in names)
            and not any("node run" in n for n in names))


def asked(w):
    """Whether the fan-out holds a trigger referent: the scenario's Givens name one."""
    return any(k == "trigger referent" for k in w["kinds"].values())


def program(w):
    """The program as data: the entry's transition fanning out over notes to `notes.label`, its body relating each
    note to the trigger's notebook where the fan-out holds a trigger referent, an exit transition leaving the node."""
    kinds, bound = w["kinds"], w["bound"]
    body = [OF] if asked(w) else []
    fan = {"ref": "x4", "kind": "note",
           "logic": {"op": "every", "refs": [NOTE], "body": body, "scope": None, "count": None}}
    bound.update({n: FANNED for n, k in kinds.items() if k == "graph node"})
    bound.update({n: "notebook" for n, k in kinds.items() if k == "trigger referent"})
    bound.update({n: "every note" for n, k in kinds.items() if k == "fan-out"})
    transitions = [{"requirement": "notebook#r1", "leaves": None, "reaches": FANNED, "exit": None, "outcome": None,
                    "reason": None, "fan-outs": [fan], "forwards": [],
                    "names": [{"ref": "x2", "kind": "notebook"}] if asked(w) else []},
                   {"requirement": "notebook#r9", "leaves": FANNED, "reaches": None, "exit": "done",
                    "outcome": "done", "reason": None}]
    nodes = [{"operation": ENTRY, "invokes": None},
             {"operation": FANNED, "invokes": {"script command": NODE},
              "parameters": [{"name": "note", "positional": 1, "option": None, "flag": False, "kind": "note"}]}]
    reads = {"note": {"operation": "notes.list", "command": READS, "supplies": ["note.of"]}}
    return {"entry": ENTRY, "nodes": nodes, "transitions": transitions, "reads": reads, "relations": {}}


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
    path.write_text(spec_program_source.source(step.repo, program(w)))
    ran = subprocess.run([sys.executable, str(path), "--inputs", "{}"], capture_output=True, text=True,
                         cwd=step.repo, timeout=120)
    try:
        w["ran"] = json.loads(ran.stdout)
    except ValueError:
        w["ran"] = {"outcome": None, "stdout": ran.stdout, "stderr": ran.stderr}
    return None


@W.local("ThenDoes")
def run_then(step):
    """The program runtime refuses this request, for its reason; it names the graph node g2, the trigger referent t1
    or the fan-out f1."""
    if not mine(step):
        return False
    w = G.world(step)
    ran = w["ran"]
    if step.term == "refuse":
        assert ran.get("outcome") == "refused", ran
        assert [e.get("reason") for e in ran.get("errors", [])] == [UNASKED if asked(w) else EMPTY], ran
    elif step.term == "name":
        names = [n for e in ran.get("errors", []) for n in e.get("names", [])]
        assert w["bound"][step.names[-1]] in names, (w["bound"], ran)
    else:
        return False
    return None

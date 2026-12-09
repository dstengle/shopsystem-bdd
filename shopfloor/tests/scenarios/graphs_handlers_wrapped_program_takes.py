"""features/graphs.feature's node runs (graphs r51, r54, i1286): a program, as spec_program_source writes it, whose
entry's transition fans out over the notes its read binding returns to a graph node, and, where the Givens say a
transition leaves that node, a transition forwarding the note to another graph node.

The read binding of a note is a stand-in script command (`READS`) returning two notes, the read object `note-1` and
another (`OBJECTS`); each graph node's script command a stand-in (`NODE`) that gives back `done`, an exit transition
leaving the last. The node the fan-out reaches is `notes.label`, the one a forwarding transition reaches `notes.file`,
each with its note as its first positional parameter, so a node run's arguments are its read object's id. The program
runs as `python3 <program> --inputs {}`, and the Thens read the node runs its final state keeps (`runs`). A handler
takes a step only in a scenario of the graphs capability that runs a program and names a node run (`mine`); this
module loads after graphs_handlers_wrapped_program_run, so its handlers are tried first."""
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
ENTRY, FANNED, FORWARDED = "notes.add", "notes.label", "notes.file"
OBJECTS = [{"id": "note-1", "status": "draft"}, {"id": "note-2", "status": "active"}]
EVERY = {"op": "every", "refs": [{"ref": "x4", "kind": "note", "value": None}], "body": [], "scope": None,
         "count": None}
TAKES = [{"name": "note", "positional": 1, "option": None, "flag": False, "kind": "note"}]


def mine(step):
    names = [s.name for s in R.steps(step)]
    return (G.mine(step) and any(n.startswith("the person runs the program") for n in names)
            and any("node run" in n for n in names))


def node(operation):
    return {"operation": operation, "invokes": {"script command": NODE}, "parameters": TAKES}


def exit_of(operation):
    return {"requirement": "notebook#r9", "leaves": operation, "reaches": None, "exit": "done", "outcome": "done",
            "reason": None}


def program(w):
    """The program as data: the entry's transition fanning out over the notes to `notes.label`, and, when the Givens
    say a transition leaves a node, one forwarding the note from there to `notes.file`."""
    bound, kinds = w["bound"], w["kinds"]
    left = [o for s, o in R.facts(w, "leave", "graph node")]
    reached = [o for s, o in R.facts(w, "reach", "graph node")]
    fan = {"ref": "x4", "kind": "note", "logic": EVERY}
    transitions = [{"requirement": "notebook#r1", "leaves": None, "reaches": FANNED, "exit": None, "outcome": None,
                    "reason": None, "fan-outs": [fan], "forwards": []}]
    nodes = [{"operation": ENTRY, "invokes": None}, node(FANNED)]
    if left:
        bound.update({n: FANNED for n in left})
        bound.update({n: FORWARDED for n in reached})
        transitions.append({"requirement": "notebook#r2", "leaves": FANNED, "reaches": FORWARDED, "exit": None,
                            "outcome": "done", "reason": None, "fan-outs": [],
                            "forwards": [{"ref": "x2", "kind": "note"}]})
        nodes.append(node(FORWARDED))
        transitions.append(exit_of(FORWARDED))
    else:
        bound.update({n: FANNED for n in reached})
        transitions.append(exit_of(FANNED))
    bound.update({n: OBJECTS[0]["id"] for n, k in kinds.items() if k == "read object"})
    reads = {"note": {"operation": "notes.list", "command": READS, "supplies": ["note.status"]}}
    return {"entry": ENTRY, "nodes": nodes, "transitions": transitions, "reads": reads, "relations": {}}


@W.local("WhenRequests")
def runs(step):
    """`python3 <program> --inputs {}`: the program run, its nodes run once for each note they take."""
    if not mine(step):
        return False
    w = G.world(step)
    (step.repo / NODE).write_text("import json, sys\nprint(json.dumps({'outcome': 'done', 'errors': [], "
                                  "'content': sys.argv[1:]}))\n")
    (step.repo / READS).write_text("import json\nprint(json.dumps({'outcome': 'returned', 'errors': [], "
                                   "'content': %r}))\n" % OBJECTS)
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
    """The program runtime keeps the node run n2; the graph node g3 has it; it takes the read object r1."""
    if not mine(step):
        return False
    w = G.world(step)
    ran, subject, obj = w["ran"], step.names[0] if step.names else None, step.names[-1]
    if step.term in ("keep", "keeps", "write"):        # keep reads as write
        assert ran.get("runs") and ran.get("outcome") != "refused", ran
        w.setdefault("runs", {})[obj] = ran["runs"]
    elif step.term == "has" and w["kinds"].get(subject) == "graph node":
        held = [r for r in w["runs"][obj] if r["node"] == w["bound"][subject]]
        assert held, (w["bound"][subject], ran["runs"])
        w["runs"][obj] = held
    elif step.term in ("take", "takes"):
        want = w["bound"][obj]
        taking = [r for r in w["runs"][subject] if ((r.get("takes") or {}).get("object") or {}).get("id") == want]
        assert taking and all(r["arguments"] == [want] for r in taking), (want, w["runs"][subject])
        others = [r for r in w["runs"][subject] if r not in taking]
        assert all(r["arguments"] != [want] for r in others), others      # never an argument fixed per operation
    else:
        return False
    return None


def untaken(step):
    """The key of `the node run n2 takes the read object r1`, which `features vocab --check` reads: what is left when
    `run_then` takes no step."""
    raise AssertionError("no handler of the graphs scenarios took the step: %s" % step.text)


sys.modules["vocab"].handler("ThenDoes", "take")(untaken)       # `features vocab --check`

"""The graph of each graph-runner scenario (i1295) as the program spec_program_source runs, built from the Givens
graph_runner_world keeps; not a handler module itself, loaded by path as `shop_graph_runner_programs`.

A graph whose node runs the Givens name for the graph is a chain of agent nodes before its last node (`refused`:
r8-r10, r13): the last node ends with an outcome no transition leaving it takes, or one whose one transition binds
a note and holds the precondition that it is a draft while the run's request names the active one, or the chain's
last transition fans out over notes to a node, its body relating each note to the notebook the run's request does not name, or over no note.
A graph whose transition holds a fan-out or forwards a referent fans out over two notes from its entry (`fanned`: r5,
r6). Any other graph is a transition leaving its entry node on the outcome or the refusal reason the entry's run gives
back, beside a transition leaving it on another (`decoy`), the node it reaches asking the question its entry's run
replied when a node run of the entry has a replied reason (r11), binding a note and holding the precondition that the note
is a draft when the Givens say so, the run's request naming the draft note when the note satisfies it, else the
active one (`taken`: r1-r4, r7). A graph whose fan-out holds restrictions fans out over the things of its given
table, the condition of each restriction its body (`restricted`: r16, r17)."""
import re
import sys

X = sys.modules["shop_graph_runner_world"]
ENTRY, REACHED, DECOY = "notes.add", "notes.file", "notes.archive"
FANNED, FORWARDED, ENDING = "notes.label", "notes.file", "notes.archive"     # ENDING: no chain node
UNHELD = "notes.publish"     # no chain node either: what a transition whose precondition does not hold reaches
FILED, REASON, FAILED = "filed", "no-text", "failed"
NOTES = [{"id": "note-1", "status": "draft", "of": ["notebook-1"]},
         {"id": "note-2", "status": "active", "of": ["notebook-2"]}]
NOTE, NOTEBOOK = {"ref": "x4", "kind": "note", "value": None}, {"ref": "x2", "kind": "notebook", "value": None}
DRAFT = {"op": "some", "refs": [NOTE], "body": [{"pred": "attr", "args": [NOTE, "status", "`draft`"]}],
         "scope": None, "count": None}
OF = {"pred": "rel", "args": ["of", NOTE, NOTEBOOK]}
TAKES = [{"name": "note", "positional": 1, "option": None, "flag": False, "kind": "note"}]
ASKS = [{"name": "question", "positional": None, "option": "--question", "flag": False, "kind": "question"}]
READ = {"note": {"operation": "notes.list", "command": "%s note" % X.READS, "supplies": ["note.status", "note.of"]},
        "notebook": {"operation": "notebooks.list", "command": "%s notebook" % X.READS, "supplies": []}}


def graph(entry, nodes, transitions, reads=None):
    return {"entry": entry, "nodes": nodes, "transitions": transitions, "reads": reads or {}, "relations": {}}


def ranges(body):
    return {"ref": NOTE["ref"], "kind": "note",
            "logic": {"op": "every", "refs": [NOTE], "body": body, "scope": None, "count": None}}


def refused(step, w):
    """(program, inputs, notes) of a graph that has node runs: its chain, then its last node."""
    bound, kinds = w["bound"], w["kinds"]
    ran = X.chain(step, w)
    fans = [o for s, o in X.facts(w, "holds", "fan-out", of="graph transition")]
    asked = any(k == "trigger referent" for k in kinds.values())
    agents, transitions = X.linked(ran[:-1], ran[-1][0]) if fans else X.linked(ran, ENDING)
    bound.update({n: ENDING for n, k in kinds.items() if k == "graph node"})
    bound.update({n: FAILED for n, k in kinds.items() if k == "operation outcome" and n not in bound})
    if not fans:
        nodes, inputs, notes, reads = agents + [X.script(ENDING, FAILED)], {}, (), None
        if X.facts(w, "bind", "shared referent"):     # r13: the outcome's one transition, its precondition unheld
            transitions.append({"requirement": "notebook#r8", "leaves": ENDING, "reaches": UNHELD, "exit": None,
                                "outcome": FAILED, "reason": None, "fan-outs": [], "forwards": [],
                                "binds": [{"ref": NOTE["ref"], "kind": "note"}], "condition": {"logic": DRAFT}})
            nodes, inputs, notes, reads = nodes + [X.script(UNHELD)], {"note": NOTES[1]["id"]}, NOTES, READ
            transitions.append(X.exit_of(UNHELD))
            bound.update({n: "note" for n, k in kinds.items() if k == "shared referent"})
        return graph(agents[0]["operation"] if agents else ENDING, nodes, transitions, reads), inputs, notes
    bound.update({n: "notebook" for n, k in kinds.items() if k == "trigger referent"})
    bound.update({n: "every note" for n in fans})
    op, outcome, _ = ran[-1]
    transitions += [{"requirement": "notebook#r8", "leaves": op, "reaches": ENDING, "exit": None, "outcome": outcome,
                     "reason": None, "fan-outs": [ranges([OF] if asked else [])], "forwards": [],
                     "names": [NOTEBOOK] if asked else []}, X.exit_of(ENDING)]
    agents.append({"operation": op, "invokes": {"plugin agent": op}})
    nodes = agents + [X.script(ENDING, parameters=TAKES)]
    return graph(agents[0]["operation"], nodes, transitions, READ), {}, NOTES if asked else ()


def fanned(step, w):
    """(program, inputs, notes) of a graph whose entry's transition fans out over two notes to a node, and, where the
    Givens say a transition leaves that node, forwards each note on to another."""
    bound, kinds = w["bound"], w["kinds"]
    left = [o for s, o in X.facts(w, "leave", "graph node")]
    reached = [o for s, o in X.facts(w, "reach", "graph node") if o not in left]
    transitions = [{"requirement": "notebook#r1", "leaves": None, "reaches": FANNED, "exit": None, "outcome": None,
                    "reason": None, "fan-outs": [ranges([])], "forwards": []}]
    nodes = [{"operation": ENTRY, "invokes": None}, X.script(FANNED, parameters=TAKES)]
    if left:
        bound.update({n: FANNED for n in left})
        bound.update({n: FORWARDED for n in reached})
        transitions += [{"requirement": "notebook#r2", "leaves": FANNED, "reaches": FORWARDED, "exit": None,
                         "outcome": "done", "reason": None, "fan-outs": [],
                         "forwards": [{"ref": "x2", "kind": "note"}]},
                        X.exit_of(FORWARDED)]
        nodes.append(X.script(FORWARDED, parameters=TAKES))
    else:
        bound.update({n: FANNED for n in reached})
        transitions.append(X.exit_of(FANNED))
    bound.update({n: NOTES[0]["id"] for n, k in kinds.items() if k == "read object"})
    return graph(ENTRY, nodes, transitions, READ), {}, NOTES


def taken(step, w):
    """(program, inputs, notes) of a graph whose transition leaves its entry on the outcome, the refusal reason or
    the condition the Givens name."""
    bound, kinds = w["bound"], w["kinds"]
    held = {kinds.get(o): o for s, o in X.facts(w, "holds", of="graph transition")}
    bound.update({n: ENTRY for s, n in X.facts(w, "leave", "graph node")})
    bound.update({n: REACHED for s, n in X.facts(w, "reach", "graph node")})
    for node, run in X.facts(w, "has", "node run", of="graph node"):
        bound[run] = bound.get(node)
    said, outcome, reason, other = (), None, None, None
    if "operation outcome" in held:
        said, outcome, other = (FILED,), FILED, ("done", None)
        bound[held["operation outcome"]] = FILED
    elif "replied reason" in held:
        said, outcome, reason, other = ("refused", REASON), "refused", REASON, ("refused", "other")
        bound[held["replied reason"]] = REASON
    replied = X.facts(w, "has", "replied reason", of="node run")      # r11: the entry's run replied it
    if replied:
        said = ("refused", REASON)
        bound.update({r: REASON for s, r in replied})
    transition = {"requirement": "notebook#r1", "leaves": ENTRY, "reaches": REACHED, "exit": None,
                  "outcome": outcome, "reason": reason, "fan-outs": [], "forwards": []}
    if X.facts(w, "bind", "shared referent"):
        transition["binds"] = [{"ref": NOTE["ref"], "kind": "note"}]
        bound.update({n: "note" for n, k in kinds.items() if k == "shared referent"})
    if "precondition" in held:
        transition["condition"] = {"logic": DRAFT}
    bound.update({n: "notebook#r1" for n, k in kinds.items() if k in ("requirement", "graph transition")})
    transitions = [transition, X.exit_of(REACHED)]
    nodes = [X.script(ENTRY, *said), X.script(REACHED, parameters=ASKS if replied else None)]
    if other:
        transitions += [{**transition, "requirement": "notebook#r2", "reaches": DECOY, "outcome": other[0],
                         "reason": other[1]}, X.exit_of(DECOY)]
        nodes.append(X.script(DECOY))
    satisfied = X.facts(w, "satisfy", "precondition")
    named = any(" with the shared referent " in n for n in X.names(step))
    inputs = {"note": NOTES[0 if satisfied else 1]["id"]} if named else {}
    return graph(ENTRY, nodes, transitions, READ if "precondition" in held else None), inputs, NOTES


def note(text, default):
    """A note the given data describes (`note-1, a note whose status is draft`), else `default`."""
    found = re.search(r"(\S+), a note whose status is (\w+)", text or "")
    return {"id": found.group(1), "status": found.group(2), "of": []} if found else default


def inherited(step, w):
    """(program, inputs, notes) of a graph whose transition inherits a note (r14, r15): its entry fans out over one
    note, the read object, to the node the transition leaves, which goes on to another node while that note satisfies
    the precondition, its status the one the precondition names; the run's request names the other note, of the
    other status, so the transition is taken on the note the node run it leaves took, never on the request's."""
    bound, kinds, data = w["bound"], w["kinds"], w.get("data", {})
    unheld = any(" satisfies no precondition" in n for n in X.names(step))
    found = re.search(r"the status of the note is (\w+)", data.get("p1", ""))
    status = found.group(1) if found else NOTES[0]["status"]
    took = note(data.get("r1"), NOTES[1 if unheld else 0])
    asked = note(data.get(next((n for n, k in kinds.items() if k == "graph"), ""), ""), NOTES[0 if unheld else 1])
    held = {"op": "some", "refs": [NOTE], "body": [{"pred": "attr", "args": [NOTE, "status", "`%s`" % status]}],
            "scope": None, "count": None}
    one = [{"pred": "attr", "args": [NOTE, "id", "`%s`" % took["id"]]}]
    transitions = [{"requirement": "notebook#r1", "leaves": None, "reaches": FANNED, "exit": None, "outcome": None,
                    "reason": None, "fan-outs": [ranges(one)], "forwards": []},
                   {"requirement": "notebook#r2", "leaves": FANNED, "reaches": REACHED, "exit": None,
                    "outcome": None, "reason": None, "fan-outs": [], "forwards": [], "condition": {"logic": held},
                    "inherits": [{"ref": NOTE["ref"], "kind": "note"}]}, X.exit_of(REACHED)]
    nodes = [{"operation": ENTRY, "invokes": None}, X.script(FANNED, parameters=TAKES), X.script(REACHED)]
    bound.update({n: FANNED for s, n in X.facts(w, "leave", "graph node")})
    bound.update({n: REACHED for s, n in X.facts(w, "reach", "graph node")})
    for node, run in X.facts(w, "has", "node run", of="graph node"):
        bound[run] = bound.get(node)
    bound.update({n: took["id"] for n, k in kinds.items() if k == "read object"})
    return graph(ENTRY, nodes, transitions, READ), {"note": asked["id"]}, [took, asked]


WHOSE = re.compile(r"whose (\w+) is `([^`]+)`")


def restricted(step, w):
    """(program, inputs, things) of a graph whose entry's transition fans out to a node over the things the fan-out's
    given table holds (r16, r17), its body the condition of each restriction the fan-out holds, read off its given
    data (`whose triage is `fix now``): the node runs only for a thing that meets every one; the read object bound
    to the thing its given data names."""
    bound, data = w["bound"], w.get("data", {})
    fan = next(o for s, o in X.facts(w, "holds", "fan-out"))
    body = [{"pred": "attr", "args": [NOTE, attribute, "`%s`" % value]}
            for s, r in X.facts(w, "holds", "restriction", of="fan-out") if s == fan
            for attribute, value in WHOSE.findall(data.get(r, ""))]
    rows = data.get(fan) or []
    things = [{**{k: v for k, v in row.items() if k != next(iter(row))}, "id": next(iter(row.values())), "of": []}
              for row in rows]
    transitions = [{"requirement": "notebook#r1", "leaves": None, "reaches": FANNED, "exit": None, "outcome": None,
                    "reason": None, "fan-outs": [ranges(body)], "forwards": []}, X.exit_of(FANNED)]
    nodes = [{"operation": ENTRY, "invokes": None}, X.script(FANNED, parameters=TAKES)]
    bound.update({n: FANNED for s, n in X.facts(w, "reach", "graph node")})
    for node, run in X.facts(w, "has", "node run", of="graph node"):
        bound[run] = bound.get(node)
    for n in (n for n, k in w["kinds"].items() if k == "read object"):
        bound[n] = data.get(n, "").split(",")[0]
    reads = {"note": {**READ["note"], "supplies": ["note.%s" % a["args"][1] for a in body]}}
    return graph(ENTRY, nodes, transitions, reads), {}, things


def program(step, w):
    """(program, inputs, notes) of the scenario's graph."""
    if X.facts(w, "holds", "restriction", of="fan-out"):
        return restricted(step, w)
    if X.facts(w, "inherit"):
        return inherited(step, w)
    if X.facts(w, "has", "node run", of="graph"):
        return refused(step, w)
    if X.facts(w, "holds", "fan-out") or X.facts(w, "forward"):
        return fanned(step, w)
    return taken(step, w)

"""The graph of each graph-runner scenario (i1383) as the program spec_program_source runs and the routing table its
stand-in route command answers from, built from the Givens graph_runner_world keeps; not a handler module itself,
loaded by path as `shop_graph_runner_programs`. Each returns (program, table, inputs).

A graph whose node runs the Givens name for the graph is a chain of agent nodes the entry's routing starts, its last
node ending with an outcome the table does not hold, which the route refuses (`refused`, r8), or, where they say none
has a next request nor an exit node, two nodes the entry's routing requests side by side, neither routed on
(`unended`, r22). A node run's next request is a request of another node naming a note, routed from a node that gave
back a refusal with its errors (`requested`, r18); its exit node is the table's end of a node's outcome (`exited`,
r21); a graph for an operation that takes a note is run without one (`unnamed`, r20); any other graph routes the node
run of its one node (`routed`, r19)."""
import sys

X = sys.modules["shop_graph_runner_world"]
FIRST, REACHED, LAST = "notes.add", "notes.file", "notes.archive"     # LAST: no chain node
FAILED, REASON, NOTE = "failed", "no-text", "note-1"
TAKES = [{"name": "note", "kind": "note"}]


def ending(table, operation, outcome="done", reason=None):
    table["%s %s" % (operation, outcome)] = {"ends": {"outcome": outcome, "reason": reason}}
    return table


def refused(step, w):
    """A chain of the graph's node runs, then its last node, giving back an outcome no routing takes (r8)."""
    ran = X.chain(step, w)
    agents, table = X.linked(ran, LAST)
    w["bound"].update({n: LAST for n, k in w["kinds"].items() if k == "graph node"})
    w["bound"].update({n: FAILED for n, k in w["kinds"].items() if k == "operation outcome" and n not in w["bound"]})
    return X.graph(agents + [X.script(LAST, FAILED)]), table, {}


def unended(step, w):
    """Two nodes the entry's routing requests, each routed to no next request and no exit node (r22)."""
    had = [o for s, o in X.facts(w, "has", "node run", of="graph")]
    ops = [FIRST, REACHED]
    w["bound"].update({n: op for n, op in zip(had, ops)})
    w["bound"].update({o: X.UNRUN for s, o in X.facts(w, "has", "node run", of="graph", positive=False)})
    table = {"%s -" % X.ENTRY: {"requests": [{"operation": op} for op in ops]}}
    table.update({"%s done" % op: {"requests": []} for op in ops})
    return X.graph([X.script(op) for op in ops]), table, {}


def requested(step, w):
    """A node run giving back a refusal with its errors, whose routing returns a next request of another node naming
    a note, which an exit follows (r18)."""
    request = {"operation": REACHED, "note": NOTE, "lines": ["notebook#r1"]}
    for run, nxt in X.facts(w, "has", "next request", of="node run"):
        w["bound"][run], w["bound"][nxt] = FIRST, request
    w["bound"].update({o: REACHED for s, o in X.facts(w, "for", "operation")})
    table = {"%s -" % X.ENTRY: {"requests": [{"operation": FIRST}]},
             "%s refused" % FIRST: {"requests": [request]}}
    nodes = [X.script(FIRST, "refused", REASON), X.script(REACHED, parameters=X.TAKES)]
    return X.graph(nodes), ending(table, REACHED), {}


def exited(step, w):
    """A node run whose routing returns the exit node of a refusal with its reason (r21)."""
    for run, _ in X.facts(w, "has", "exit node", of="node run"):
        w["bound"][run] = FIRST
    w["bound"].update({n: "refused" for n, k in w["kinds"].items() if k == "operation outcome"})
    table = ending({"%s -" % X.ENTRY: {"requests": [{"operation": FIRST}]}}, FIRST, "refused", "breaking scenario")
    return X.graph([X.script(FIRST, "refused", REASON)]), table, {}


def unnamed(step, w):
    """A graph for an operation that takes a note, run without one (r20)."""
    w["bound"].update({n: X.ENTRY for n, k in w["kinds"].items() if k == "operation"})
    w["bound"].update({n: "note" for n, k in w["kinds"].items() if k == "shared referent"})
    table = ending({"%s -" % X.ENTRY: {"requests": [{"operation": FIRST}]}}, FIRST)
    return X.graph([X.script(FIRST)], TAKES), table, {}


def routed(step, w):
    """The graph node's one node run, giving back a refusal with its reason, routed to the exit (r19)."""
    w["bound"].update({n: FIRST for n, k in w["kinds"].items() if k == "graph node"})
    for node, run in X.facts(w, "has", "node run", of="graph node"):
        w["bound"][run] = FIRST
    table = ending({"%s -" % X.ENTRY: {"requests": [{"operation": FIRST}]}}, FIRST, "refused")
    return X.graph([X.script(FIRST, "refused", REASON)]), table, {}


def program(step, w):
    """(program, table, inputs) of the scenario's graph."""
    kinds = set(w["kinds"].values())
    if "next request" in kinds:
        return requested(step, w)
    if "exit node" in kinds:
        return exited(step, w)
    if "shared referent" in kinds:
        return unnamed(step, w)
    if X.facts(w, "has", "node run", of="graph") and not X.facts(w, "end with", "operation outcome"):
        return unended(step, w)
    if X.facts(w, "has", "node run", of="graph"):
        return refused(step, w)
    return routed(step, w)

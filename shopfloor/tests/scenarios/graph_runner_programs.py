"""The graph of each graph-runner scenario (i1383) as the program langgraph_source runs and the routing table its
stand-in route command answers from, built from the Givens graph_runner_world keeps; not a handler module itself,
loaded by path as `shop_graph_runner_programs`. Each returns (program, table, inputs).

A graph whose node runs the Givens name for the graph is a chain of agent nodes the entry's routing starts, its last
node ending with an outcome the table does not hold, which the route refuses (`refused`, r8), or, where they say none
has a next request nor an exit node, two nodes the entry's routing requests side by side, neither routed on
(`unended`, r22). A node run's next request is a request of another node naming a note, routed from a node that gave
back a refusal with its errors (`requested`, r18); its exit node is the table's end of a node's outcome (`exited`,
r21); a graph for an operation that takes a note is run without one (`unnamed`, r20); any other graph routes the node
run of its one node (`routed`, r19). A graph node whose node binding has an agent role is a plugin agent's, bound in
the graph adapter contract the scenario's repository holds, what its role and its node setting give it in the settings
file where the Givens say so (`tuned`, r30-r38); one whose node binding grants an agent tool likewise, with that grant, its agent making
a tool call that writes a file where the Givens give one (`granted`, r26-r28); one whose node binding has a reviewer
likewise, its role the reviewer's, its prompt the runtime's own (`reviewed`, r29)."""
import json
import sys

import langgraph_target
from plumbing import layout, toml_edit

X = sys.modules["shop_graph_runner_world"]
FIRST, REACHED, LAST = "notes.add", "notes.file", "notes.archive"     # LAST: no chain node
FAILED, REASON, NOTE = "failed", "no-text", "note-1"
TAKES = [{"name": "note", "kind": "note"}]
ROLE, OTHER = "fixer", "implementer"     # the binding's role, a role it is not
GIVEN = {"model": "haiku", "effort": "max", "agent": "trial-runner"}     # what the Givens give: no default of the three
PASSED = {"model": "sonnet", "effort": "low", "agent": "pr-reviewer"}     # what the settings give that is not the node's
LOOKUP, LOOKED, WRITING = "Read", "Read", "Edit"     # a read-only grant (a tool, not a shell lookup, f1), its name
#   in a prompt, a writing one
SLICED = "never Read a whole file over a few hundred lines"     # the slice rule of a prompt, in its own words (r29)
SLICE = "Bash(sed -n:*)"     # a read-only grant a call can write a file with (r28)
WRITES = "sed -n '1w written.txt' notes.txt"     # such a call: sed -n with a w command (r28)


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


def tuned(step, w):
    """A graph node bound to a plugin agent with an agent role, its one node run routed to the exit (r30-r38). What the
    Givens say the agent role or the node setting has is its `GIVEN`; everything else in the settings file is `PASSED`,
    which the node run passes over: another role's, another operation's node setting, and, where the node's own
    setting has the thing named, its agent role's."""
    given = {X.RAN_WITH[k]: n for n, k in w["kinds"].items() if k in X.RAN_WITH}
    setting = [n for n, k in w["kinds"].items() if k == "node setting"]
    has = {X.RAN_WITH[w["kinds"][o]]: s for s, o in X.facts(w, "has") if w["kinds"].get(o) in X.RAN_WITH}
    own = {f: GIVEN[f] for f, s in has.items() if w["kinds"][s] == "node setting"}
    role = {f: GIVEN[f] for f, s in has.items() if w["kinds"][s] == "agent role"}
    roles = {OTHER: PASSED, **({ROLE: PASSED if setting else role} if setting or role else {})}
    nodes = {REACHED: PASSED, **({FIRST: own} if own else {})}
    lay = layout.located(step.repo)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / langgraph_target.CONTRACT).write_text(
        '[nodes."%s"]\nagent = "%s"\nrole = "%s"\n' % (FIRST, FIRST, ROLE))
    lay.delivery.parent.mkdir(parents=True, exist_ok=True)
    lay.delivery.write_text("".join("%s = %s\n" % ("%s.%s" % (table, json.dumps(name)), toml_edit.literal(held))
                                    for table, of in (("agents", roles), ("nodes", nodes)) for name, held in of.items()))
    w["bound"].update({n: FIRST for n, k in w["kinds"].items() if k in ("graph node", "operation")})
    w["bound"].update({n: GIVEN[f] if f in own or f in role else FIRST for f, n in given.items()})     # r36: the binding's
    w["agents"] = {name: ["done", 0.01] for name in (FIRST, GIVEN["agent"], PASSED["agent"])}
    binding = langgraph_target.contract(step.repo)["nodes"][FIRST]
    node = {"operation": FIRST, "invokes": langgraph_target.invokes(binding), "grants": None,
            "role": langgraph_target.agent_role(binding)}
    return X.graph([node]), ending({"%s -" % X.ENTRY: {"requests": [{"operation": FIRST}]}}, FIRST), {}


def granted(step, w):
    """A graph node bound to a plugin agent whose binding grants an agent tool, a read-only lookup where the Givens
    say its effect is read-only, a writing tool otherwise; its one node run routed to the exit (r26, r27). Where the
    Givens give a writing tool call of it, the lookup is sed -n and its agent makes the call, a w command (r28)."""
    tools = [n for n, k in w["kinds"].items() if k == "agent tool"]
    read_only = {n for n in tools if w.get("effects", {}).get(n) == "read-only"}
    calls = [n for n, e in w.get("call effects", {}).items() if e == "writing"]
    w["bound"].update({n: (SLICE if calls else LOOKUP) if n in read_only else WRITING for n in tools})
    w["bound"].update({n: WRITES for n in calls})
    w["calls"] = {FIRST: [WRITES] * len(calls)}
    (step.repo / "notes.txt").write_text("a note\n")
    lay = layout.located(step.repo)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / langgraph_target.CONTRACT).write_text(
        '[nodes."%s"]\nagent = "%s"\npermission_mode = "dontAsk"\nallowed_tools = %s\n'
        % (FIRST, FIRST, json.dumps([w["bound"][n] for n in tools])))
    w["bound"].update({n: FIRST for n, k in w["kinds"].items() if k in ("graph node", "operation")})
    w["agents"] = {FIRST: ["done", 0.01]}
    binding = langgraph_target.contract(step.repo)["nodes"][FIRST]
    node = {"operation": FIRST, "invokes": langgraph_target.invokes(binding),
            "grants": langgraph_target.grants(binding)}
    return X.graph([node]), ending({"%s -" % X.ENTRY: {"requests": [{"operation": FIRST}]}}, FIRST), {}


def reviewed(step, w):
    """A graph node bound to a plugin agent whose binding has the reviewer role, granting it no tool, so that its
    prompt's slice rule comes of its role alone; its one node run routed to the exit (r29)."""
    lay = layout.located(step.repo)
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / langgraph_target.CONTRACT).write_text(
        '[nodes."%s"]\nagent = "%s"\nrole = "reviewer"\n' % (FIRST, FIRST))
    w["bound"].update({n: FIRST for n, k in w["kinds"].items() if k in ("graph node", "operation")})
    w["bound"].update({n: SLICED for n, k in w["kinds"].items() if k == "slice rule"})
    w["agents"] = {FIRST: ["done", 0.01]}
    binding = langgraph_target.contract(step.repo)["nodes"][FIRST]
    node = {"operation": FIRST, "invokes": langgraph_target.invokes(binding), "grants": None,
            "role": langgraph_target.agent_role(binding)}
    return X.graph([node]), ending({"%s -" % X.ENTRY: {"requests": [{"operation": FIRST}]}}, FIRST), {}


def program(step, w):
    """(program, table, inputs) of the scenario's graph."""
    kinds = set(w["kinds"].values())
    if kinds & {"agent role", "node setting"}:
        return tuned(step, w)
    if "reviewer" in kinds:
        return reviewed(step, w)
    if "agent tool" in kinds:
        return granted(step, w)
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

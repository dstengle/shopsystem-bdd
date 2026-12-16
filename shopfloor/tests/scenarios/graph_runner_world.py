"""What the graph runner's scenarios (graph-runner r8, r18-r22, i1383) and the specification service's run of a graph
(graphs r61, r62, r70) share, not a handler module itself, so the glob does not load it: the handler modules load it by
path as `shop_graph_runner_world`.

The graph runner is today's runtime of a graph (langgraph_runtime*, embedded by langgraph_source): a graph is
a graph as data, wiring only, its graph nodes operations of the notes service, run as `python3 <graph> --inputs
<json>` in the scenario's repository, its final state or its refusal read back (`run`). A graph node's script command
is a stand-in (`NODE`) whose words are the outcome and the reason it gives back; a plugin agent's is a stand-in
`claude` on the run's PATH giving back each agent's outcome and cost, its name, and the `--model` and `--effort` it was run with, logging
the `--allowedTools` and the prompt it was run with (`CLAUDE`, `asked`), and making each tool call the scenario
gives its agent as a shell call in its environment, logging its exit and the files it wrote (`calls`, `denied`, r28);
the route command a stand-in
(`ROUTE`) returning, for the node and the outcome it is given, the next requests and the exit node the scenario's
routing table holds (`routes.json`), refusing an outcome the table does not hold, naming the node and the outcome, and
logging each call with the reply it was given (`routed`). A node run the graph has is the run of an agent node of a
chain the entry's routing starts (`chain`), each node run, outcome and cost a Then names bound to its own. The Givens
are kept as kinds and facts (`world`)."""
import json
import os
import re
import subprocess
import sys

import langgraph_source

GRAPH, NODE, ROUTE, BIN = "graph.py", "node.py", "route.py", "bin"
TABLE, LOG, RUNS, ASKED = "routes.json", "routed.jsonl", "runs", "asked.jsonl"
ENTRY = "notes.run"     # the graph's own operation: its entry node runs nothing
EARLIER = ["notes.add", "notes.file", "notes.label", "notes.list", "notes.tag", "notes.link", "notes.sort"]
OUTCOMES = ["done", "added", "filed", "labelled", "listed", "tagged", "linked"]
COSTS = [0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64]
UNRUN, UNTAKEN = "notes.unrun", "graph node outcome no graph transition takes"
RAN_WITH = {"agent model": "model", "agent effort": "effort", "plugin agent": "agent"}     # a node run's fields of them
TAKES = [{"name": "note", "positional": 1, "option": None, "flag": False, "kind": "note"}]
HAS = re.compile(r"^the node run (\w+) has the (operation outcome|cost) (\w+)$")
STAND_IN = """import json, sys
words = sys.argv[1:]
said, given = words[:words.index("--json")], words[words.index("--json") + 1:]
print(json.dumps({"outcome": said[0] if said else "done", "errors": [{"reason": r, "names": ["note-9"]}
                  for r in said[1:2]], "content": given}))
"""
ROUTER = """import json, sys
words = sys.argv[1:]
def option(o):
    return words[words.index(o) + 1] if o in words else None
node, outcome, reply = option("--from"), option("--outcome"), option("--reply")
with open(%r, "a") as f:
    f.write(json.dumps({"words": words, "reply": open(reply).read() if reply else None}) + "\\n")
said = json.load(open(%r)).get("%%s %%s" %% (node, outcome or "-"))
if said is None:
    print(json.dumps({"outcome": "refused", "errors": [{"reason": %r, "names": [node, outcome or "none"]}],
                      "content": None}))
else:
    print(json.dumps({"outcome": "returned", "errors": [], "content": {"requests": said.get("requests", []),
                                                                     "ends": said.get("ends")}}))
""" % (LOG, TABLE, UNTAKEN)
CLAUDE = """#!%s
import json, os, subprocess, sys
agent = sys.argv[sys.argv.index("--agent") + 1]
said = json.loads(%r)[agent]
model, effort = (sys.argv[sys.argv.index(o) + 1] if o in sys.argv else None for o in ("--model", "--effort"))
at = sys.argv.index("--allowedTools") + 1 if "--allowedTools" in sys.argv else len(sys.argv)
calls = []
for call in json.loads(%r).get(agent, []):
    before = set(os.listdir("."))
    done = subprocess.run(call, shell=True, capture_output=True, text=True)
    calls.append({"call": call, "exit": done.returncode, "wrote": sorted(set(os.listdir(".")) - before)})
with open(%r, "a") as f:
    f.write(json.dumps({"agent": agent, "prompt": sys.argv[sys.argv.index("-p") + 1], "calls": calls,
                        "tools": [x for x in sys.argv[at:] if not x.startswith("--")]}) + "\\n")
print(json.dumps({"type": "result", "total_cost_usd": said[1], "structured_output": {
    "outcome": said[0], "agent": agent, "model": model, "effort": effort}}))
"""


def world(step):
    return step.context.setdefault("graph-runner", {"kinds": {}, "facts": [], "bound": {}})


def steps(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps


def keeps():
    """The verbs a Then of a thing kept is tried with in turn (requested's `KEEPS`), `write` first."""
    return sys.modules["vocab"].vocab4.requested.KEEPS


def names(step):
    return [s.name for s in steps(step)]


def facts(w, term, kind=None, of=None, positive=True):
    """(subject, object) of each fact of `term`, its object of the kind `kind`, its subject of the kind `of`."""
    return [(s, o) for s, t, o, pos in w["facts"] if pos == positive and s is not None and t == term
            and (kind is None or w["kinds"].get(o) == kind) and (of is None or w["kinds"].get(s) == of)]


def given(step):
    """A Given kept: `a graph node g1` as a kind, `the graph g1 has the node run n1` as a fact, one whose subject is
    `no ...` (`no node run of the graph g1 has an exit node`) a fact of no subject."""
    w = world(step)
    if step.template == "GivenK":
        w["kinds"][step.names[0]] = step.kind
        return
    subject = None if (step.subject or "").startswith("no ") else step.names[0]
    w["facts"].append((subject, step.term, step.names[-1] if len(step.names) > 1 else None,
                       step.template == "GivenDoes"))


def script(operation, *said, parameters=None):
    """A graph node whose script command is the stand-in giving back the outcome and reason `said`."""
    node = {"operation": operation, "invokes": {"script command": " ".join((NODE,) + said)}}
    return {**node, "parameters": parameters} if parameters else node


def graph(nodes, takes=None):
    """A graph of the nodes, entered at the graph's own operation, which runs nothing, routed by the stand-in."""
    route = {"command": ROUTE, "parameters": [{"name": "note", "positional": 1, "option": None, "flag": False,
                                               "kind": "note"},
                                              {"name": "node run", "positional": None, "option": "--from",
                                               "flag": False, "kind": "node run"}],
             "options": ["--outcome", "--reply", "--note"]}
    return {"entry": ENTRY, "nodes": [{"operation": ENTRY, "invokes": None}] + nodes, "route": route,
            "takes": takes or []}


def chain(step, w):
    """[(operation, outcome, cost)] of each node run the graph has, in the Givens' order, an agent node each; each
    node run, operation outcome and cost named bound to its own, a node run the graph does not have to an operation no
    node runs."""
    had = [o for s, o in facts(w, "has", "node run", of="graph")]
    ran = [(EARLIER[i], OUTCOMES[i], COSTS[i]) for i in range(len(had))]
    w["bound"].update({n: run[0] for n, run in zip(had, ran)})
    w["bound"].update({o: UNRUN for s, o in facts(w, "has", "node run", of="graph", positive=False)})
    of = dict(zip(had, ran))
    for found in filter(None, (HAS.match(n) for n in names(step))):
        run = of.get(found.group(1))
        if run:
            w["bound"][found.group(3)] = run[1] if found.group(2) == "operation outcome" else str(run[2])
    w["agents"] = {op: [outcome, cost] for op, outcome, cost in ran}
    return ran


def linked(ran, last):
    """The chain's agent nodes and the routing table taking each on its node's outcome to the next, the entry's
    routing to the first, the last to `last`."""
    ops = [op for op, _, _ in ran] + [last]
    table = {"%s -" % ENTRY: {"requests": [{"operation": ops[0]}]}}
    table.update({"%s %s" % (op, outcome): {"requests": [{"operation": ops[i + 1]}]}
                  for i, (op, outcome, _) in enumerate(ran)})
    return [{"operation": op, "invokes": {"plugin agent": op}} for op, _, _ in ran], table


def run(step, graph, table, inputs=None, node=None):
    """The graph written by langgraph_source and run as `python3 <graph> --inputs <json>`, with its stand-ins
    and its routing table, its one graph node `node` alone where given (`--node`, graph-runner r39); its final state or
    its refusal kept as the world's `ran`, each route call as `routed`."""
    w, repo = world(step), step.repo
    (repo / NODE).write_text(STAND_IN)
    (repo / ROUTE).write_text(ROUTER)
    (repo / TABLE).write_text(json.dumps(table))
    stand_in = repo / BIN / "claude"
    stand_in.parent.mkdir(exist_ok=True)
    stand_in.write_text(CLAUDE % (sys.executable, json.dumps(w.get("agents", {})), json.dumps(w.get("calls", {})),
                                     str(repo / ASKED)))
    stand_in.chmod(0o755)
    path = repo / GRAPH
    path.write_text(langgraph_source.source(repo, graph))
    env = {**os.environ, "PATH": os.pathsep.join([str(repo / BIN), os.environ.get("PATH", "")])}
    ran = subprocess.run([sys.executable, str(path), "--inputs", json.dumps(inputs or {}), "--run-folder",
                          str(repo / RUNS)] + (["--node", node] if node else []),
                         capture_output=True, text=True, cwd=repo, timeout=120, env=env)
    try:
        w["ran"] = json.loads(ran.stdout)
    except ValueError:
        w["ran"] = {"outcome": None, "stdout": ran.stdout, "stderr": ran.stderr}
    log = repo / LOG
    w["routed"] = [json.loads(x) for x in log.read_text().splitlines()] if log.is_file() else []
    asked = repo / ASKED
    w["asked"] = [json.loads(x) for x in asked.read_text().splitlines()] if asked.is_file() else []
    return w["ran"]


def kind(w, step, name):
    """The kind of the thing `name`: a Given's, else the step's noun phrase's (`the cost c1`)."""
    np = next((n for n in step.nps if n.endswith(" " + name)), "")
    return w["kinds"].get(name) or np[len("the "):-len(name) - 1]


def named(w, step, name):
    """Whether the refusal names `name`'s value: a code among its reasons, a node run among its names or its node runs,
    an operation outcome among its names or its node runs' outcomes, a cost among its node runs' costs, anything else
    among its names."""
    ran = w["ran"]
    said, held = [n for e in ran.get("errors", []) for n in e.get("names", [])], ran.get("runs") or []
    if name.startswith("`"):
        return name.strip("`") in [e.get("reason") for e in ran.get("errors", [])]
    of, value = kind(w, step, name), w["bound"][name]
    if of == "node run":
        return value in said or any(r.get("node") == value for r in held)
    if of == "cost":
        return any(r.get("cost") == float(value) for r in held)
    return value in said or (of == "operation outcome" and any(r.get("outcome") == value for r in held))


def kept(w, name, positive=True):
    """A node run kept (or not) by the run: the run finished or refused with its node runs, one of the node `name` is
    bound to among them (or none)."""
    ran = w["ran"]
    assert ran.get("runs"), ran
    held = [r for r in ran["runs"] if r.get("node") == w["bound"].get(name)]
    assert bool(held) == positive, (name, w["bound"], ran["runs"])
    return held


def has_run(w, step):
    """`the node run n4 has the operation outcome o2`, `the node run n6 has the cost c1`, `the node run n2 has the agent
    model a3`: each run of its node, an agent model's, an agent effort's and a plugin agent's the one its node run keeps
    and its agent was run with; an agent
    tool's among the allowed tools its agent was run with, an agent prompt's the prompt it was given (r26, r27)."""
    of = kind(w, step, step.names[-1])
    held = [r for r in w["ran"].get("runs") or [] if r.get("node") == w["bound"][step.names[0]]]
    if of in ("agent tool", "agent prompt"):
        field, want = ("tools", "prompt")[of == "agent prompt"], w["bound"][step.names[-1]]
        got = [a[field] for a in w["asked"] if a["agent"] == w["bound"][step.names[0]]]
        assert held and got and all(want in g if field == "tools" else g == want for g in got), (step.text, want, got)
        return
    field = {"cost": "cost", **RAN_WITH}.get(of, "outcome")
    want = float(w["bound"][step.names[-1]]) if field == "cost" else w["bound"][step.names[-1]]
    assert held and all(r.get(field) == want for r in held), (step.text, w["bound"], w["ran"])
    if of in RAN_WITH:
        assert all((r.get("content") or {}).get(field) == want for r in held), (step.text, held)


def denied(w, run, call):
    """`the node run n2 denies the tool call t1`: the agent of the node run made the shell call bound to t1 in the
    environment its node run gave it, and the call failed and wrote no file (r28)."""
    want = w["bound"][call]
    got = [c for a in w["asked"] if a["agent"] == w["bound"][run] for c in a.get("calls", []) if c["call"] == want]
    assert got and all(c["exit"] != 0 and not c["wrote"] for c in got), (want, w["asked"])

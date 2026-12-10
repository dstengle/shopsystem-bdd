"""What the graph runner's scenarios (graph-runner r1-r10, i1295) and the specification service's run of a graph
(graphs r60-r62) share, not a handler module itself, so the glob does not load it: the handler modules load it by path
as `shop_graph_runner_world`.

The graph runner is today's runtime of a program (spec_program_runtime*, embedded by spec_program_source): a graph is
a program as data, its graph nodes operations of the notes service, run as `python3 <program> --inputs <json>` in the
scenario's repository, its final state or its refusal read back (`run`). A graph node's script command is a stand-in
(`NODE`) whose words are the outcome and the reason it gives back; a plugin agent's is a stand-in `claude` on the
run's PATH giving back each agent's outcome and cost (`CLAUDE`); the read binding of a note and of a notebook a
stand-in (`READS`) returning the notes a scenario gives it and the notebooks they are of. A node run the graph has is
the run of an agent node of a chain before the graph's last node (`chain`), each node run, outcome and cost a Then
names bound to its own. The Givens are kept as kinds and facts (`world`)."""
import json
import os
import re
import subprocess
import sys

import spec_program_source

PROGRAM, NODE, READS, BIN = "program.py", "node.py", "reads.py", "bin"
EARLIER = ["notes.add", "notes.file", "notes.label", "notes.list", "notes.tag", "notes.link", "notes.sort"]
OUTCOMES = ["done", "added", "filed", "labelled", "listed", "tagged", "linked"]
COSTS = [0.01, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64]
UNRUN = "notes.unrun"
HAS = re.compile(r"^the node run (\w+) has the (operation outcome|cost) (\w+)$")
STAND_IN = """import json, sys
words = sys.argv[1:]
said, given = words[:words.index("--json")], words[words.index("--json") + 1:]
print(json.dumps({"outcome": said[0] if said else "done", "errors": [{"reason": r} for r in said[1:2]],
                  "content": given}))
"""
CLAUDE = """#!%s
import json, sys
said = json.loads(%r)[sys.argv[sys.argv.index("--agent") + 1]]
print(json.dumps({"result": json.dumps({"outcome": said[0]}), "total_cost_usd": said[1]}))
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
    """A Given kept: `a graph node g1` as a kind, `the graph g1 has the node run n1` as a fact, the given data of an
    instance (`the precondition `p1` holds "..."`) as its text under `data`."""
    w = world(step)
    if step.template == "GivenK":
        w["kinds"][step.names[0]] = step.kind
        return
    if step.template == "GivenCode":     # given data: `the read object `r1` holds "note-1, ..."`
        w.setdefault("data", {})[step.names[0].strip("`")] = step.quoted[0].strip('"')
        return
    if step.template == "GivenCodeText":     # a table of given data: `the fan-out `f1` holds:` (r16, r17)
        rows = [list(getattr(r, "cells", r)) for r in step.datatable or []]
        rows = [[getattr(c, "value", c) for c in r] for r in rows]
        w.setdefault("data", {})[step.names[0].strip("`")] = [dict(zip(rows[0], r)) for r in rows[1:]]
        return
    subject = None if (step.subject or "").startswith("no ") else step.names[0]
    w["facts"].append((subject, step.term, step.names[-1] if len(step.names) > 1 else None,
                       step.template == "GivenDoes"))


def script(operation, *said, parameters=None):
    """A graph node whose script command is the stand-in giving back the outcome and reason `said`."""
    node = {"operation": operation, "invokes": {"script command": " ".join((NODE,) + said)}}
    return {**node, "parameters": parameters} if parameters else node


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
    """The chain's agent nodes and the transitions between them, each taken on its node's outcome, to `last`."""
    ops = [op for op, _, _ in ran] + [last]
    transitions = [{"requirement": "notebook#r%d" % (i + 1), "leaves": op, "reaches": ops[i + 1], "exit": None,
                    "outcome": outcome, "reason": None, "fan-outs": [], "forwards": []}
                   for i, (op, outcome, _) in enumerate(ran)]
    return [{"operation": op, "invokes": {"plugin agent": op}} for op, _, _ in ran], transitions


def exit_of(operation):
    return {"requirement": "notebook#r9", "leaves": operation, "reaches": None, "exit": "done", "outcome": "done",
            "reason": None}


def run(step, program, inputs=None, notes=()):
    """The program written by spec_program_source and run as `python3 <program> --inputs <json>`, with its stand-ins;
    its final state or its refusal kept as the world's `ran`."""
    w, repo = world(step), step.repo
    (repo / NODE).write_text(STAND_IN)
    held = {"note": list(notes), "notebook": [{"id": b} for b in sorted({b for n in notes for b in n.get("of", [])})]}
    (repo / READS).write_text("import json, sys\nprint(json.dumps({'outcome': 'returned', 'errors': [], "
                              "'content': %r[sys.argv[1]]}))\n" % held)
    stand_in = repo / BIN / "claude"
    stand_in.parent.mkdir(exist_ok=True)
    stand_in.write_text(CLAUDE % (sys.executable, json.dumps(w.get("agents", {}))))
    stand_in.chmod(0o755)
    path = repo / PROGRAM
    path.write_text(spec_program_source.source(repo, program))
    env = {**os.environ, "PATH": os.pathsep.join([str(repo / BIN), os.environ.get("PATH", "")])}
    ran = subprocess.run([sys.executable, str(path), "--inputs", json.dumps(inputs or {})], capture_output=True,
                         text=True, cwd=repo, timeout=120, env=env)
    try:
        w["ran"] = json.loads(ran.stdout)
    except ValueError:
        w["ran"] = {"outcome": None, "stdout": ran.stdout, "stderr": ran.stderr}
    return w["ran"]


def kind(w, step, name):
    """The kind of the thing `name`: a Given's, else the step's noun phrase's (`the cost c1`)."""
    np = next((n for n in step.nps if n.endswith(" " + name)), "")
    return w["kinds"].get(name) or np[len("the "):-len(name) - 1]


def named(w, step, name):
    """Whether the refusal names `name`'s value: a node run among its node runs, an operation outcome among its names
    or its node runs' outcomes, a cost among its node runs' costs, anything else among its names."""
    ran, of, value = w["ran"], kind(w, step, name), w["bound"][name]
    said, held = [n for e in ran.get("errors", []) for n in e.get("names", [])], ran.get("runs") or []
    if of == "node run":
        return any(r.get("node") == value for r in held)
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
    """`the node run n4 has the operation outcome o2`, `the node run n6 has the cost c1`: each run of its node."""
    field = "cost" if kind(w, step, step.names[-1]) == "cost" else "outcome"
    want = float(w["bound"][step.names[-1]]) if field == "cost" else w["bound"][step.names[-1]]
    held = [r for r in w["ran"].get("runs") or [] if r.get("node") == w["bound"][step.names[0]]]
    assert held and all(r.get(field) == want for r in held), (step.text, w["bound"], w["ran"])

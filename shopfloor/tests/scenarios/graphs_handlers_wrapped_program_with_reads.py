"""features/graphs.feature's reads of a program run with a shared referent (graphs r62, r63, r64, i1284): a program, as
spec_program_source writes it, whose entry's transition binds a batch, the shared referent, and fans out over the
objects its first read binding returns to a graph node, run as `python3 <program> --inputs {"batch": <id>}`.

Each read binding the program holds is `[reads.<kind>]` (`task`, then `note`, `tag`), its command a stand-in program
named in the CLI adapter contract's `[programs]` (`read_<kind>.py`), which keeps the words it is run with in
`read_<kind>.log` and replies with the read objects the Givens name: the reply the given block holds, at the given
block's reply path (`batch.tasks`), else each read object its reply path holds (one when the Givens name none), each
with a `status` unless the read object does not have the model attribute the binding supplies (`<kind>.status`). A
read binding the program does not hold has its stand-in written and no `[reads]` entry. The graph node the fan-out
reaches keeps the read object each node run takes, so the Thens read what the read returned off the node runs the
program's final state keeps. A handler takes a step only in a scenario of the graphs capability that runs a program or
reads a read binding with a shared referent (`mine`); this module loads after graphs_handlers_wrapped_program_untaken,
so its handlers are tried first."""
import json
import subprocess
import sys

import spec_program_source
from plumbing import layout
from vocab import handler

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
R = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped.py"))]
PROGRAM, NODE = "program.py", "node.py"
ENTRY, FANNED = "notes.add", "notes.label"
KINDS, REFERENT, BATCH = ["task", "note", "tag"], "batch-303", "batch"
LACKING = "read object without a model attribute the read binding supplies"
STANDIN = """import json, sys
with open(%r, "a") as f:
    f.write(json.dumps(sys.argv[1:]) + "\\n")
print(json.dumps({"outcome": "returned", "errors": [], "content": json.loads(%r)}))
"""


def mine(step):
    return G.mine(step) and any(" with the shared referent " in s.name and (
        s.name.startswith("the person runs the program") or s.name.startswith("the program runtime reads"))
        for s in R.steps(step))


@W.local("GivenCodeText")
def given_binding(step):
    """`the read binding `r1` holds:` its command, reply path and the reply its command gives, as JSON."""
    if not mine(step) or step.kind != "read binding":
        return False
    G.world(step).setdefault("given", {})[step.names[0].strip("`")] = json.loads(step.docstring)
    return None


@W.local("GivenCode")
def given_referent(step):
    """`the shared referent `s1` holds "batch-303"`: the id the run's request names."""
    if not mine(step) or step.kind != "shared referent":
        return False
    G.world(step).setdefault("ids", {})[step.names[0].strip("`")] = step.quoted[0].strip('"')
    return None


def bindings(w):
    """[(name, kind)] of each read binding the Givens name, in order, its kind `task`, `note`, `tag` in turn."""
    names = [n for n, k in w["kinds"].items() if k == "read binding"]
    return list(zip(names, KINDS))


def held(w):
    """The read bindings the program holds: each, unless the Givens say the program does not hold it."""
    left = {o for _, o in R.facts(w, "holds", "read binding", False)}
    return [n for n, _ in bindings(w) if n not in left]


def objects(w, name, kind):
    """(reply content, reply path) of the read binding `name`, each read object the Givens name bound to its own."""
    bound, given = w["bound"], w.get("given", {}).get(name)
    paths = [p for b, p in R.facts(w, "has", "reply path") if b == name]
    inside = [o for p, o in R.facts(w, "holds", "read object") if p in paths]
    outside = [o for p, o in R.facts(w, "holds", "read object", False) if p in paths]
    if given:
        path = given["reply path"]
        parent = given["reply"]
        for key in path.split(".")[:-1]:
            parent = parent[key]
        found = parent[path.split(".")[-1]]
        bound.update({o: x for o, x in zip(inside, found)})
        bound.update({o: parent for o in outside})
        return given["reply"], path
    supplied = [m for b, m in R.facts(w, "supply", "model attribute") if b == name]
    bound.update({m: "%s.status" % kind for m in supplied})
    lacks = {o for o, m in R.facts(w, "has", "model attribute", False) if m in supplied}
    found = []
    for k, o in enumerate(inside or [None], 1):
        x = {"id": "%s-%d" % (kind, k)}
        if o not in lacks:
            x["status"] = "open"
        found.append(x)
        if o is not None:
            bound[o] = x
    return found, None


def program(step, w):
    """The program as data, each read binding's stand-in written and named in the CLI adapter contract."""
    lay, bound, programs, reads = layout.located(step.repo), w["bound"], {}, {}
    for name, kind in bindings(w):
        content, path = objects(w, name, kind)
        command = w.get("given", {}).get(name, {}).get("command") or "read-%s" % kind
        (step.repo / ("read_%s.py" % kind)).write_text(STANDIN % (str(step.repo / ("read_%s.log" % kind)),
                                                                  json.dumps(content)))
        programs[command.split()[0]] = "read_%s.py" % kind
        bound[name] = "reads.%s" % kind
        if name in held(w):
            reads[kind] = {"operation": "batches.status", "command": command, "reply path": path,
                           "supplies": ["%s.status" % kind] if R.facts(w, "supply", "model attribute") else []}
    lay.adapter_contracts.mkdir(parents=True, exist_ok=True)
    (lay.adapter_contracts / "cli.toml").write_text("[programs]\n" + "".join('"%s" = "%s"\n' % p
                                                                            for p in programs.items()))
    kind = next(iter(reads))
    fan = {"ref": "x2", "kind": kind, "logic": {"op": "every", "refs": [{"ref": "x2", "kind": kind, "value": None}],
                                                "body": [], "scope": None, "count": None}}
    transitions = [{"requirement": "notebook#r1", "leaves": None, "reaches": FANNED, "exit": None, "outcome": None,
                    "reason": None, "fan-outs": [fan], "forwards": [], "names": [],
                    "binds": [{"ref": "x1", "kind": BATCH}]},
                   {"requirement": "notebook#r9", "leaves": FANNED, "reaches": None, "exit": "done",
                    "outcome": "done", "reason": None}]
    nodes = [{"operation": ENTRY, "invokes": None},
             {"operation": FANNED, "invokes": {"script command": NODE},
              "parameters": [{"name": kind, "positional": 1, "option": None, "flag": False, "kind": kind}]}]
    return {"entry": ENTRY, "nodes": nodes, "transitions": transitions, "reads": reads, "relations": {}}


@W.local("WhenRequests")
def runs(step):
    """The program run, its request naming the batch the shared referent holds."""
    if not mine(step):
        return False
    w = G.world(step)
    ids = w.get("ids", {})
    w["bound"].update({n: ids.get(n, REFERENT) for n, k in w["kinds"].items() if k == "shared referent"})
    (step.repo / NODE).write_text("import json\nprint(json.dumps({'outcome': 'done', 'errors': []}))\n")
    path = step.repo / PROGRAM
    path.write_text(spec_program_source.source(step.repo, program(step, w)))
    referent = next((ids[n] for n in ids), REFERENT)
    ran = subprocess.run([sys.executable, str(path), "--inputs", json.dumps({BATCH: referent})],
                         capture_output=True, text=True, cwd=step.repo, timeout=120)
    try:
        w["ran"] = json.loads(ran.stdout)
    except ValueError:
        w["ran"] = {"outcome": None, "stdout": ran.stdout, "stderr": ran.stderr}
    return None


def words(step, name):
    """The words each run of the read binding `name`'s command was given, from its stand-in's log."""
    log = step.repo / ("read_%s.log" % G.world(step)["bound"][name].split(".", 1)[1])
    return [json.loads(x) for x in log.read_text().splitlines()] if log.is_file() else []


def taken(w):
    return [(r.get("takes") or {}).get("object") for r in w["ran"].get("runs") or []]


@W.local("ThenDoes")
def run_then(step):
    """It reads the read binding r1 with the shared referent s1; refuses this request; names r1, r3 or m1."""
    if not mine(step):
        return False
    w = G.world(step)
    ran = w["ran"]
    if step.term == "read":
        said, referent = words(step, step.names[0]), w["bound"][step.names[1]]
        assert said and all(referent in x for x in said), (referent, said, ran)
    elif step.term == "refuse":
        assert ran.get("outcome") == "refused", ran
        assert [e.get("reason") for e in ran.get("errors", [])] == [LACKING], ran
    elif step.term == "name":
        names = [n for e in ran.get("errors", []) for n in e.get("names", [])]
        want = w["bound"][step.names[-1]]
        assert (want.get("id") if isinstance(want, dict) else want) in names, (want, ran)
    else:
        return False
    return None


@W.local("ThenDoesNot")
def run_then_not(step):
    """It does not read the read binding r3 with the shared referent s1: its command never ran."""
    if not mine(step) or step.term != "read":
        return False
    assert words(step, step.names[0]) == [], words(step, step.names[0])
    return None


@W.local("ThenPrints")
def returns(step):
    """It returns the read object r2: a node run of the fan-out over what the read returned takes it as it is."""
    if not mine(step):
        return False
    w = G.world(step)
    assert w["ran"].get("outcome") != "refused" and w["bound"][step.names[-1]] in taken(w), (w["bound"], w["ran"])
    return None


@W.local("ThenPrintsNot")
def returns_not(step):
    """It does not return the read object r6: no node run takes it, nor any object of its id."""
    if not mine(step):
        return False
    w = G.world(step)
    other = w["bound"][step.names[-1]]
    assert w["ran"].get("outcome") != "refused" and taken(w), w["ran"]
    assert all(x != other and (x or {}).get("id") != other.get("id") for x in taken(w)), (other, taken(w))
    return None


def untaken(step):
    """The keys of the given blocks, the read and its absence, which `features vocab --check` reads: what is left
    when no handler of the graphs scenarios takes the step."""
    raise AssertionError("no handler of the graphs scenarios took the step: %s" % step.text)


for _key in (("GivenCodeText", "read binding"), ("GivenCode", "shared referent"),     # `features vocab --check`
             ("WhenRequests", "program runtime.read"), ("ThenDoesNot", "read")):
    handler(*_key)(untaken)

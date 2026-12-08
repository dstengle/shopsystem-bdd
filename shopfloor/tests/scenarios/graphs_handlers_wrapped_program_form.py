"""features/graphs.feature's graph adapter contract out of its form (graphs r40, i1274): the domain-model fixture
(graphs_handlers' `build`) with a graph adapter contract `graph.toml` beside its `cli.toml` whose one line the Givens
say does not conform to the graph adapter contract form, and `spec compile --json --target langgraph` run on it.

The contract binds the notes service's operations (graphs_handlers_wrapped's `POOL`) to their CLI commands, the
contract line out of its form among them: a binding's command not a TOML value (`BROKEN`), so the contract is not TOML
from that line on. A contract line that holds a read binding the Givens say supplies no model attribute (graphs r45,
i1278) is the read binding of a note with no `supplies` (`UNSUPPLIED`), its table's header the line. The contract line
is bound to the name the refusal gives it, `<the contract's path>:<line>`. A
handler takes a step only in a scenario of the graphs capability that names a contract line (`mine`), and passes on
every other; this module loads after graphs_handlers_wrapped_program, so its handlers are tried first."""
import json
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
R = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped.py"))]
BROKEN = "command = notes file"
UNSUPPLIED = ['[reads.note]', 'operation = "notes.list"', 'command = "notes list"']


def mine(step):
    return G.mine(step) and any("the contract line " in s.name for s in R.steps(step))


@W.local("GivenDoesNot")
def out_of_form(step):
    """`the contract line c1 does not conform to the graph adapter contract form`."""
    if not mine(step) or step.term != "conform":
        return False
    G.world(step).setdefault("broken", []).append(step.names[0])
    return None


@W.local("GivenDoes")
def holds(step):
    """`this graph adapter contract holds the contract line c1`."""
    if not mine(step) or step.term != "holds":
        return False
    G.world(step).setdefault("held", []).append(step.names[-1])
    if len(step.names) > 1:                 # the contract line c1 holds the read binding r1
        G.world(step).setdefault("holding", {})[step.names[0]] = step.names[-1]
    return None


@W.local("GivenDoes")
def unsupplied(step):
    """`the read binding r1 supplies no model attribute`."""
    if not mine(step) or step.term != "supply" or not step.nps[-1].startswith("no "):
        return False
    G.world(step).setdefault("unsupplied", []).append(step.names[0])
    return None


def contract(step, w):
    """graph.toml: a node binding of each operation, the contract line out of its form the one of `notes.file`."""
    lay = layout.located(step.repo)
    path = lay.adapter_contracts / "graph.toml"
    lines = []
    for op in R.POOL:
        lines += ['[nodes."%s"]' % op]
        broken = op == G.REQUESTED and any(c in w.get("held", []) for c in w.get("broken", []))
        lines += [BROKEN if broken else 'command = "notes %s"' % op.split(".")[1]]
        if broken:
            w["bound"].update({c: "%s:%d" % (lay.relative(path), len(lines)) for c in w["broken"]})
    lacking = [c for c in w.get("held", []) if w.get("holding", {}).get(c) in w.get("unsupplied", [])]
    if lacking:
        w["bound"].update({c: "%s:%d" % (lay.relative(path), len(lines) + 1) for c in lacking})
        lines += UNSUPPLIED
    path.write_text("\n".join(lines) + "\n")


@W.local("WhenRuns")
def compiles(step):
    """`spec compile --json --target langgraph`."""
    if not mine(step):
        return False
    w = G.world(step)
    G.build(step)
    contract(step, w)
    step.context["result"] = done = step.run("spec", "compile", "--json", "--target", "langgraph")
    try:
        w["envelope"] = json.loads(done.stdout)
    except ValueError:
        w["envelope"] = {"outcome": None, "stdout": done.stdout, "stderr": done.stderr}
    return None


@W.local("ThenDoes")
def refused(step):
    """The specification service refuses this request, and names the contract line c1."""
    if not mine(step):
        return False
    w = G.world(step)
    envelope = w["envelope"]
    if step.term == "refuse":
        assert envelope["outcome"] == "refused", envelope
    elif step.term == "name":
        names = [n for entry in envelope.get("errors", []) for n in entry["names"]]
        assert w["bound"][step.names[-1]] in names, (w["bound"], envelope)
    else:
        return False
    return None

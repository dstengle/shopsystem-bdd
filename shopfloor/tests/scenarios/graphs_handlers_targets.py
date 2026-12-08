"""features/graphs.feature's compile targets (graphs r15, r18, r19, i1255): `spec compile --json --target <t>` run on
the domain-model fixture (graphs_handlers' `build`), the gherkin target's features and the refusal of a target the
compiler does not have read back.

A compile target this compiler has is bound, in the order the Givens name them, to one the compiler has (`HAD`); one
it does not have to one it lacks (`LACKED`). The When says its target as "with the gherkin target", "with the graph
target" or "with the compile target c1"; a feature the gherkin target generates is bound to the capability that
has it, each to one feature the content names; a second capability the specification holds is the fixture's notebook
capability written again under another name (`SECOND`). Each handler takes a step only in a scenario of the graphs
capability that names a compile target or a feature (`mine`), and passes on every other to graphs_handlers'."""
import json
import re
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
HAD = ["gherkin", "graph"]
LACKED = ["runnable", "statechart"]
SECOND = "jotter"
SAID = re.compile(r" with the (gherkin|graph) target| with the compile target (\w+)")
NAMED = re.compile(r"^the (gherkin|graph) target$|^the `(--[\w-]+)` option$")


def steps(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps


def mine(step):
    return G.mine(step) and any(SAID.search(s.name) for s in steps(step))


def this_compiler(step):
    return step.subject == "this compiler"


@W.local("GivenDoes")
@W.local("GivenDoesNot")
def given_target(step):
    """`this compiler has the compile target c2`, `this compiler does not have the compile target c1`."""
    if not mine(step) or not this_compiler(step):
        return False
    w = G.world(step)
    pool = HAD if step.template == "GivenDoes" else LACKED
    w["bound"][step.names[-1]] = pool[sum(1 for v in w["bound"].values() if v in pool)]
    return None


def second(step):
    """The second capability the specification holds: the notebook capability's file written again as `SECOND`."""
    lay = layout.located(step.repo)
    text = lay.capability(G.CAPABILITY).read_text()
    lay.capability(SECOND).write_text(text.replace("/%s\n" % G.CAPABILITY, "/%s\n" % SECOND, 1))


@W.local("WhenRuns")
def compiles(step):
    """`spec compile --json --target <t>`, with `--Mermaid-format` when the When says the Mermaid format."""
    if not mine(step):
        return False
    w = G.world(step)
    G.build(step)
    caps = [n for n, k in w["kinds"].items() if k == "capability"]
    if len(caps) > 1:
        second(step)
    w["bound"].update(zip(caps, [G.CAPABILITY, SECOND]))
    said = next(SAID.search(s.name) for s in steps(step) if SAID.search(s.name))
    args = ["compile", "--json", "--target", said.group(1) or w["bound"][said.group(2)]]
    if any("the Mermaid format" in s.name for s in steps(step)):
        args.append("--Mermaid-format")
    for name in [n for n, k in w["kinds"].items() if k == "operation"]:     # with the gherkin target and the operation o1
        w["bound"][name] = G.GOVERNED
        args += ["--operation", G.GOVERNED]
    step.context["result"] = done = step.run("spec", *args)
    try:
        w["envelope"] = json.loads(done.stdout)
    except ValueError:
        w["envelope"] = {"outcome": None, "stdout": done.stdout, "stderr": done.stderr}
    return None


@W.local("ThenPrints")
def returns(step):
    if not mine(step):
        return False
    G.graph(step)
    return None


@W.local("ThenDoes")
def target_then(step):
    if not mine(step):
        return False
    w = G.world(step)
    envelope = w["envelope"]
    if step.term == "refuse":
        assert envelope["outcome"] == "refused", envelope
    elif step.term == "name" and step.names and w["kinds"].get(step.names[-1]) in ("compile target", "operation"):
        assert w["bound"][step.names[-1]] in named(envelope), (w["bound"], envelope)
    elif step.term == "name" and not step.names and len(step.nps) == 1 and NAMED.match(step.nps[0]):
        found = NAMED.match(step.nps[0])          # names the gherkin target; the Mermaid format, its option
        assert envelope["outcome"] == "refused" and (found.group(1) or found.group(2)) in named(envelope), envelope
    elif step.term == "generate":       # `spec` generates the feature f1: a feature the content names
        assert envelope["outcome"] == "done" and envelope["content"], envelope
        w["kinds"][step.names[-1]] = "feature"
    elif step.term == "has" and w["kinds"].get(step.names[0]) == "capability":
        lay = layout.located(step.repo)
        feature = lay.feature(w["bound"][step.names[0]])
        path, taken = lay.relative(feature), [v for k, v in w["bound"].items() if w["kinds"].get(k) == "feature"]
        assert path in envelope["content"] and path not in taken, (path, w["bound"], envelope)
        assert feature.read_text().startswith("# generated from "), feature
        w["bound"][step.names[-1]] = path
    else:
        return False
    return None


@W.local("ThenDoesNot")
def target_then_not(step):
    if not mine(step) or step.term != "name":
        return False
    w = G.world(step)
    assert w["bound"][step.names[-1]] not in named(w["envelope"]), (w["bound"], w["envelope"])
    return None


def named(envelope):
    return [n for entry in envelope.get("errors", []) + envelope.get("notices", []) for n in entry["names"]]

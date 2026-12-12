"""features/graphs.feature's graphs behind a port (graphs r22-r26, i1256): a graph declaration written as
the model element `graph <service>.<operation>` in the domain-model fixture's notes module, a requirement it holds by
its group's `graph: <service>.<operation>` line, and `spec compile --json --target graph --operation <op>` run on it.

graphs_handlers keeps the Givens and builds the one line; this module binds each operation the Givens name and no
line binds to one of the notes service's (`POOL`, in order), a graph declaration to its operation's or, when none
has it, to a free one, and makes the line request an operation when the scenario needs a transition and the Givens
name no request. It takes a step only in a scenario of the graphs capability that names a graph declaration or an
entry node (`mine`), and passes on every other to graphs_handlers_targets' and graphs_handlers'."""
import json
import sys

from plumbing import layout, toml_edit

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
POOL = ["notes.add", "notes.file", "notes.archive", "notes.label", "notes.list"]
FENCE = "```model\n"
ROLE, GIVEN = "fixer", {"agent model": "haiku", "agent effort": "max"}     # what the settings give the node's role


def steps(step):
    return sys.modules["vocab"].vocab4.requested.scenario(step.request.node).steps


def mine(step):
    return G.mine(step) and any("graph declaration" in s.name or "entry node" in s.name for s in steps(step))


def facts(w, term, kind=None, positive=True):
    """(subject, object) of each fact of `term`, its object of the kind `kind`."""
    return [(s, o) for s, t, o, pos in w["facts"] if pos == positive and s is not None and t == term
            and (kind is None or w["kinds"].get(o) == kind)]


def free(w):
    taken = set(w["bound"].values())
    return next(op for op in POOL if op not in taken)


def bind(w):
    """Each operation and graph declaration named bound; (declared operations, member requirements' operation)."""
    bound, kinds = w["bound"], w["kinds"]
    for name in [n for n, k in kinds.items() if k == "operation" and n not in bound]:
        bound[name] = free(w)
    for op, decl in facts(w, "has", "graph declaration"):
        bound[decl] = bound[op]
    for name in [n for n, k in kinds.items() if k == "graph declaration" and n not in bound]:
        bound[name] = free(w)
    held = {o for s, o in facts(w, "holds", "graph declaration") if kinds.get(s) == "specification"}
    declared = [bound[d] for _, d in facts(w, "has", "graph declaration")] + [bound[d] for d in sorted(held)]
    members = [bound[d] for d, r in facts(w, "holds", "requirement") if kinds.get(d) == "graph declaration"]
    return list(dict.fromkeys(declared)), members


def requested(step, w):
    """A line that requests an operation, when the scenario says a transition or a graph's requirement and the
    Givens name no request nor a reached outcome: the line has a transition, so a graph that holds none of it is the compile's doing."""
    said = " ".join(s.name for s in steps(step))
    if "requirement" in w["kinds"].values() and not G.said(w, "request") and not G.said(w, "reach") and (
            "graph transition" in said or "hold the requirement" in said):
        w["kinds"]["_requested"] = "operation"
        w["facts"].append((next(n for n, k in w["kinds"].items() if k == "requirement"), "request", "_requested",
                           True))


def write(step, declared, members):
    """Each declaration a `graph <op>` element of the notes module; each member's group a `graph: <op>` line."""
    lay = layout.located(step.repo)
    import spec_modules
    model = next(p for p in spec_modules.files(step.repo) if p.stem == "notes")
    text = model.read_text()
    model.write_text(text.replace(FENCE, FENCE + "".join("graph %s\n" % op for op in declared) + "\n", 1))
    if members:
        path = lay.capability(G.CAPABILITY)
        heading = "### [g1] The line of the scenario\n"
        path.write_text(path.read_text().replace(heading, heading + "".join("graph: %s\n" % op for op in members)))


def reasons(w):
    """Graphs r72: an operation outcome that has a replied reason bound to its operation's refusal, the reason to the
    reason of that refusal (`refused: <reason>`)."""
    bound = w["bound"]
    for o, r in facts(w, "has", "replied reason"):
        refusal = next((x for x in G.OUTCOMES.get(w.get("of", {}).get(o), []) if x.startswith("refused: ")), None)
        if w["kinds"].get(o) == "operation outcome" and refusal:
            bound[o], bound[r] = refusal.split(": ", 1)


def routes(step, w, langgraph=False):
    """Graphs r66-r69: each requirement bound to its id, one the Givens say a declaration does not hold to an id of
    no line; each routing decision named listed by the notes service's route operation, a stand-in program the CLI
    adapter contract binds to `notes.route`, with the requirement it takes. The langgraph target of a scenario that
    says nothing of routing (r73, r74) has a decision taking each member requirement, so that it refuses none."""
    bound, kinds = w["bound"], w["kinds"]
    unheld = {o for s, o in facts(w, "holds", "requirement", positive=False)}
    for k, name in enumerate(sorted(n for n, kind in kinds.items() if kind == "requirement"), 2):
        bound.setdefault(name, "%s#r%d" % (G.CAPABILITY, k if name in unheld else 1))
    decisions = [n for n, kind in kinds.items() if kind == "routing decision"]
    if langgraph and not decisions and not any(t == "take" for _, t, _, _ in w["facts"]):
        decisions = ["_routed"]
        w["facts"] += [("_routed", "take", r, True) for d, r in facts(w, "holds", "requirement")
                       if kinds.get(d) == "graph declaration"]
    if not decisions:
        return
    listed = []
    for name in decisions:
        bound[name] = "route_%s" % name
        listed += [{"decision": bound[name], "line": bound[r], "node": "notes.add", "outcome": "done",
                    "reaches": None} for s, r in facts(w, "take", "requirement") if s == name]
    lay = layout.located(step.repo)
    (lay.folder / "notes_routes.py").write_text("print(%r)\n" % json.dumps({"outcome": "returned", "content": listed}))
    contract = lay.adapter_contracts / "cli.toml"
    text = contract.read_text().replace("[programs]\n", '[programs]\nnotes-routes = "notes_routes.py"\n', 1)
    contract.write_text(text + '\n[operations."notes.route"]\ncommand = "notes-routes"\n')


def nodes(step, entry):
    """The langgraph target's graph adapter contract: each notes operation but the entry bound to a script command, one
    a Given's node binding with an agent role is for to a plugin agent of that role, which the settings file gives the
    agent model or the agent effort the Givens say (r79, r80)."""
    w, lay = G.world(step), layout.located(step.repo)
    agents = [w["bound"][o] for s, o in facts(w, "for", "operation") if any(b == s for b, _ in facts(
        w, "has", "agent role"))]
    (lay.adapter_contracts / "graph.toml").write_text("".join(
        '[nodes."%s"]\n%s' % (op, 'agent = "batch-implementer"\nrole = "%s"\n' % ROLE if op in agents else
                              'command = "notes %s"\n' % op.split(".")[1]) for op in POOL if op != entry))
    given = {key: GIVEN[key] for s, o in facts(w, "has") for key in GIVEN if w["kinds"].get(o) == key}
    if given:
        lay.delivery.parent.mkdir(parents=True, exist_ok=True)
        lay.delivery.write_text("[agents]\n%s = %s\n" % (ROLE, toml_edit.literal(
            {key.split()[1]: value for key, value in given.items()})))


@W.local("WhenRuns")
def compiles(step):
    """`spec compile --json --target graph --operation <op>`, the langgraph target when the When names it, with
    `--Mermaid-format` when it names the Mermaid format."""
    if not mine(step):
        return False
    w = G.world(step)
    requested(step, w)
    G.build(step)
    declared, members = bind(w)
    G.outcomes(w)
    reasons(w)
    write(step, declared, members)
    langgraph = any(s.name.startswith("the person compiles ") and " with the langgraph target" in s.name
                    for s in steps(step))
    routes(step, w, langgraph)
    w["operation"] = w["bound"][step.names[-1]]     # the operation o1, the When's last name
    if langgraph:
        nodes(step, w["operation"])
    target = "langgraph" if langgraph else "graph"
    args = ["compile", "--json", "--target", target, "--operation", w["operation"]]
    if any(s.name.startswith("the person compiles ") and s.name.endswith(" and the Mermaid format")
           for s in steps(step)):      # r78
        args.append("--Mermaid-format")
    step.context["result"] = done = step.run("spec", *args)
    try:
        w["envelope"] = json.loads(done.stdout)
    except ValueError:
        w["envelope"] = {"outcome": None, "stdout": done.stdout, "stderr": done.stderr}
    return None


def entry(step):
    """The graph's entry node: the node of the operation it is compiled for."""
    w, graph = G.world(step), G.graph(step)
    assert graph.get("entry") == w["operation"], (w["operation"], graph)
    return G.node(step, "_entry") if w["bound"].setdefault("_entry", graph["entry"]) else None


def named(w):
    return [n for e in w["envelope"].get("errors", []) + w["envelope"].get("notices", []) for n in e["names"]]


def names(w, name):
    """Whether the compile names `name`: an operation outcome or a replied reason by a name of the gap form
    (`<operation>: <outcome>`, then `: <reason>`, graphs r76), the outcome's operation the one that has it; any other
    thing by its value."""
    kind, value = w["kinds"].get(name), w["bound"][name]
    if kind == "operation outcome":
        gap = "%s: %s" % (w.get("of", {}).get(name), value)
        return any(n == gap or n.startswith(gap + ": ") for n in named(w))
    if kind == "replied reason":
        return any(len(n.split(": ", 2)) == 3 and n.split(": ", 2)[2] == value for n in named(w))
    return value in named(w)


def holds_none(step, kind):
    """`the graph g2 holds no agent model`: the node of the agent role's binding is in the graph, and no node of it
    names an agent model (an agent effort), by its key or by the one the settings file gives the role (r79, r80)."""
    held = G.graph(step)["nodes"]
    assert [n for n in held if n.get("role") == ROLE], held
    assert not [n for n in held if {kind, kind.split()[1]} & set(n) or GIVEN[kind] in n.values()], held


@W.local("ThenDoes")
def wrapped_then(step):
    if not mine(step):
        return False
    w = G.world(step)
    none = next((k for k in GIVEN if step.term == "holds" and step.text.endswith(" holds no %s" % k)), None)
    if none:
        holds_none(step, none)
        return None
    subject = step.names[0] if step.names else None
    if step.subject.startswith("the entry node"):       # the entry node e1 holds the operation outcome o2
        entry(step)
        w["bound"][subject], w["kinds"][subject] = w["operation"], "graph node"
        return False
    if step.term == "has" and "the entry node" in step.text:      # the graph g2 has the entry node e1
        assert w["bound"].get(step.names[-1], w["operation"]) == entry(step)["operation"]
        w["bound"][step.names[-1]] = w["operation"]
        return None
    if step.term == "request":      # the requirement r1 requests the operation o3: the operation its line requests
        said = G.said(w, "request")
        assert said and w.get("line"), (w["facts"], w.get("line"))
        w["bound"][step.names[-1]], w["kinds"][step.names[-1]] = w["bound"][said[0]], "operation"
        return None
    if step.term == "refuse":
        assert w["envelope"]["outcome"] == "refused", w["envelope"]
        return None
    if step.term == "name":
        assert names(w, step.names[-1]), (w["bound"], w["envelope"])
        return None
    return False


@W.local("ThenDoesNot")
def wrapped_then_not(step):
    if not mine(step):
        return False
    w = G.world(step)
    if step.term == "name":
        assert not names(w, step.names[-1]), (w["bound"], w["envelope"])
        return None
    if step.term == "holds" and w["kinds"].get(step.names[-1]) == "requirement":    # the graph g2 does not hold r1
        ident = "%s#r1" % G.CAPABILITY
        assert w.get("line") and not [t for t in G.graph(step)["transitions"] if t["requirement"] == ident], (
            w.get("line"), G.graph(step))
        return None
    return False


def untaken(step):
    """The key of `the requirement r1 requests the operation o3`, which `features vocab --check` reads: what is left
    when `wrapped_then` takes no step."""
    raise AssertionError("no handler of the graphs scenarios took the step: %s" % step.text)


sys.modules["vocab"].handler("ThenDoes", "request")(untaken)     # `features vocab --check`

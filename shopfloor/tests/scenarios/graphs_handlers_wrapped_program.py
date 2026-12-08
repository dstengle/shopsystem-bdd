"""features/graphs.feature's programs (graphs r27-r35, i1244; r39, i1273): the graph declaration graphs_handlers_wrapped writes, a
graph adapter contract `graph.toml` beside the fixture's `cli.toml`, and `spec compile --json --target langgraph
--operation <op>` run on it.

The contract binds every operation of the notes service (graphs_handlers_wrapped's `POOL`) to its CLI command, but an
operation the Givens say has no node binding; an operation that has a node binding the Givens name is bound to what
that binding invokes, a script command its CLI command and a plugin agent `AGENT`, the plugin agent too where
the binding grants a permission mode or an allowed tool (`GRANTS`, r48, r49, i1283). Its read binding of a note, by
`notes.list`, supplies every model attribute of a note (`ATTRIBUTES`) but one no read binding supplies. A model
attribute the precondition refers to is the status of a note, the precondition then written `a note is \\`draft\\``
(`STATUS`). The logical form of a precondition is the While box `spec parse --form` prints of the line. A handler takes
a step only in a scenario of the graphs capability that names the langgraph target (`mine`), and passes on every
other, and every step it does not read, to graphs_handlers_wrapped's."""
import json
import re
import sys

from plumbing import layout

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
R = sys.modules[next(n for n, m in list(sys.modules.items()) if n.startswith("shop_handlers_")
                     and getattr(m, "__file__", "").endswith("graphs_handlers_wrapped.py"))]
AGENT = "batch-implementer"
GRANTS = {"permission mode": "dontAsk", "allowed tool": "Bash(python3:*)"}   # r48, r49
ATTRIBUTES = ["note.status", "note.priority", "note.text", "note.carries"]
NONE = re.compile(r"the operation (\w+) has no node binding$")
STATUS = ("note.status", "a note is `draft`")
TAKER, UNTAKER = "notes.archive", "notes.add"     # notes.archive(note) takes a note; notes.add(text, ...) does not


def mine(step):
    return G.mine(step) and any(" with the langgraph target" in s.name for s in R.steps(step))


def kind_of(w, name):
    return w["kinds"].get(name)


def contract(step, w):
    """graph.toml: each operation's node binding and the read binding of a note."""
    bound, kinds = w["bound"], w["kinds"]
    unbound = {bound[m.group(1)] for m in (NONE.match(s.name) for s in R.steps(step)) if m}
    invoked = {s: o for s, t, o, pos in w["facts"] if pos and t == "invoke" and kinds.get(s) == "node binding"}
    nodes = {op: 'command = "notes %s"' % op.split(".")[1] for op in R.POOL if op not in unbound}
    for op, binding in R.facts(w, "has", "node binding"):
        target = invoked.get(binding)
        if kinds.get(target) == "plugin agent":
            bound[target] = AGENT
            nodes[bound[op]] = 'agent = "%s"' % AGENT
        elif target is not None:
            bound[target] = "notes %s" % bound[op].split(".")[1]
            nodes[bound[op]] = 'command = "%s"' % bound[target]
    for op, binding in R.facts(w, "has", "node binding"):
        granted = {k: [bound.setdefault(o, GRANTS[k]) for s, o in R.facts(w, "grant", k) if s == binding]
                   for k in GRANTS}
        if any(granted.values()):         # a node binding that grants a permission mode or an allowed tool
            nodes[bound[op]] = 'agent = "%s"' % AGENT + "".join(
                '\npermission_mode = "%s"' % m for m in granted["permission mode"][:1]) + (
                "\nallowed_tools = %s" % json.dumps(granted["allowed tool"]) if granted["allowed tool"] else "")
    unread = {bound[o] for s, t, o, pos in w["facts"] if s is None and t == "supply" and o in bound}
    supplies = [a for a in ATTRIBUTES if a not in unread]
    text = "".join('[nodes."%s"]\n%s\n' % (op, said) for op, said in nodes.items())
    text += '[reads.note]\noperation = "notes.list"\ncommand = "notes list"\nsupplies = %s\n' % json.dumps(supplies)
    (layout.located(step.repo).adapter_contracts / "graph.toml").write_text(text)


def attribute(step, w):
    """A model attribute the precondition refers to: the status of a note, the line's While clause saying it."""
    named = [n for n, k in w["kinds"].items() if k == "model attribute"]
    if not named or not w.get("line"):
        return
    w["bound"].update({n: STATUS[0] for n in named})
    path = layout.located(step.repo).capability(G.CAPABILITY)
    w["line"] = w["line"].replace(G.PRECONDITION, STATUS[1])
    path.write_text(path.read_text().replace(G.PRECONDITION, STATUS[1]))


def takes(w):
    """The operation of a graph declaration bound to one that takes a note, the shared referent of a line whose While
    clause and trigger both name the note (graphs_handlers' `line`), or to one that does not where the Givens say it
    does not take the shared referent; the requirement bound to its id and the shared referent to its kind."""
    bound, kinds = w["bound"], w["kinds"]
    untaken = {s for s, o in R.facts(w, "take", "shared referent", positive=False)}
    for op, _ in R.facts(w, "has", "graph declaration"):
        bound.setdefault(op, UNTAKER if op in untaken else TAKER)
    bound.update({n: "%s#r1" % G.CAPABILITY for n, k in kinds.items() if k == "requirement"})
    bound.update({n: "note" for n, k in kinds.items() if k == "shared referent"})


@W.local("WhenRuns")
def compiles(step):
    """`spec compile --json --target langgraph --operation <op>`."""
    if not mine(step):
        return False
    w = G.world(step)
    R.requested(step, w)
    G.build(step)
    takes(w)
    declared, members = R.bind(w)
    G.outcomes(w)
    R.write(step, declared, members)
    attribute(step, w)
    contract(step, w)
    w["operation"] = w["bound"][step.names[-1]]
    step.context["result"] = done = step.run("spec", "compile", "--json", "--target", "langgraph", "--operation",
                                             w["operation"])
    try:
        w["envelope"] = json.loads(done.stdout)
    except ValueError:
        w["envelope"] = {"outcome": None, "stdout": done.stdout, "stderr": done.stderr}
    return None


@W.local("ThenPrints")
def returns(step):
    """The specification service returns the program p1: a LangGraph program, its source a state graph."""
    if not mine(step):
        return False
    program = G.graph(step)
    assert "StateGraph" in program["source"] and program["entry"] == G.world(step)["operation"], program
    compile(program["source"], "program", "exec")
    return None


def while_box(step, w):
    """The While box `spec parse --form` prints of the line, as the box's lines from its `while`."""
    done = step.run("spec", "parse", "--form", "--json", w["line"])
    lines = json.loads(done.stdout)["content"].splitlines()
    start = next(k for k, x in enumerate(lines) if x.strip().startswith("while"))
    pad = len(lines[start]) - len(lines[start].lstrip())
    out = [lines[start]]
    for x in lines[start + 1:]:
        if len(x) - len(x.lstrip()) <= pad:
            break
        out.append(x)
    return "\n".join(x[pad:] for x in out)


def shared(step, w):
    """(name, kind) of each referent of the While box `spec parse --form` prints of the line that its trigger (the
    `when` or `if` part) names too, in the box's order."""
    lines = json.loads(step.run("spec", "parse", "--form", "--json", w["line"]).stdout)["content"].splitlines()
    head = next(x for x in lines if x.strip().startswith("while"))
    start = next(k for k, x in enumerate(lines) if x.strip() in ("when", "if"))
    pad = len(lines[start]) - len(lines[start].lstrip())
    said = set()
    for x in lines[start + 1:]:
        if len(x) - len(x.lstrip()) <= pad:
            break
        said |= set(re.findall(r"\bx\d+\b", x))
    return [(n, k) for n, k in re.findall(r"(x\d+): ([^,\]]+)", head) if n in said]


@W.local("ThenDoes")
def program_then(step):
    if not mine(step):
        return False
    w = G.world(step)
    subject, obj = (step.names + [None, None])[:2]
    if step.term == "holds" and kind_of(w, subject) == "program":      # the program p1 holds the graph node g2
        G.thing(step, obj)
    elif step.term == "invoke":          # the graph node g2 invokes the script command s2 / the plugin agent p1
        key = kind_of(w, obj)
        found = [n for n in G.graph(step)["nodes"] if (n.get("invokes") or {}).get(key) == w["bound"][obj]]
        assert found, (key, w["bound"], G.graph(step)["nodes"])
        w["bound"][subject], w["kinds"][subject] = found[0]["operation"], "graph node"
    elif step.term == "has" and kind_of(w, subject) == "precondition":     # the precondition p1 has the form l1
        w["bound"][obj], w["kinds"][obj] = while_box(step, w), "logical form"
    elif step.term == "bind":            # the graph transition g2 binds the shared referent s2
        found, expected = G.transition(step, subject).get("binds"), shared(step, w)
        assert expected and [(b["ref"], b["kind"]) for b in found or []] == expected, (found, expected)
        w["bound"][obj], w["kinds"][obj] = expected[0], "shared referent"
    elif step.term == "evaluate":        # the graph transition g2 evaluates the logical form l1
        found = G.transition(step, subject)
        assert (found.get("condition") or {}).get("form") == w["bound"][obj], (found, w["bound"][obj])
        assert found["condition"]["logic"]["op"] == "while", found
    else:
        return False
    return None


def untaken(step):
    """The keys of `the graph node g2 invokes the script command s2` and `the graph transition g2 evaluates the logical
    form l1` and `the graph transition g2 binds the shared referent s2`, which `features vocab --check` reads: what is left when `program_then` takes no step."""
    raise AssertionError("no handler of the graphs scenarios took the step: %s" % step.text)


sys.modules["vocab"].handler("ThenDoes", "invoke")(untaken)       # `features vocab --check`
sys.modules["vocab"].handler("ThenDoes", "evaluate")(untaken)
sys.modules["vocab"].handler("ThenDoes", "bind")(untaken)

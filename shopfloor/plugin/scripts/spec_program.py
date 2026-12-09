"""`spec compile --target langgraph` (graphs r27-r35, i1244): the program of a graph declaration, the runnable form of
the graph spec_graph compiles for its operation, written as a LangGraph state graph by spec_program_source.

The program (`program`) holds spec_graph's nodes and transitions of the declaration's member lines (r27-r30), each
node but the entry with what runs it and each transition with the logical form of its line's While clause. What runs
a node, and how the program reads the objects a While clause names, is the graph adapter contract's,
`graph.toml` beside the CLI adapter's `cli.toml` (`contract`):

    [nodes."batches.resume"]
    command = "work batch resume"          # a script command, as cli.toml binds the operation
    [nodes."implementers.build"]
    agent = "batch-implementer"            # a plugin agent, run headless as claude -p
    permission_mode = "dontAsk"            # what the agent's claude -p runs with (r48, r49), both optional
    allowed_tools = ["Bash(python3:*)"]
    [reads.task]
    operation = "batches.monitor"          # the declared operation that returns the object in its model form
    command = "work batch monitor"
    supplies = ["task.status", "task.of"]
    reply_path = "batch.tasks"             # where in the reply's content its read objects are, optional

A node binding's script command runs that command (r31), its plugin agent runs that agent (r32), with the permission
mode and the allowed tools the binding grants, the node's `grants` (r48, r49, i1283); a node of an
operation with no node binding is refused, naming every operation a member line that requests it requests (r33). A
transition's condition is its line's While clause read from the line's logical form (the form `spec parse --form`
prints, never its text): its `form` as printed, its `logic` the form's box as data the program evaluates over the
objects its read bindings return, and its `reads`, the model attributes the box refers to (an attribute's value
`<object>.<attribute>`, a relation `<object>.<phrase>`, a relation row `<object>.<word>`) (r34); a model attribute no
read binding supplies is refused, naming it (r35), and a referent of a kind no read binding returns, naming the kind
(`unreturned`, the LangGraph adapter's decision 0007). A contract with a line out of that form (not UTF-8, not TOML, a node
binding with no command nor agent, or granting a permission mode or allowed tools with no agent or out of
their form, a read binding without its operation, its command or its supplies' list, or whose
list supplies no model attribute (r45), or whose reply path is no text) is refused before anything else, naming that line as `<the contract's
path>:<line>` (r40, i1274). A member line's shared referent (r39) the program binds to the thing the run's request
names, so an operation that does not take its kind is refused, naming the requirement and the shared referent's kind
(`untaken`, r63). A transition's fan-out and forwarded referents (r52, r53), and each node's parameters, are
spec_program_flow's; a transition's node reply and an agent node's prompt (r55, r56) spec_program_prompt's."""
import dataclasses
import re
import tomllib

import adapter_cli
import spec_graph
import spec_program_flow
import spec_program_prompt
from plumbing import layout
from plumbing.shop_refused import Refused
from spec_graph_taken import UNTAKEN, binds, takes, untaken  # noqa: F401 (graphs r63)
from spec_graph_taken import items as _items
from spec_lf_core import Atom, Box, Ref

CONTRACT = "graph.toml"
UNBOUND = "operation with no node binding"
UNREAD = "model attribute with no read binding"
UNRETURNED = "referent of a kind no read binding returns"
MALFORMED = "contract line not in the graph adapter contract form"


def contract(root):
    """The graph adapter contract of the context `root`: {nodes, reads}, each empty when it has no contract; refused
    naming its line, `<path>:<n>`, when a line of it is out of the graph adapter contract form (`form`)."""
    lay = layout.located(root)
    path = lay.adapter_contracts / CONTRACT
    if not path.is_file():
        return {"nodes": {}, "reads": {}}
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        malformed(lay, path, raw[:e.start].count(b"\n") + 1, "not UTF-8")
    try:
        held = tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        said = re.search(r"at line (\d+)", str(e))
        malformed(lay, path, int(said.group(1)) if said else max(text.count("\n"), 1), str(e))
    for where, line in form(held, text.splitlines()):
        malformed(lay, path, line, where)
    return {"nodes": held.get("nodes", {}), "reads": held.get("reads", {})}


def malformed(lay, path, line, why):
    name = "%s:%d" % (lay.relative(path), line)
    raise Refused("%s: %s (%s)" % (MALFORMED, name, why), reason=MALFORMED, names=[name])


def form(held, lines):
    """(what is out of form, its line) of each binding out of the graph adapter contract form: `nodes` a table of an
    operation's `command` or `agent`, `reads` one of an object's `operation`, `command` and `supplies`, a list of one model attribute or more (r45)."""
    def text(v):
        return isinstance(v, str) and v.strip() != ""
    for part in ("nodes", "reads"):
        table = held.get(part, {})
        if not isinstance(table, dict):
            yield part, at(lines, part)
            continue
        for key, b in table.items():
            ok = isinstance(b, dict) and (
                (text(b.get("command")) or text(b.get("agent"))) and granting(b, text) if part == "nodes" else
                text(b.get("operation")) and text(b.get("command")) and isinstance(b.get("supplies"), list)
                and b["supplies"] != [] and all(text(x) for x in b["supplies"])
                and (b.get("reply_path") is None or text(b["reply_path"])))
            if not ok:
                yield "%s.%s" % (part, key), at(lines, part, key)


def reading(reads):
    """The program's read bindings: each one's operation, command, supplies and reply path (the LangGraph adapter's
    r9), where in its command's reply its read objects are, None for the whole reply."""
    return {kind: {"operation": r.get("operation"), "command": r.get("command"), "supplies": r.get("supplies", []),
                   "reply path": r.get("reply_path")} for kind, r in reads.items()}


def taking(reads, model, cli):
    """Each read binding with the parameters of its operation, as the CLI adapter contract `cli` spells them (the
    LangGraph adapter's r11, r12, i1334): its command is given the things of the kinds they name, and no other."""
    return {kind: {**r, "parameters": spec_program_flow.parameters(model, cli, r.get("operation"))}
            for kind, r in reads.items()}


def granting(binding, text):
    """Whether a node binding's grants are in form (r48, r49): none, or a plugin agent's `permission_mode` text and
    `allowed_tools` a list of text."""
    mode, tools = binding.get("permission_mode"), binding.get("allowed_tools")
    if mode is None and tools is None:
        return True
    return text(binding.get("agent")) and (mode is None or text(mode)) and (
        tools is None or isinstance(tools, list) and all(text(x) for x in tools))


def grants(binding):
    """What a node binding grants the plugin agent it runs: {"permission mode": <mode>, "allowed tools": [<tool>]},
    each only where the binding names it, else None."""
    binding = binding or {}
    out = {k: binding[key] for k, key in (("permission mode", "permission_mode"), ("allowed tools", "allowed_tools"))
           if binding.get(key)}
    return out or None


def at(lines, part, key=None):
    """The line (from 1) of a binding's table header `[<part>."<key>"]` (of `[<part>]` with no key), else of the first
    line that says its key."""
    heads = {part} if key is None else {"%s.%s" % (part, k) for k in (key, '"%s"' % key, "'%s'" % key)}
    for k, x in enumerate(lines, 1):
        if x.split("#")[0].strip().strip("[]").replace(" ", "") in heads and x.lstrip().startswith("["):
            return k
    return next((k for k, x in enumerate(lines, 1) if (key or part) in x), 1)


def invokes(binding):
    """What a node binding runs: {"script command": <command>} or {"plugin agent": <agent>}, else None."""
    binding = binding or {}
    if binding.get("command"):
        return {"script command": binding["command"]}
    if binding.get("agent"):
        return {"plugin agent": binding["agent"]}
    return None


def unbound(graph, read, bindings, entry):
    """Refused naming every operation a member line requests when one of its operations has no node binding, and each
    node of no line's request that has none (the entry node runs nothing)."""
    lacking = [n["operation"] for n in graph["nodes"] if n["operation"] != entry and not invokes(bindings.get(
        n["operation"]))]
    if not lacking:
        return
    names = []
    for line in (x for x in read if set(x.requests) & set(lacking)):
        names += [op for op in line.requests if op not in names]
    names += [op for op in lacking if op not in names]
    raise Refused("%s: %s" % (UNBOUND, ", ".join(names)), reason=UNBOUND, names=names)


def data(x):
    """A logical form's referent, atom or box as JSON data: a Ref {ref, kind, value}, an Atom {pred, args}, a Box
    {op, refs, body, scope, count}, a tuple a list."""
    if isinstance(x, Ref):
        return {"ref": x.name, "kind": x.kind, "value": x.value}
    if isinstance(x, Atom):
        return {"pred": x.pred, "args": data(list(x.args))}
    if isinstance(x, Box):
        return {"op": x.op, "refs": data(list(x.refs)), "body": data(list(x.body)), "scope": data(x.scope),
                "count": data(x.count)}
    if isinstance(x, (list, tuple)):
        return [data(y) for y in x]
    if dataclasses.is_dataclass(x):
        return {k: data(v) for k, v in dataclasses.asdict(x).items()}
    return x


def relations(vocab):
    """{verb: relation phrase} of each state verb the domain model declares as a relation (`notes.note.carries`)."""
    return {v.term.term: v.term.element.rsplit(".", 1)[1] for v in vocab.verbs
            if v.aspect == "state" and v.term.element.count(".") >= 2}


def refers(box, phrases):
    """The model attributes the box refers to, in order: `<object>.<attribute>` of an attribute's value or of a
    comparison of it (spec_lf_order's four-argument `cmp`; a time clause's three-argument one names no attribute) and
    of both things of a comparison of two things' values (spec_lf_compare's `cmp2`, i1275),
    `<object>.<phrase>` of a relation a state verb says, `<object>.<word>` of a relation row."""
    out = []
    for a in _items(box):
        said = None
        if a.pred == "cmp2":
            out += [s for s in dict.fromkeys(compared(a)) if s not in out]
        elif (a.pred == "attr" or a.pred == "cmp" and len(a.args) == 4) and isinstance(a.args[0], Ref):
            said = "%s.%s" % (a.args[0].kind, a.args[1])
        elif a.pred == "state" and a.args[0] in phrases:
            subject = next((r[1] for r in a.args[2] if r[0] == "subject" and isinstance(r[1], Ref)), None)
            said = subject and "%s.%s" % (subject.kind, phrases[a.args[0]])
        elif a.pred == "rel" and isinstance(a.args[1], Ref):
            said = "%s.%s" % (a.args[1].kind, a.args[0])
        if said and said not in out:
            out.append(said)
    return out


def compared(atom):
    """`<object>.<attribute>` of each thing of a comparison of two things' values `cmp2(x, T, op, y)`, in order."""
    return ["%s.%s" % (x.kind, atom.args[1]) for x in (atom.args[0], atom.args[3]) if isinstance(x, Ref)]


def orders(conditions, vocab):
    """{`<object>.<attribute>`: {order, values}} of each attribute a condition compares (a two-value comparison's of
    both things): its entry's value order
    (spec_lf_order's `order`) and its values bare, as the runtime orders the objects' values and the clause's."""
    import spec_lf_order
    out = {}
    for c in conditions:
        for a in _items(c):
            things = ([a.args[0]] if a.pred == "cmp" and len(a.args) == 4 else
                      [a.args[0], a.args[3]] if a.pred == "cmp2" else [])
            for x in (x for x in things if isinstance(x, Ref)):
                term = a.args[1]
                t = next((t for k in vocab.ancestors(x.kind) for t, ks in vocab.attributes
                          if t.term == term and k in ks), None)
                if t is not None:
                    out["%s.%s" % (x.kind, term)] = {"order": spec_lf_order.order(t),
                                                      "values": [v.strip("`") for v in t.values]}
    return out


def condition(box, phrases):
    """A transition's condition: its While box's `form` as `spec parse --form` prints it, its `logic` and `reads`."""
    import spec_lf
    return {"form": "\n".join(spec_lf.box(box, 0)), "logic": data(box), "reads": refers(box, phrases)}


def unread(conditions, reads):
    """Refused naming each model attribute a condition refers to that no read binding supplies."""
    supplied = {a for r in reads.values() for a in r.get("supplies", [])}
    lacking = []
    for c in conditions.values():
        lacking += [a for a in c["reads"] if a not in supplied and a not in lacking]
    if lacking:
        raise Refused("%s: %s" % (UNREAD, ", ".join(lacking)), reason=UNREAD, names=lacking)


def unreturned(conditions, reads):
    """Refused naming each kind of a condition's referent (of its box or a box within it) that no read binding
    returns, no `[reads.<kind>]`: the runtime ranges the referent over the objects of its kind read, so it holds of
    none (adapter decision 0007)."""
    def kinds(box):
        yield from (r["kind"] for r in box["refs"])
        for x in [*box["body"], *([box["scope"]] if box["scope"] else [])]:
            yield from kinds(x) if "op" in x else ()
    lacking = list(dict.fromkeys(k for c in conditions.values() for k in kinds(c["logic"]) if k not in reads))
    if lacking:
        raise Refused("%s: %s" % (UNRETURNED, ", ".join(lacking)), reason=UNRETURNED, names=lacking)


def program(root, operation):
    """The program of the graph declared for `operation`: {entry, nodes, transitions, reads, relations, orders}."""
    import domain_model
    import spec_grammar4
    held = contract(root)
    model = domain_model.load(root)
    spec_graph.declared(model, operation or "")
    read = spec_graph.lines(root, None, spec_graph.members(root, operation))
    graph = spec_graph.built(model, read, operation)
    unbound(graph, read, held["nodes"], operation)
    vocab = spec_grammar4.load(root)[0] if any(x.condition for x in read) else None
    phrases = relations(vocab) if vocab else {}
    conditions = {x.ident: condition(x.condition, phrases) for x in read if x.condition is not None}
    shared = {x.ident: binds(x) for x in read}
    untaken(model, operation, shared)
    unread(conditions, held["reads"])
    unreturned(conditions, held["reads"])
    cli = adapter_cli.read(root)
    nodes = [{**n, "invokes": None if n["operation"] == operation else invokes(held["nodes"][n["operation"]]),
              "grants": None if n["operation"] == operation else grants(held["nodes"][n["operation"]]),
              "parameters": spec_program_flow.parameters(model, cli, n["operation"])}
             for n in graph["nodes"]]
    transitions = [{**t, "condition": conditions.get(t["requirement"]), "binds": shared.get(t["requirement"], []),
                    "reply": spec_program_prompt.reply(t, operation), **spec_program_flow.passes(read, t)}
                   for t in graph["transitions"]]
    nodes = [{**n, "prompt": spec_program_prompt.prompt(model, n, transitions, operation)} for n in nodes]
    reads = taking(reading(held["reads"]), model, cli)
    compared = orders([x.condition for x in read if x.condition is not None], vocab) if vocab else {}
    return {"entry": operation, "nodes": nodes, "transitions": transitions, "reads": reads, "relations": phrases,
            "orders": compared}

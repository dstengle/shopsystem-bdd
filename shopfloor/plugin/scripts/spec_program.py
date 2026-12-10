"""`spec compile --target langgraph` (i1244, decision 0193): the program of a graph declaration, written as a LangGraph
state graph by spec_program_source, wiring only: a node per operation of the graph spec_graph compiles for it, each but
the entry with what runs it, the route command of its service, which decides every next request, and the things its
entry operation takes (`program`, graph-runner r18-r22, i1383). What runs a node is the graph adapter contract's,
`graph.toml` beside the CLI adapter's `cli.toml` (`contract`):

    [nodes."batches.resume"]
    command = "work batch resume"          # a script command, as cli.toml binds the operation
    [nodes."implementers.build"]
    agent = "batch-implementer"            # a plugin agent, run headless as claude -p
    permission_mode = "dontAsk"            # what the agent's claude -p runs with, both optional
    allowed_tools = ["Bash(python3:*)"]

A node binding's script command runs that command, its plugin agent that agent with the permission mode and the
allowed tools the binding grants (`grants`); a node of an operation with no node binding is refused, naming every
operation a member line that requests it requests (`unbound`). A contract with a line out of its form is refused before
anything else, naming that line as `<the contract's path>:<line>` (`form`, `at`). The program reads nothing and
evaluates no condition (i1383): a contract's `[reads.<object>]` bindings are only checked for their form, until the
LangGraph adapter's read bindings are retired (i1384)."""
import dataclasses
import re
import tomllib

import adapter_cli
import spec_graph
import spec_program_flow
from plumbing import layout
from plumbing.shop_refused import Refused
from spec_lf_core import Atom, Box, Ref

CONTRACT = "graph.toml"
UNBOUND = "operation with no node binding"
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


def routing(model, cli, operation):
    """The route command of the service of `operation` (decision 0193): the command the CLI adapter contract binds to
    `<service>.route`, its parameters as the contract spells them and the options only the CLI has; None without one."""
    name = "%s.route" % operation.rpartition(".")[0]
    bound = cli.operations.get(name) if cli is not None else None
    if bound is None or not bound.command:
        return None
    return {"command": bound.command, "parameters": spec_program_flow.parameters(model, cli, name),
            "options": list(bound.cli_only or [])}


def entered(model, operation):
    """[{name, kind}] of each parameter of `operation`, the things a run's request names (graph-runner r20)."""
    service, _, name = operation.rpartition(".")
    op = model.services[service].operation(name) if service in model.services else None
    return [{"name": p.name, "kind": p.targets[0] if p.type == "object" and p.targets else None}
            for p in (op.parameters if op is not None else ())]


def program(root, operation):
    """The program of the graph declared for `operation`, wiring only (decision 0193): {entry, nodes, route, takes},
    each node but the entry with what runs it, the grants of its agent and its parameters, the route command of its
    service and the things the entry operation takes; no transition and no condition, which the route decides."""
    import domain_model
    held = contract(root)
    model = domain_model.load(root)
    spec_graph.declared(model, operation or "")
    read = spec_graph.lines(root, None, spec_graph.members(root, operation))
    graph = spec_graph.built(model, read, operation)
    unbound(graph, read, held["nodes"], operation)
    cli = adapter_cli.read(root)
    nodes = [{"operation": n["operation"],
              "invokes": None if n["operation"] == operation else invokes(held["nodes"][n["operation"]]),
              "grants": None if n["operation"] == operation else grants(held["nodes"][n["operation"]]),
              "parameters": spec_program_flow.parameters(model, cli, n["operation"])}
             for n in graph["nodes"]]
    return {"entry": operation, "nodes": nodes, "route": routing(model, cli, operation),
            "takes": entered(model, operation)}

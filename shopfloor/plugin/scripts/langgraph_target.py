"""`spec compile --target langgraph` (i1244, decision 0193): the graph declared for an operation as the LangGraph
adapter runs it, written as a LangGraph state graph by langgraph_source, wiring only: a node per operation of the
graph spec_graph compiles for it, each but the entry with what runs it, the route command of its service, which
decides every next request, and the things its entry operation takes (`compiled`, graph-runner r18-r22, i1383). What
runs a node is the graph adapter contract's,
`graph.toml` beside the CLI adapter's `cli.toml` (`contract`):

    [nodes."batches.resume"]
    command = "work batch resume"          # a script command, as cli.toml binds the operation
    [nodes."implementers.build"]
    agent = "batch-implementer"            # a plugin agent, run headless as claude -p
    permission_mode = "dontAsk"            # what the agent's claude -p runs with, both optional
    allowed_tools = ["Bash(python3:*)"]
    role = "implementer"                   # the agent role whose settings it runs with, optional

A node binding's script command runs that command, its plugin agent that agent with the permission mode and the
allowed tools the binding grants (`grants`). The graph names that agent and its agent role (`agent_role`); the graph
`written` settles each agent node's plugin agent, agent model and agent effort from the settings file of the context it
runs in, by langgraph_choices' precedence (`settled`, graphs r87-r94, i1724), so a node run runs with what its node
holds and reads no settings. A node of an operation with no node binding is refused, naming every operation a member
line that requests it requests (`unbound`). A contract with a line out of its form is refused before
anything else, naming that line as `<the contract's path>:<line>` (`form`, `at`). A run reads nothing and evaluates no
condition (i1383, i1384): the contract holds the node bindings alone."""
import dataclasses
import re
import tomllib

import adapter_cli
import agent_models
import langgraph_choices
import spec_graph
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused
from spec_lf_core import Atom, Box, Ref

CONTRACT = "graph.toml"
UNBOUND = "operation with no node binding"
MALFORMED = "contract line not in the graph adapter contract form"


def contract(root):
    """The graph adapter contract of the context `root`: {nodes}, empty when it has no contract; refused
    naming its line, `<path>:<n>`, when a line of it is out of the graph adapter contract form (`form`)."""
    lay = layout.located(root)
    path = lay.adapter_contracts / CONTRACT
    if not path.is_file():
        return {"nodes": {}}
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
    return {"nodes": held.get("nodes", {})}


def malformed(lay, path, line, why):
    name = "%s:%d" % (lay.relative(path), line)
    raise Refused("%s: %s (%s)" % (MALFORMED, name, why), reason=MALFORMED, names=[name])


def form(held, lines):
    """(what is out of form, its line) of each binding out of the graph adapter contract form: `nodes` a table of an
    operation's `command` or `agent`, with the grants of an agent (`granting`)."""
    def text(v):
        return isinstance(v, str) and v.strip() != ""
    table = held.get("nodes", {})
    if not isinstance(table, dict):
        yield "nodes", at(lines, "nodes")
        return
    for key, b in table.items():
        if not (isinstance(b, dict) and (text(b.get("command")) or text(b.get("agent"))) and granting(b, text)):
            yield "nodes.%s" % key, at(lines, "nodes", key)


def granting(binding, text):
    """Whether a node binding's grants are in form (r48, r49): none, or a plugin agent's `permission_mode` text,
    `allowed_tools` a list of text and `role` one of agent_models' agent roles."""
    mode, tools, role = binding.get("permission_mode"), binding.get("allowed_tools"), binding.get("role")
    if mode is None and tools is None and role is None:
        return True
    return text(binding.get("agent")) and (mode is None or text(mode)) and (
        tools is None or isinstance(tools, list) and all(text(x) for x in tools)) and (
        role is None or text(role) and role in agent_models.DEFAULTS)


def grants(binding):
    """What a node binding grants the plugin agent it runs: {"permission mode": <mode>, "allowed tools": [<tool>]},
    each only where the binding names it, else None."""
    binding = binding or {}
    out = {k: binding[key] for k, key in (("permission mode", "permission_mode"), ("allowed tools", "allowed_tools"))
           if binding.get(key)}
    return out or None


def agent_role(binding):
    """The agent role a node binding gives the plugin agent it runs, else None."""
    binding = binding or {}
    return binding.get("role") if binding.get("agent") else None


def settled(graph, data):
    """The graph with each agent node's `agent`, `model` and `effort` settled by the settings file's data `data`: each
    the node setting's, else its agent role's, else the default (langgraph_choices' `chosen_of`, graphs r87-r94)."""
    return {**graph, "nodes": [{**n, **langgraph_choices.chosen_of(n, data, plugin_home.HOME)}
                               if "plugin agent" in (n.get("invokes") or {}) else n for n in graph["nodes"]]}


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


def parameters(model, contract, operation):
    """[{name, positional, option, flag, kind}] of each parameter of `operation` the CLI adapter contract spells, its
    kind the object it names in the domain model, else none."""
    found = contract.operations.get(operation) if contract is not None else None
    if found is None:
        return []
    service, _, name = operation.rpartition(".")
    op = model.services[service].operation(name) if service in model.services else None
    typed = {p.name: p for p in (op.parameters if op is not None else ())}
    out = []
    for key, p in found.parameters.items():
        held = typed.get(key)
        kind = held.targets[0] if held is not None and held.type == "object" and held.targets else None
        out.append({"name": key, "positional": p.positional, "option": p.option, "flag": p.flag, "kind": kind})
    return out


def routing(model, cli, operation):
    """The route command of the service of `operation` (decision 0193): the command the CLI adapter contract binds to
    `<service>.route`, its parameters as the contract spells them, the options only the CLI has and, for each of
    those the contract spells a thing with, the thing's name and its option (`spells`, i1390: `review finding`
    `--finding`); None without one."""
    name = "%s.route" % operation.rpartition(".")[0]
    bound = cli.operations.get(name) if cli is not None else None
    if bound is None or not bound.command:
        return None
    options = list(bound.cli_only or [])
    spells = {}
    for op in cli.operations.values():
        for key, p in op.parameters.items():
            if p.option in options:
                spells.setdefault(key, p.option)
    return {"command": bound.command, "parameters": parameters(model, cli, name), "options": options,
            "spells": spells}


def entered(model, operation):
    """[{name, kind}] of each parameter of `operation` but its flags, which a request gives or leaves out, the things a
    run's request names (graph-runner r20)."""
    service, _, name = operation.rpartition(".")
    op = model.services[service].operation(name) if service in model.services else None
    return [{"name": p.name, "kind": p.targets[0] if p.type == "object" and p.targets else None}
            for p in (op.parameters if op is not None else ()) if p.type != "flag"]


def written(root, operation, home=None):
    """(the compiled graph of the graph declared for `operation` in the specification of the context folder `root`, with its
    `source`; the gaps `wired` gives), refused as `routed` is. The graph runs in the context folder `home`, its agent
    nodes settled by its settings (`settled`), `root` when none is given: the base checkout, for a graph read from a
    batch's base revision (batches r456)."""
    import langgraph_source
    found, unanswered = routed(root, operation)
    home = root if home is None else home
    found = settled(found, agent_models.read(home))
    found["source"] = langgraph_source.source(home, found)
    return found, unanswered


def routed(root, operation):
    """What `wired` gives, refused where the specification declares no graph for `operation`, or a member line and a
    routing decision do not meet (graphs r68, r69)."""
    import domain_model
    import spec_graph_routes
    contract(root)
    spec_graph.declared(domain_model.load(root), operation or "")
    spec_graph_routes.refuse(root, operation, spec_graph.members(root, operation))    # r68, r69
    return wired(root, operation)


def compiled(root, operation):
    """The graph declared for `operation` as a run is wired (decision 0193): {entry, nodes, route, takes},
    each node but the entry with what runs it, the grants of its agent and its parameters, the route command of its
    service and the things the entry operation takes; no transition and no condition, which the route decides."""
    return wired(root, operation)[0]


def wired(root, operation):
    """(the wiring of `compiled`, the gaps of what its member lines request and do not answer): spec_graph_answers'
    unanswered outcomes and unreplied reasons (graphs r73, r74), which the langgraph target names as notices."""
    import domain_model
    import spec_graph_answers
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
              "role": None if n["operation"] == operation else agent_role(held["nodes"][n["operation"]]),
              "parameters": parameters(model, cli, n["operation"])}
             for n in graph["nodes"]]
    wiring = {"entry": operation, "nodes": nodes, "route": routing(model, cli, operation),
              "takes": entered(model, operation)}
    return wiring, spec_graph_answers.gaps({n["operation"]: n for n in graph["nodes"]}, read, operation)

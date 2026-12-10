"""`spec compile` (graphs r1-r14, i1223), the command: the graph spec_graph compiles from the context's lines, or from
one capability's (`--capability`), returned as the intermediate form (nodes, transitions, gaps) printed as text
(`text`) or as the envelope's content under `--json`, or with `--Mermaid-format` rendered as a Mermaid flowchart
(`mermaid`, r12): a node of each operation labelled with its outcomes, an edge of each transition labelled with its
requirement, its outcome, its reason and its guard, a transition of a trigger that is no request nor reply leaving the
`start` node, each unhandled outcome a dotted edge to the `unhandled` node and each unreached node of the `gap`
class, the entry node of a declared graph of the `entry` class, each of its exits an `exit: <outcome>` node a
transition that reaches it ends on, a missing exit of the dashed `missing` class (i1268), and an exit of an outcome
a member line reaches that the operation does not have, drawn and named in a notice (r77, r78, i1276). Each gap is
named in a notice too, an outcome of the entry
operation never: its outcomes are the graph's exits, a missing one shown in the graph alone (r75, i1406). `--specification` is the context folder compiled (the root by default).

`--target` names the compiler's compile target (i1255): `graph`, the graph above and the one written when none is
named; `gherkin`, the feature of each capability as `features generate` writes it (r15), its features the content of
a `done`; `langgraph`, with `--operation`, the program of the graph declared for the operation, a LangGraph state graph
(`langgraph`, i1244), refused naming each member requirement no routing decision takes or each routing decision
taking no member requirement (spec_graph_routes', r68, r69, i1382), which the graph target names as notices, as it does each outcome and refusal reason of an operation a member
requirement requests that no member requirement handles (spec_graph_answers', r71, r72, i1393); a target the compiler does not have refused, naming it and the compiler's targets (r18); an option the target
does not read refused, naming it and the target (`unread`, r46, r47).
`--operation` compiles the graph declared for an operation (i1256, spec_graph), its `entry` first."""
import subprocess
import sys
from pathlib import Path

import spec_graph
import spec_graph_answers
import spec_graph_routes
from plumbing import domain_envelope, plugin_home, shop_refused
from plumbing.domain_envelope import Response

UNHANDLED = "an operation outcome that no requirement handles"
UNREACHED = "an operation that no requirement requests"
MISSING = "an operation outcome of the graph's operation that no requirement reaches"
UNDECLARED = "an operation outcome that a requirement reaches and the graph's operation does not have"


def _label(text):
    """A Mermaid label's text, quoted: its double quotes as the entity Mermaid reads."""
    return '"%s"' % str(text).replace('"', "#quot;")


def _guard(t):
    parts = [t["requirement"].split("#")[-1]]
    parts += [x for x in (t["outcome"],) if x and not (t["reason"] and x.endswith(t["reason"]))]
    parts += ["refused: %s" % t["reason"]] if t["reason"] else []
    parts += ["while %s" % t["precondition"]] if t["precondition"] else []
    return " / ".join(parts)


def mermaid(graph):
    """The graph as a Mermaid flowchart's text."""
    ids = {n["operation"]: "n%d" % k for k, n in enumerate(graph["nodes"], 1)}
    out = ["flowchart TD"]
    for n in graph["nodes"]:
        held = "<br/>".join(n["outcomes"]) or "no outcome"
        out.append("  %s[%s]" % (ids[n["operation"]], _label("%s<br/>%s" % (n["operation"], held))))
    if any(t["leaves"] is None for t in graph["transitions"]):
        out.append('  start(("start"))')
    if graph["gaps"]["unhandled"]:
        out.append('  unhandled(("unhandled"))')
    exits = {x["outcome"]: "x%d" % k for k, x in enumerate(graph.get("exits", []), 1)}
    out += ["  %s((%s))" % (exits[o], _label("exit: %s" % o)) for o in exits]
    for t in graph["transitions"]:
        source = ids[t["leaves"]] if t["leaves"] else "start"
        target = exits[t["exit"]] if t.get("exit") else ids[t["reaches"]]
        out.append("  %s -->|%s| %s" % (source, _label(_guard(t)), target))
    for gap in graph["gaps"]["unhandled"]:
        out.append("  %s -.->|%s| unhandled" % (ids[gap["operation"]], _label(gap["outcome"])))
    if graph.get("entry"):
        out += ["  classDef entry stroke-width: 3px", "  class %s entry" % ids[graph["entry"]]]
    if graph["gaps"]["unreached"]:
        out.append("  classDef gap stroke-dasharray: 5 5")
        out.append("  class %s gap" % ",".join(ids[op] for op in graph["gaps"]["unreached"]))
    if graph["gaps"].get("missing"):
        out.append("  classDef missing stroke-dasharray: 5 5")
        out.append("  class %s missing" % ",".join(exits[x["outcome"]] for x in graph["gaps"]["missing"]))
    return "\n".join(out) + "\n"


def text(graph):
    """The graph for a person: its nodes, its transitions and its gaps."""
    out = ["entry: %s" % graph["entry"]] if graph.get("entry") else []
    out.append("nodes:")
    out += ["  %s: %s" % (n["operation"], ", ".join(n["outcomes"]) or "no outcome") for n in graph["nodes"]]
    out.append("transitions:")
    for t in graph["transitions"]:
        out.append("  %s: %s -> %s%s" % (t["requirement"], t["leaves"] or "start",
                                         "exit: %s" % t["exit"] if t.get("exit") else t["reaches"],
                                         " [%s]" % _guard(t).split(" / ", 1)[1] if " / " in _guard(t) else ""))
    if "exits" in graph:
        out.append("exits:")
        out += ["  %s: %s" % (x["operation"], x["outcome"]) for x in graph["exits"]]
        out.append("%s:" % MISSING)
        out += ["  %s: %s" % (x["operation"], x["outcome"]) for x in graph["gaps"]["missing"]]
        out.append("%s:" % UNDECLARED)
        out += ["  %s: %s" % (x["operation"], x["outcome"]) for x in graph["gaps"]["undeclared"]]
    if "unrouted" in graph["gaps"]:
        out.append("%s:" % spec_graph_routes.UNROUTED)
        out += ["  %s" % r for r in graph["gaps"]["unrouted"]]
        out.append("%s:" % spec_graph_routes.UNHELD)
        out += ["  %s: %s" % (d["decision"], d["line"]) for d in graph["gaps"]["unheld"]]
    if "unanswered" in graph["gaps"]:
        out += spec_graph_answers.text(graph["gaps"])
    out.append("%s:" % UNHANDLED)
    out += ["  %s: %s" % (g["operation"], g["outcome"]) for g in graph["gaps"]["unhandled"]]
    out.append("%s:" % UNREACHED)
    out += ["  %s" % op for op in graph["gaps"]["unreached"]]
    return "\n".join(out) + "\n"


def notices(graph):
    out = []
    if graph["gaps"]["unhandled"]:
        out.append({"reason": UNHANDLED, "names": ["%s: %s" % (g["operation"], g["outcome"])
                                                   for g in graph["gaps"]["unhandled"]]})
    if graph["gaps"]["unreached"]:
        out.append({"reason": UNREACHED, "names": list(graph["gaps"]["unreached"])})
    if graph["gaps"].get("unrouted"):      # r66
        out.append({"reason": spec_graph_routes.UNROUTED, "names": list(graph["gaps"]["unrouted"])})
    if graph["gaps"].get("unheld"):       # r67
        out.append({"reason": spec_graph_routes.UNHELD, "names": [n for d in graph["gaps"]["unheld"]
                                                                   for n in (d["decision"], d["line"])]})
    if graph["gaps"].get("undeclared"):     # r77, r78: drawn as an exit node, and named
        out.append({"reason": UNDECLARED, "names": ["%s: %s" % (g["operation"], g["outcome"])
                                                    for g in graph["gaps"]["undeclared"]]})
    out += spec_graph_answers.notices(graph["gaps"])      # r71, r72; a missing exit is the graph's, never named (r75)
    return out


def gherkin(root, args):
    """The gherkin target: `features generate` of the capability (every one by default) in the context `root`, its
    outcome read off its envelope, never off its exit, which is 0 on a refusal too (decision 0156): a refusal passed
    on with its reason and names, a crash (no envelope, or `broken`) broken."""
    done = subprocess.run([sys.executable, str(plugin_home.script("features")), "generate", "--json", "--root",
                           str(root)] + ([args.capability] if args.capability else []), capture_output=True, text=True)
    try:
        said = domain_envelope.read(done.stdout)
    except (ValueError, KeyError, TypeError):
        return domain_envelope.broken((done.stderr or done.stdout).strip() or "features generate exited %d"
                                      % done.returncode)
    if said.outcome == "refused":
        first = (said.errors or [{}])[0]
        raise shop_refused.Refused(str(first.get("reason") or "refused").removeprefix("features: "),
                                   names=first.get("names") or [])
    if said.outcome != "done":
        return Response("broken", errors=said.errors or [domain_envelope.error("features generate: %s" % said.outcome)])
    out = said.content if isinstance(said.content, str) else ""
    if not args.json:
        print(out, end="")
    return Response("done", [line.split(" ", 1)[1] for line in out.splitlines() if line.startswith("wrote ")])


def langgraph(root, args):
    """The langgraph target (i1244): the program of the graph declared for `--operation` (langgraph_target), returned
    with its source, the LangGraph program's Python text, which is what it prints without `--json`, and the outcomes
    and refusal reasons its member lines request and do not answer as notices, as the graph target names them (r73,
    r74)."""
    import domain_model
    import langgraph_source
    import langgraph_target
    langgraph_target.contract(root)
    spec_graph.declared(domain_model.load(root), args.operation or "")
    spec_graph_routes.refuse(root, args.operation, spec_graph.members(root, args.operation))    # r68, r69
    program, unanswered = langgraph_target.wired(root, args.operation)
    program["source"] = langgraph_source.source(root, program)
    if not args.json:
        print(program["source"], end="")
    return Response("returned", program, notices=spec_graph_answers.notices(unanswered))


TARGETS = {"gherkin": gherkin, "graph": None, "langgraph": langgraph}
LACKED = "compile target the compiler does not have"
READS = {"gherkin": (), "graph": ("operation", "Mermaid_format"), "langgraph": ("operation", "Mermaid_format")}
UNREAD = {"operation": "operation the compile target does not read",
          "Mermaid_format": "Mermaid format the compile target does not read"}


def unread(args):
    """An option given that the compile target does not read refused (r46, r47), naming it and the target, before
    the target writes anything: the gherkin target reads neither --operation nor --Mermaid-format."""
    for option, reason in UNREAD.items():
        value = getattr(args, option)
        if value and option not in READS[args.target]:
            name = value if option == "operation" else "--Mermaid-format"
            raise shop_refused.Refused("%s: %s (the %s target)" % (reason, name, args.target),
                                       reason=reason, names=[name, args.target])


def cmd(args):
    root = Path(args.specification or args.root)
    if args.target not in TARGETS:
        raise shop_refused.Refused("%s: %s (the compiler's: %s)" % (LACKED, args.target, ", ".join(TARGETS)),
                                   reason=LACKED, names=[args.target, *TARGETS])
    unread(args)
    if TARGETS[args.target]:
        return TARGETS[args.target](root, args)
    graph = spec_graph.compiled(root, args.capability, args.operation)
    content = mermaid(graph) if args.Mermaid_format else graph
    if not args.json:
        print(content if args.Mermaid_format else text(graph), end="")
    return Response("returned", content, notices=notices(graph))


def add_parser(sub):
    c = sub.add_parser("compile", help="compile the requirement lines into a graph of operations and transitions")
    c.add_argument("--specification", metavar="FOLDER", help="the context folder compiled (the root by default)")
    c.add_argument("--capability", help="compile this capability's lines alone")
    c.add_argument("--operation", metavar="SERVICE.OPERATION",
                   help="compile the graph declared for this operation (its entry): the lines of its member groups")
    c.add_argument("--target", default="graph", metavar="TARGET",
                   help="the compile target: graph (the default), gherkin, the features `features generate` writes, "
                   "or langgraph, the LangGraph program of the graph declared for --operation")
    c.add_argument("--Mermaid-format", dest="Mermaid_format", action="store_true",
                   help="render the graph as a Mermaid flowchart")


COMMANDS = {"compile": cmd}

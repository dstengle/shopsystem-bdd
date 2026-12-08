"""`spec compile` (graphs r1-r14, i1223), the command: the graph spec_graph compiles from the context's lines, or from
one capability's (`--capability`), returned as the intermediate form (nodes, transitions, gaps) printed as text
(`text`) or as the envelope's content under `--json`, or with `--Mermaid-format` rendered as a Mermaid flowchart
(`mermaid`, r12): a node of each operation labelled with its outcomes, an edge of each transition labelled with its
requirement, its outcome, its reason and its guard, a transition of a trigger that is no request nor reply leaving the
`start` node, each unhandled outcome a dotted edge to the `unhandled` node and each unreached node of the `gap`
class. Each gap is named in a notice too. `--specification` is the context folder compiled (the root by default)."""
from pathlib import Path

import spec_graph
from plumbing.domain_envelope import Response

UNHANDLED = "an operation outcome that no requirement handles"
UNREACHED = "an operation that no requirement requests"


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
    for t in graph["transitions"]:
        source = ids[t["leaves"]] if t["leaves"] else "start"
        out.append("  %s -->|%s| %s" % (source, _label(_guard(t)), ids[t["reaches"]]))
    for gap in graph["gaps"]["unhandled"]:
        out.append("  %s -.->|%s| unhandled" % (ids[gap["operation"]], _label(gap["outcome"])))
    if graph["gaps"]["unreached"]:
        out.append("  classDef gap stroke-dasharray: 5 5")
        out.append("  class %s gap" % ",".join(ids[op] for op in graph["gaps"]["unreached"]))
    return "\n".join(out) + "\n"


def text(graph):
    """The graph for a person: its nodes, its transitions and its gaps."""
    out = ["nodes:"]
    out += ["  %s: %s" % (n["operation"], ", ".join(n["outcomes"]) or "no outcome") for n in graph["nodes"]]
    out.append("transitions:")
    for t in graph["transitions"]:
        out.append("  %s: %s -> %s%s" % (t["requirement"], t["leaves"] or "start", t["reaches"],
                                         " [%s]" % _guard(t).split(" / ", 1)[1] if " / " in _guard(t) else ""))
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
    return out


def cmd(args):
    root = Path(args.specification or args.root)
    graph = spec_graph.compiled(root, args.capability)
    content = mermaid(graph) if args.Mermaid_format else graph
    if not args.json:
        print(content if args.Mermaid_format else text(graph), end="")
    return Response("returned", content, notices=notices(graph))


def add_parser(sub):
    c = sub.add_parser("compile", help="compile the requirement lines into a graph of operations and transitions")
    c.add_argument("--specification", metavar="FOLDER", help="the context folder compiled (the root by default)")
    c.add_argument("--capability", help="compile this capability's lines alone")
    c.add_argument("--Mermaid-format", dest="Mermaid_format", action="store_true",
                   help="render the graph as a Mermaid flowchart")


COMMANDS = {"compile": cmd}

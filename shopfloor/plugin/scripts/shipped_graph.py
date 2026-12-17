"""The graph of an operation as the plugin ships it (i1546): the graph langgraph_target wires for the operation, its
nodes, what runs each with its grants and agent role, the route command and the things the entry operation takes, as
JSON in the plugin's `graphs/<service>.<operation>.json` (plumbing/plugin_home's `graph`). It holds no path and no
setting: a run writes its program from it (`source`) with the folders of the context it runs in and its agent nodes
settled by that context's settings file, as they are there, and always the plugin's own programs, whatever that context's CLI adapter contract names: the graph and
its requests are the plugin's, so a product's own program named `work` is never run in its place (i1561).

`spec shipped graph <service>.<operation> --write` writes it again from the graph the specification declares for the
operation (graphs r81), and `--check` fails naming it, and writes nothing, while it differs from that graph (graphs
r82), both refused where the specification declares none. The plugin's own specification is the one it is written from;
the tests and a release's preparation (release/prepare.py) run the check."""
import json
import sys
from pathlib import Path

from plumbing import domain_envelope, layout, plugin_home
from plumbing.domain_envelope import Response

# the langgraph modules are imported where they are used: every `spec` command imports this one for its parser

STALE = "shipped graph that differs from its graph declaration"


def kept(path):
    """The graph the file `path` holds; None for no file, or one that is no JSON."""
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def programs(graph):
    """{program: its path} of the plugin's own program for each command a node or the route of the graph runs."""
    commands = [(n["invokes"] or {}).get("script command") for n in graph["nodes"]]
    commands.append((graph["route"] or {}).get("command"))
    return {name: str(plugin_home.script(name)) for name in sorted({c.split()[0] for c in commands if c})}


def source(root, operation):
    """The program of the graph the plugin ships for `operation`, run in the context folder `root` with the plugin's
    own programs, each agent node settled by that context's settings file (langgraph_target's `settled`, i1724)."""
    import agent_models
    import langgraph_source
    import langgraph_target
    graph = json.loads(plugin_home.graph(operation).read_text(encoding="utf-8"))
    graph = langgraph_target.settled(graph, agent_models.read(root))
    return langgraph_source.source(root, graph, programs(graph))


def cmd(args):
    import langgraph_target
    lay, operation = layout.located(args.root), args.shipped_graph
    graph, _ = langgraph_target.routed(lay.folder, operation)      # refused where the specification declares none
    path = plugin_home.in_tree(lay.folder, plugin_home.graph(operation))
    name = lay.relative(path)
    text = json.dumps(graph, indent=2) + "\n"
    if args.write:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print("wrote %s: %d nodes" % (name, len(graph["nodes"])))
        return 0
    if kept(path) == json.loads(text):
        print("%s is current" % name)
        return 0
    print("failed: %s: %s; write it again with `shop spec shipped graph %s --write`" % (STALE, name, operation),
          file=sys.stderr)
    return Response("failed", None, [domain_envelope.error(STALE, [name])])


def add_parser(sub):
    s = sub.add_parser("shipped", help="write or check what the plugin ships of the specification: a graph")
    shipped = s.add_subparsers(dest="shipped", required=True)
    g = shipped.add_parser("graph", help="write or check the graph the plugin ships for an operation")
    g.add_argument("shipped_graph", metavar="shipped graph", help="the operation it is for, <service>.<operation>")
    how = g.add_mutually_exclusive_group(required=True)
    how.add_argument("--write", action="store_true",
                     help="write it from the graph the specification declares for the operation")
    how.add_argument("--check", action="store_true", help="fail when it differs from that graph, writing nothing")


COMMANDS = {"shipped": cmd}

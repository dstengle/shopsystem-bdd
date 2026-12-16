"""The source of a compiled graph (decision 0193, i1383): langgraph_target's compiled graph written as one Python file that runs alone
as a LangGraph state graph, `python3 <file> --inputs <json> [--run-folder <folder>]`, printing its final state as JSON,
the outcome of the exit node it ended at its `outcome` (graph-runner r21); or, when the run's request lacks a thing its
entry operation takes (r20), the route refuses a node run (r8) or the run ends with no exit (r22), its refusal as
`{"outcome": "refused", "errors": [{"reason", "names", "message"}], "runs", "trace", "cost"}`, with the node runs that
already ran, the outcome and cost of each; a script command's bad usage or a route that does not answer its failure
as broken in the same form, `"outcome": "broken"` (decision 0115).

`--node <operation>` runs that one graph node alone for the request, never routed (langgraph_alone, graph-runner r39).

The file holds langgraph_prompts', langgraph_lookups', langgraph_log's, langgraph_choices', langgraph_reply's,
langgraph_nodes', langgraph_runtime's and langgraph_alone's source, as they are but their import of each other, and
no condition evaluator: the route command decides every next request. Then the constants it reads: the graph as data (`GRAPH`), the context folder it runs in (`CONTEXT`), the
plugin's home its agents are applied from (`PLUGIN`), the settings file each agent node run reads its agent, agent
model and effort from (`SETTINGS`, decision 0200), the folder a batch's driver folder is in (`WORKTREES`) and each
program the CLI adapter contract names, as a path from the context folder
(`PROGRAMS`), so a script command and the route command run as the CLI adapter runs them; a graph the plugin ships holds
the plugin's own programs there and none of the contract's (shipped_graph, i1561). Each node run's reply is
written to the run folder, with the run's log of them (langgraph_log, i1471): `--run-folder`, else the driver folder of
the batch the run's things name, else a new temporary folder."""
import inspect
import json
import re
import tomllib

import batch_git
import langgraph_alone
import langgraph_choices
import langgraph_log
import langgraph_lookups
import langgraph_nodes
import langgraph_prompts
import langgraph_reply
import langgraph_runtime
from plumbing import layout, plugin_home

HEAD = '''"""The compiled graph of the graph declared for %s, written by `shop spec compile --target langgraph`: a LangGraph state
graph of a node per operation, each routed by the route command. Run it as `python3 <this file> --inputs <json>`."""
'''

MAIN = '''

def refuse(e):
    """The run's refusal printed, or its failure as broken (`Broken`): its reason and the names it names, and, at a
    node, the node runs that already ran, the outcome and cost of each, their trace and their cost, as a finished
    run's final state holds them (r8); a request refused before any node runs holds none."""
    print(json.dumps({"outcome": e.outcome, "errors": [{"reason": e.reason, "names": e.names, "message": str(e)}],
                      **e.spent}, indent=2, default=str))
    print("%s: %s" % (e.outcome, e), file=sys.stderr)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", default="{}", help="the things the run's request names, {<parameter>: <value>} of "
                        "each parameter of the entry operation, as JSON")
    parser.add_argument("--run-folder", help="the folder each node run's reply and the run's log are "
                        "written to (by default the driver folder of the batch the inputs name, else a new one)")
    parser.add_argument("--steps", type=int, default=500, help="the most steps the run takes")
    parser.add_argument("--node", help="the operation of the one graph node to run alone for the request, never "
                        "routed (graph-runner r39)")
    args = parser.parse_args()
    inputs = json.loads(args.inputs)
    FOLDER["run"] = RUN_LOG["folder"] = run_folder(args.run_folder, inputs)
    os.makedirs(FOLDER["run"], exist_ok=True)
    try:
        if args.node:
            final = alone(args.node, inputs)
        else:
            requested(inputs)
            final = ended(build().invoke({"inputs": inputs, "cost": 0.0, "trace": [], "runs": []},
                                         {"recursion_limit": args.steps}))
    except Refusal as e:
        refuse(e)
        return
    print(json.dumps(final, indent=2, default=str))


if __name__ == "__main__":
    main()
'''


def programs(root):
    """{program: its path} of each program the CLI adapter contract of `root` names, from the context folder."""
    lay = layout.located(root)
    path = lay.adapter_contracts / "cli.toml"
    held = tomllib.loads(path.read_text()).get("programs", {}) if path.is_file() else {}
    return {name: str((lay.folder / where).resolve()) for name, where in held.items()}


def body(module):
    """A runtime module's source after its docstring, its import of another runtime module (embedded before it) left
    out."""
    text = inspect.getsource(module).split('"""', 2)[2].lstrip("\n")
    return re.sub(r"^from langgraph_\w+ import (\([^)]*\)|.*)\n", "", text, flags=re.MULTILINE)


def source(root, graph, own=None):
    """The graph's source: its head, the runtime, its constants and its main. `own`, {program: its path}, is the
    programs it runs in place of those the CLI adapter contract of `root` names (the plugin's, for a graph it ships,
    i1561)."""
    lay = layout.located(root)
    runtime = "".join(body(m) for m in (langgraph_prompts, langgraph_lookups, langgraph_log, langgraph_choices,
                                       langgraph_reply, langgraph_nodes, langgraph_runtime, langgraph_alone))
    constants = ("\n\nGRAPH = json.loads(%r)\nPROGRAMS = %r\nCONTEXT = %r\nPLUGIN = %r\nSETTINGS = %r\n"
                 "WORKTREES = %r\n"
                 % (json.dumps(graph), programs(root) if own is None else own, str(lay.folder.resolve()),
                    str(plugin_home.HOME), str(lay.delivery.resolve()), str(batch_git.trees_path(root).resolve())))
    return HEAD % graph["entry"] + runtime.rstrip("\n") + "\n" + constants + MAIN

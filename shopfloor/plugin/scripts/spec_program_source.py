"""The source of a program (graphs r27-r35, i1244): spec_program's program written as one Python file that runs alone
as a LangGraph state graph, `python3 <file> [--inputs <json>] [--arguments <json>]`, printing its final state as JSON,
or, when the run's request names no object of a shared referent's kind (r44), a node's reply is one no transition
leaving it takes (r57) or a fan-out names a trigger referent the request does not name or holds no read object (r58,
r59), its refusal as `{"outcome": "refused", "errors": [{"reason", "names", "message"}], "runs", "trace",
"cost"}`, with the node runs that already ran, the outcome and cost of each; when a read object lacks a model
attribute its read binding supplies, its failure as broken in the same form, `"outcome": "broken"` (the LangGraph
adapter's r10, decision 0115).

The file holds spec_program_runtime_nodes', _fans', _inherits', _reads', _compare' and spec_program_runtime's
source, as they are but their imports of each other, then the constants it reads: the program as data (`PROGRAM`),
the context folder it runs in (`CONTEXT`), the plugin's home its agents are applied from (`PLUGIN`) and each program
the CLI adapter contract names, as a path from the context folder (`PROGRAMS`), so a script command runs as the CLI
adapter runs it."""
import inspect
import json
import re
import tomllib

import spec_program_runtime
import spec_program_runtime_compare
import spec_program_runtime_fans
import spec_program_runtime_inherits
import spec_program_runtime_nodes
import spec_program_runtime_reads
from plumbing import layout, plugin_home

HEAD = '''"""The program of the graph declared for %s, written by `shop spec compile --target langgraph`: a LangGraph state
graph of its nodes and transitions. Run it as `python3 <this file> [--inputs <json>] [--arguments <json>]`."""
'''

MAIN = '''

def refuse(e):
    """The run's refusal printed, or its failure as broken (`Broken`): its reason and the names it names, and, at a
    node, the node runs that already ran, the outcome and cost of each, their trace and their cost, as a finished
    run's final state holds them (r57); a request refused before any node runs holds none."""
    print(json.dumps({"outcome": e.outcome, "errors": [{"reason": e.reason, "names": e.names, "message": str(e)}],
                      **e.spent}, indent=2, default=str))
    print("%s: %s" % (e.outcome, e), file=sys.stderr)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", default="{}", help="the inputs an agent node is given and the objects the run's request names "
                        "({<kind>: <id>}), as JSON")
    parser.add_argument("--arguments", default="{}", help="{operation: [argument]} a script node is run with, as JSON")
    args = parser.parse_args()
    inputs = json.loads(args.inputs)
    try:
        requested(inputs)
        final = build().invoke({"inputs": inputs, "arguments": json.loads(args.arguments),
                                "cost": 0.0, "trace": []})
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
    return re.sub(r"^from spec_program_runtime\w* import (\([^)]*\)|.*)\n", "", text, flags=re.MULTILINE)


def source(root, program):
    """The program's source: its head, the runtime, its constants and its main."""
    lay = layout.located(root)
    runtime = "".join(body(m) for m in (spec_program_runtime_nodes, spec_program_runtime_fans,
                                        spec_program_runtime_inherits, spec_program_runtime_reads,
                                        spec_program_runtime_compare, spec_program_runtime))
    constants = ("\n\nPROGRAM = json.loads(%r)\nPROGRAMS = %r\nCONTEXT = %r\nPLUGIN = %r\n"
                 % (json.dumps(program), programs(root), str(lay.folder.resolve()), str(plugin_home.HOME)))
    return HEAD % program["entry"] + runtime.rstrip("\n") + "\n" + constants + MAIN

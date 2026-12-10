"""A graph's lines complete as a graph (graphs r66-r69, i1382, decision 0193): the routing decisions of the service of a
graph declaration's operation, each code its service lists with the requirement it takes, held against the
declaration's member requirements.

The routing decisions of a service (`listed`) are those its `route` operation lists: the command the CLI adapter
contract binds to `<service>.route` (`work batch route` of the batches service) run in the context folder with
`--lines` and the contract's JSON option, its program the contract's `[programs]` path from the context folder, each
entry of its reply's content a routing decision, its `decision` (the function, else its node, outcome and the
operation it reaches) and its `line`, the requirement it takes. A service with no route operation has no routing
decision. A route command that does not run, or whose reply is no envelope, is broken: its listing is what the check
stands on.

`gaps` gives each member requirement no routing decision takes (`unrouted`, r66) and each routing decision taking a
requirement the declaration does not hold (`unheld`, r67): the graph target names both in its notices
(spec_graph_render's); the langgraph target refuses such a graph, naming them (`refuse`, r68, r69)."""
import json
import subprocess
import sys

import adapter_cli
from plumbing import layout
from plumbing.shop_refused import Refused

UNROUTED = "requirement no routing decision takes"
UNHELD = "routing decision taking no member requirement"


def _named(entry):
    if entry.get("decision"):
        return str(entry["decision"])
    return "%s %s -> %s" % (entry.get("node"), entry.get("outcome") or "-", entry.get("reaches") or "exit")


def listed(root, operation):
    """[{decision, line}] of each routing decision the service of `operation` lists, in its order."""
    contract = adapter_cli.read(root)
    service = operation.rpartition(".")[0]
    bound = contract.operations.get("%s.route" % service) if contract else None
    if bound is None or not bound.command:
        return []
    words = bound.command.split()
    folder = layout.located(root).folder
    program = contract.programs.get(words[0])
    if program is None:
        raise RuntimeError("%s: the route command of %s names no program: %s" % (contract.path, service, words[0]))
    done = subprocess.run([sys.executable, str(folder / program), *words[1:], "--lines", contract.json],
                          capture_output=True, text=True, cwd=folder)
    try:
        said = json.loads(done.stdout)
    except ValueError:
        raise RuntimeError("the routing decisions of %s are not listed: %s" % (
            service, (done.stderr or done.stdout).strip() or "exit %d" % done.returncode)) from None
    if not isinstance(said, dict) or said.get("outcome") != "returned" or not isinstance(said.get("content"), list):
        raise RuntimeError("the routing decisions of %s are not listed: %s" % (service, said))
    return [{"decision": _named(e), "line": str(e.get("line"))} for e in said["content"] if isinstance(e, dict)]


def gaps(root, operation, members):
    """{unrouted: [requirement id], unheld: [{decision, line}]} of the graph declared for `operation`, whose member
    requirements are the ids `members`."""
    decisions = listed(root, operation)
    taken = {d["line"] for d in decisions}
    return {"unrouted": sorted(m for m in members if m not in taken),
            "unheld": [d for d in decisions if d["line"] not in members]}


def refuse(root, operation, members):
    """Refused (the langgraph target, r68, r69) when a member requirement no routing decision takes, naming each, or
    when a routing decision takes no member requirement, naming each with the requirement it takes."""
    found = gaps(root, operation, members)
    if found["unrouted"]:
        raise Refused("%s: %s" % (UNROUTED, ", ".join(found["unrouted"])), reason=UNROUTED,
                      names=found["unrouted"])
    if found["unheld"]:
        names = [n for d in found["unheld"] for n in (d["decision"], d["line"])]
        raise Refused("%s: %s" % (UNHELD, ", ".join("%s (%s)" % (d["decision"], d["line"]) for d in found["unheld"])),
                      reason=UNHELD, names=names)

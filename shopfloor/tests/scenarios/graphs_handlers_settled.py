"""features/graphs.feature's graph nodes of the langgraph target settled from the configuration (graphs r85-r94,
i1724): the node binding a Given's node binding is, which graphs_handlers_wrapped's compile writes into the graph
adapter contract (`binding`), and the settings file it writes beside it (`settings`); the Thens read the compiled
graph's node (`has`).

The binding is a plugin agent's, `AGENT` or the plugin agent the Givens say it has, its agent role the reviewer where
they say it has the reviewer, else `ROLE`, granting the agent tool `TOOL` where they say it grants one. The settings
file holds what the Givens say the node setting and the agent role have (`GIVEN`), and beside it values the graph node
must not take (`PASSED`): another role's, another operation's node setting and, where the node setting gives the
thing, its agent role's. So a graph node that takes the thing from the wrong place, or from none, is caught."""
import json
import sys

from plumbing import toml_edit

W = sys.modules["shop_work_queue_world"]
G = sys.modules[next(n for n, m in list(sys.modules.items())
                     if n.startswith("shop_handlers_") and getattr(m, "__file__", "").endswith("graphs_handlers.py"))]
ROLE, OTHER, REVIEWER = "fixer", "implementer", "reviewer"     # the binding's role, a role it is not, the reviewer's
AGENT, TOOL = "batch-implementer", "Read"     # the binding's plugin agent where the Givens give it none, its grant
GIVEN = {"agent model": "haiku", "agent effort": "max", "plugin agent": "trial-runner"}
PASSED = {"agent model": "sonnet", "agent effort": "low", "plugin agent": "pr-reviewer"}
KEYS = {"agent model": "model", "agent effort": "effort", "plugin agent": "agent"}     # a setting's and a node's keys


def mine(step):
    return G.mine(step) and "node binding" in G.world(step)["kinds"].values()


def of(w, subject):
    """The kinds of what each Given fact on a thing of the kind `subject` names."""
    kinds = w["kinds"]
    return {kinds.get(o) for s, t, o, pos in w["facts"] if pos and s is not None and kinds.get(s) == subject}


def table(given):
    return toml_edit.literal({KEYS[k]: v for k, v in given.items()})


def binding(step):
    """{operation: its binding's lines} of the node binding the Givens name, each thing they name bound to its value."""
    w = G.world(step)
    kinds, bound, has = w["kinds"], w["bound"], of(w, "node binding")
    [op] = [bound[o] for s, t, o, pos in w["facts"] if kinds.get(s) == "node binding" and kinds.get(o) == "operation"]
    values = {**GIVEN, "agent tool": TOOL, "reviewer": REVIEWER, "agent role": ROLE}
    bound.update({n: values[k] for n, k in kinds.items() if k in values})
    lines = ['agent = "%s"' % (GIVEN["plugin agent"] if "plugin agent" in has else AGENT),
             'role = "%s"' % (REVIEWER if "reviewer" in has else ROLE)]
    if "agent tool" in has:
        lines.append("allowed_tools = %s" % json.dumps([TOOL]))
    return {op: "".join(x + "\n" for x in lines)}


def settings(step, op, other):
    """The settings file's text: `OTHER`'s and the operation `other`'s node setting `PASSED`; the node setting of `op`
    what the Givens say it has; `ROLE` what they say it has where they say the file holds it, `PASSED` for each thing
    the node setting gives."""
    w = G.world(step)
    own = {k: GIVEN[k] for k in of(w, "node setting") if k in GIVEN}
    role = {k: GIVEN[k] for k in of(w, "agent role") if k in GIVEN} if any(
        pos and s is not None and t == "holds" and w["kinds"].get(o) == "agent role" for s, t, o, pos in w["facts"]) else {}
    role.update({k: PASSED[k] for k in own})
    rows = [("agents", OTHER, PASSED), ("agents", ROLE, role), ("nodes", other, PASSED), ("nodes", op, own)]
    return "".join("%s.%s = %s\n" % (kind, json.dumps(name), table(held)) for kind, name, held in rows if held)


def kind(w, step, name):
    """The kind of `name`: a Given's, else the step's noun phrase's (`the agent model a3`)."""
    np = next((n for n in step.nps if n.endswith(" " + name)), "")
    return w["kinds"].get(name) or np[len("the "):-len(name) - 1]


@W.local("ThenDoes")
def has(step):
    """`the graph node g2 has the agent tool a2` (among the tools its grants allow), `... the reviewer r1` (its agent
    role), `... the agent model a2`, the agent effort, the plugin agent (its own, as the compile settled it)."""
    w = G.world(step) if G.mine(step) else {}
    if not (mine(step) and step.term == "has" and len(step.names) == 2
            and w["kinds"].get(step.names[0]) == "graph node"):
        return False
    node, of_kind, want = G.node(step, step.names[0]), kind(w, step, step.names[1]), w["bound"][step.names[1]]
    if of_kind == "agent tool":
        assert want in ((node.get("grants") or {}).get("allowed tools") or []), (step.text, node)
    elif of_kind == "reviewer":
        assert node.get("role") == want, (step.text, node)
    else:
        assert node.get(KEYS[of_kind]) == want, (step.text, want, node)
    return None


@W.local("ThenK_A", "agent model")
def variant(step):
    """`the variant of the agent model a3 is `opus``: the agent model a3 is that variant, which the graph node's Then
    after it checks (r89)."""
    if not mine(step):
        return False
    G.world(step)["bound"][step.names[0]] = step.values[0].strip("`")
    return None

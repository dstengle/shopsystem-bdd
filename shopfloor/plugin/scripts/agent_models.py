"""What the delivery settings give the plugin's agents (i1224, i1459, batches r248-r252, shop r23, r25-r27, measurement
r17), in the form langgraph_choices says: `[agents] <role>`, the model that role's agent runs on, `implementer =
"haiku"`, or a table of any of its agent model, agent effort and plugin agent, and `[nodes."<service>.<operation>"]`, a
node setting, such a table for the graph node of one operation. A graph's node runs take all three (langgraph_choices);
the batch workflow and the measurement take each role's model (`models`), a role the settings give none on what the
plugin's agent definitions say (`DEFAULTS`: opus, the runner haiku).

`ROLE_OF`, the role of the agent a batch step dispatches (the judgement steps the judge's, a refused `finish task` the
fixer's, `fix task` the implementer's: its task's own agent merges a conflicting branch or amends an uncited commit,
i1239); `problems` and `node_problems`, the agent roles and the node settings outside the delivery settings form, each
named with what is wrong; `agent_nodes`, the operations a node setting can be of."""
from langgraph_choices import (
    VARIANTS,
    misfits,
    role_table,
    settings_held,
    settings_table,
    taken,
)
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused

DEFAULTS = {"implementer": "opus", "fixer": "opus", "reviewer": "opus", "shaper": "opus", "judge": "opus",
            "settler": "opus", "runner": "haiku"}
AGENT_ROLES = {"question-settler": "settler"}     # the role of a plugin agent whose node binding names none (i1815)
ROLE_OF = {"build task": "implementer", "fix finding": "fixer", "finish task": "fixer", "review change": "reviewer",
           "park item": "judge", "fix task": "implementer", "look at failure": "judge", "abandon batch": "judge",
           "prepare task": "judge", "submit batch": "judge"}
ROLE_FORM = "one of %s, or a table of any of model, effort and agent" % ", ".join(VARIANTS)
NODE_FORM = "a table of any of model, effort and agent"


def conforms(value):
    """Whether an agent role's setting value is in the delivery settings form."""
    return not misfits(role_table(value), plugin_home.HOME)


def node_conforms(value):
    """Whether a node setting's table is in the delivery settings form."""
    return not misfits(value, plugin_home.HOME)


def models(data):
    """{role: model} of every agent role: the settings' model where it conforms, else the role's default."""
    given = settings_table(data, "agents")
    return {role: taken(role_table(given.get(role)), plugin_home.HOME).get("model", model)
            for role, model in DEFAULTS.items()}


def read(root):
    """The settings file's data of `root`'s context, {} when it has none or it is no TOML."""
    return settings_held(layout.located(root).delivery)


def of_root(root):
    return models(read(root))


def agent_nodes(root):
    """The operations the graph adapter contract of `root` binds to a plugin agent; None when it cannot be read, which
    the compile refuses naming its line."""
    import langgraph_target  # which reads this module
    try:
        return [op for op, b in langgraph_target.contract(root)["nodes"].items() if b.get("agent")]
    except Refused:
        return None


def problems(data):
    """[(role, message)] of each agent role `[agents]` holds out of the form (shop r23, r25, r26); a key that is no
    agent role is no part of it."""
    return [(role, "the agent role %s is out of form: %s" % (role, "; ".join(why)))
            for role, given in settings_table(data, "agents").items()
            if role in DEFAULTS and (why := misfits(role_table(given), plugin_home.HOME))]


def node_problems(data, nodes):
    """[(operation, message)] of each node setting out of the form (shop r27): its table, or its operation none of
    `nodes`, the operations with an agent binding, where they are known."""
    held = data.get("nodes", {})
    if not isinstance(held, dict):
        return [("nodes", "[nodes] is no table of node settings")]
    out = []
    for op, given in held.items():
        why = misfits(given, plugin_home.HOME)
        if nodes is not None and op not in nodes:
            why.append("the graph adapter contract binds it to no plugin agent")
        if why:
            out.append((op, "the node setting of %s is out of form: %s" % (op, "; ".join(why))))
    return out

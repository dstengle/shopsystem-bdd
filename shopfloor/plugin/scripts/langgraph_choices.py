"""What an agent node of a graph runs with, its plugin agent, agent model and agent effort, read from the settings file
(decision 0200, graph-runner r30-r38, i1459), embedded in a program's source before langgraph_nodes' by
langgraph_source, so that a setting changed between two node runs of one run is the later one's and no choice is
compiled in. It is the one place that says the form of the three, which agent_models reads too.

An agent role, `[agents] <role>`, is a text, its agent model, or a table of any of `CHOICES`; a node setting,
`[nodes."<service>.<operation>"]`, is such a table, for that operation's node. Each of the three is taken on its own,
the node setting's first, then the agent role's, then the default: the node binding's agent, `DEFAULT_MODEL`, no effort
(`chosen_of`). A value out of its form (`misfits`) is as one not given, as is a whole settings file that is no TOML:
`shop work inspect` names it, and a node run keeps what it ran with."""
import os
import re
import tomllib

VARIANTS = ("haiku", "sonnet", "opus")
EFFORTS = ("low", "medium", "high", "xhigh", "max")     # claude -p's --effort
CHOICES = ("model", "effort", "agent")
DEFAULT_MODEL = "opus"


def misfit(name, value, plugin):
    """Why the value of one of the three is out of its form, as words, else None: a plugin agent is one the folder
    `plugin` holds a definition of."""
    if name == "agent":
        held = isinstance(value, str) and re.fullmatch(r"[\w-]+", value) and os.path.isfile(
            os.path.join(plugin, "agents", value + ".md"))
        return None if held else "the plugin agent %r is none the plugin has a definition of" % (value,)
    if name not in CHOICES:
        return "the key %r is none of %s" % (name, ", ".join(CHOICES))
    known = VARIANTS if name == "model" else EFFORTS
    return None if value in known else "the agent %s %r is none of %s" % (name, value, ", ".join(known))


def misfits(given, plugin):
    """Why a setting's table of the three is out of its form, each wrong part as words, empty when it conforms."""
    if not isinstance(given, dict) or not given:
        return ["%r is no table of any of %s" % (given, ", ".join(CHOICES))]
    return [why for k, v in given.items() if (why := misfit(k, v, plugin))]


def role_table(given):
    """An agent role's setting as a table of the three: a text, or any other value that is no table, is its model."""
    return given if isinstance(given, dict) else {"model": given}


def taken(given, plugin):
    """{name: value} of each of the three a setting's table gives in its form."""
    return {k: v for k, v in given.items() if not misfit(k, v, plugin)} if isinstance(given, dict) else {}


def settings_held(path):
    """The settings file's data, {} when there is none or it is no TOML."""
    try:
        with open(path, "rb") as f:
            return tomllib.load(f)
    except (OSError, tomllib.TOMLDecodeError, UnicodeDecodeError):
        return {}


def settings_table(data, name):
    found = data.get(name)
    return found if isinstance(found, dict) else {}


def chosen_of(node, data, plugin):
    """{agent, model, effort} the agent node `node` runs with, by the settings file's data: each the node setting's,
    else its agent role's, else the default, the model of a node with no agent role None, its agent definition's."""
    role, roles = node.get("role"), settings_table(data, "agents")
    return {"agent": node["invokes"]["plugin agent"], "model": DEFAULT_MODEL if role else None, "effort": None,
            **(taken(role_table(roles[role]), plugin) if role in roles else {}),
            **taken(settings_table(data, "nodes").get(node["operation"]), plugin)}

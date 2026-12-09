"""The agent prompt of a langgraph program's node and the node reply of its transitions (graphs r55, r56, i1287).

A transition carries the node reply of the node it leaves to the node it reaches (`reply`): {node, outcome}, the
operation of the node it leaves (the entry's, the run's request, when it leaves none) and the outcome it is taken on.
A node that invokes a plugin agent has an agent prompt of its own operation (`prompt`), never one prompt over the run's
inputs: {operation, referents, replies}, each referent the operation takes ({name, kind} of each parameter naming an
object of the domain model) and the node reply of each transition that reaches the node, so the runtime writes its
words from the objects those referents are bound to and what those nodes returned (spec_program_runtime_nodes'
`prompt`)."""


def reply(transition, entry):
    """The node reply a transition carries: the operation of the node it leaves and the outcome it is taken on."""
    return {"node": transition.get("leaves") or entry, "outcome": transition.get("outcome")}


def referents(model, operation):
    """{name, kind} of each parameter of `operation` that names an object of the domain model, in its order."""
    service, _, name = operation.rpartition(".")
    op = model.services[service].operation(name) if service in model.services else None
    return [{"name": p.name, "kind": p.targets[0]} for p in (op.parameters if op is not None else ())
            if p.type == "object" and p.targets]


def prompt(model, node, transitions, entry):
    """The agent prompt of a node that invokes a plugin agent, else None: its operation, the referents it takes and
    the node reply of each transition reaching it, each once."""
    if "plugin agent" not in (node.get("invokes") or {}):
        return None
    replies = []
    for t in (t for t in transitions if t.get("reaches") == node["operation"] and not t.get("exit")):
        if reply(t, entry) not in replies:
            replies.append(reply(t, entry))
    return {"operation": node["operation"], "referents": referents(model, node["operation"]), "replies": replies}

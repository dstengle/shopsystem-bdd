"""What a langgraph program's fan-out ranges over (graphs r54, r60, r61, i1286, i1291, i1294), embedded in the program's source
before spec_program_runtime's: the referents its line's trigger names bound to the objects the run's request names
(`triggered`), the trigger referents a fan-out holds that the request does not name (`unasked`, r60), how a refusal
names a fan-out (`called`, r61), and LangGraph's Send of one node run that takes a read object (`send`)."""
from spec_program_runtime_nodes import ident

UNASKED = "trigger referent the request does not name"
EMPTY = "fan-out with no read object"


def triggered(names, inputs, found, env):
    """`env` with each referent the line's trigger names that it does not bind yet (f1): the object of its kind the
    read bindings return whose id the run's request names (`inputs[<kind>]`), left unbound when it names none."""
    out = dict(env)
    for n in names or []:
        if n["ref"] not in out and inputs.get(n["kind"]) is not None:
            out[n["ref"]] = next((o for o in found.get(n["kind"], []) if ident(o) == ident(inputs[n["kind"]])), None)
    return out


def held(x):
    """The name of each referent a fan-out's box as data holds, in its body, scope and their atoms."""
    if isinstance(x, dict):
        if "ref" in x:
            yield x["ref"]
        for v in x.values():
            yield from held(v)
    elif isinstance(x, list):
        for v in x:
            yield from held(v)


def unasked(fan, names, inputs):
    """The kind of each referent the line's trigger names (`names`) that the fan-out's box holds and the run's request
    (`inputs[<kind>]`) does not name, so the fan-out is never read over every object of its kind (r60)."""
    inside = set(held(fan["logic"]))
    return [n["kind"] for n in names or [] if n["ref"] in inside and n["ref"] != fan["ref"]
            and inputs.get(n["kind"]) is None]


def called(fan):
    """The fan-out as a refusal names it: `every <kind>` of the objects it ranges over (r61)."""
    return "every %s" % fan["kind"]


def send(node, state, takes):
    """A run of the node `node` that takes the read object `takes` ({kind, object}): LangGraph's Send of it."""
    from langgraph.types import Send
    return Send(node, {"inputs": state.get("inputs") or {}, "arguments": state.get("arguments") or {},
                       "takes": takes, "replies": state.get("replies") or {}})

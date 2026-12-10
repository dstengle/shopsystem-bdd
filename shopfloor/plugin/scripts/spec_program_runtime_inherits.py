"""What a graph transition that inherits a shared referent binds it to (graph-runner r14, r15, graphs r64, i1332),
embedded in a langgraph program's source before spec_program_runtime's: a shared referent of a kind the graph's
operation does not take is bound to the read object of its kind that the node run of the node the transition leaves
took, as the read bindings return it, never to what the run's request names nor to any object of its kind
(`inherited`); a node run that took none of its kind binds it to nothing, so no precondition holds of it."""
from spec_program_runtime_nodes import ident


def inherited(inherits, last, found):
    """{ref: object} of each shared referent the transition inherits (`inherits`, [{ref, kind}]): the object of its
    kind the read bindings return (`found`) that is the read object the node run it leaves took (`last["takes"]`),
    that read object itself where they return none, None where that run took no read object of its kind."""
    took = (last or {}).get("takes") or {}
    out = {}
    for b in inherits or []:
        obj = took.get("object") if took.get("kind") == b["kind"] else None
        out[b["ref"]] = None if obj is None else next(
            (o for o in found.get(b["kind"], []) if ident(o) == ident(obj)), obj)
    return out

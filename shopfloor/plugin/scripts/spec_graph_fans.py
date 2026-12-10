"""A graph transition's fan-outs (graphs r65, i1344): of a member line whose response requests the operation the
transition reaches of every thing of a kind (fan-out-request, i1231), the request run once for each thing that meets
the line's restrictions, held as {ref, kind, restrictions}: the `every` box's referent, its kind, and each condition
of its body as the logical form prints it (`priority(x4) = `high``), one of each "whose" clause of "every note whose
priority is `high` and whose status is `draft`" (rc-whose-and). The graph runner runs the node the transition
reaches for a thing only when it meets every restriction (graph-runner r16, r17); the LangGraph adapter's fan-out
holds the same box as data (spec_program_flow's `fan_outs`)."""
import spec_lf
import spec_program_flow
from spec_lf_core import Box


def restriction(x):
    """One condition of a fan-out's box as the logical form prints it, a box (a "whose ... is not") on one line."""
    if isinstance(x, Box):
        return " ".join(line.strip() for line in spec_lf.box(x, 0))
    return spec_lf.atom(x)


def fan_outs(line, operation):
    """{ref, kind, restrictions} of each fan-out of the line's transition that reaches the node of `operation`."""
    return [{"ref": x.name, "kind": x.kind, "restrictions": [restriction(c) for c in box.body]}
            for x, box in spec_program_flow.fanning(line, operation)]

"""What a reply returned or refused with, in the logical form (reply-result, i1228; design-decision 0186): a reply
trigger said with "and returns a K" after complete or return, or "with a K" after refuse (spec_rgl_ops' `results`,
`rr_Returns` and `rr_With`, over a thing's noun phrase), keeps the K as a referent x of the trigger with `result(r,
x)`, r the replied request the reply's act is on (spec_lf_request's `replied`). x is read after the reply, as any
noun phrase is: R2 binds "the K" after it to x, so a While or a relative clause of the line reads what the reply
gave, never the request the trigger makes.

The K must be of a kind an outcome of the replied request's operation yields (`yields`): a done or returned outcome
the thing its arrow names (`returned → the batch step`), a refusal each of its reasons (`refused: open question`). A
line whose K no outcome yields, or whose reply is no complete, return or refuse of a request to V, is refused naming
the reply result.
"""
import re

import spec_lf_np as nps
import spec_lf_request
from spec_lf_core import Atom, Ref

WORD = "result"
VERBS = {"Returns": ("complete", "return"), "With": ("refuse",)}
OUTCOMES = {"Returns": ("done", "returned"), "With": ("refused",)}


def form_of(name):
    """"Returns" or "With" of a reply-result trigger's fun (`rr_<form>`), else None."""
    return name[len("rr_"):] if name in ("rr_Returns", "rr_With") else None


def heads(phrase):
    """The things an outcome's phrase names: "the release and every pending upgrade step" -> release, pending
    upgrade step."""
    out = []
    for part in re.split(r"\s+and\s+|\s*,\s*", phrase):
        head = re.sub(r"\s*\(.*\)$", "", re.sub(r"^(?:the|each|every|a|an)\s+", "", part.strip())).strip()
        if head:
            out.append(head)
    return out


def yields(vocab, op, form):
    """The things the outcomes of operation `op` yield that the reply `form` says."""
    operation = vocab.operations.get(op)
    out = []
    for o in operation.outcomes if operation is not None else ():
        if o.kind in OUTCOMES[form]:
            out += list(o.reasons) if o.kind == "refused" else heads(o.phrase)
    return out


def _reply(conds, form):
    """(the replied request's referent, its operation) the reply's act is on, or None."""
    requests = {c.args[0]: c.args[1] for c in conds if isinstance(c, Atom) and c.pred == spec_lf_request.PRED
                and isinstance(c.args[0], Ref)}
    for c in conds:
        if isinstance(c, Atom) and c.pred == "event" and c.args[1] in VERBS[form]:
            on = next((r[1] for r in c.args[3] if r[0] == "object"), None)
            if on in requests:
                return on, requests[on]
    return None


def said(st, kind):
    return 'the reply result "%s"' % nps.spec_lf_read.article(nps.spec_lf_read.noun(st, kind))


def trigger(st, tree, clause):
    """(referents, conditions) of a reply-result trigger: the reply's clause (`clause`, spec_lf_clause's), then its
    result x with `result(r, x)`."""
    a = nps.args(tree)
    form = form_of(nps.fun(tree))
    refs, conds = clause(st, nps.np(st, a[0]), a[1], False)
    thing = nps.np(st, a[2])
    kind = getattr(getattr(thing, "ref", None), "kind", "thing")
    found = _reply(conds, form)
    if found is None:
        raise ValueError("%s follows no %s of a request to V a thing" % (said(st, kind), " or ".join(VERBS[form])))
    request, op = found
    given = yields(st.vocab, op, form)
    if not any(kind in st.vocab.ancestors(y) or kind == y for y in given):
        raise ValueError("no %s outcome of the operation %s yields %s: say what one of them yields" % (
            " or ".join(OUTCOMES[form]), op, said(st, kind)))
    more, also = st.apply([thing], lambda r: Atom("rel", (WORD, request, r[0])))
    return refs + more, conds + also

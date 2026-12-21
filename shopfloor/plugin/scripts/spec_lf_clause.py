"""The clauses of grammar 4 in the logical form (the CNL 4 design, call 8; I11a): the rule (Where, While, the trigger,
the responses), each condition, trigger and act a clause over a verb phrase, one translation per template.

A frame's verb phrase is an `event` atom for an action verb and a `state` atom for a state verb, its roles the
subject and each kind of the frame by the words before it (`object` when there are none), the frame's fixed words at
its end a role of their own ("successfully"), its sense the entry's place among the entries of its word; in a trigger,
a verb naming an operation is a request with the parameters the line says, and so is a response's act of it with its
parameters (spec_lf_request, response-request); a row's
"has" and "holds" are `rel` atoms; a verb phrase with a gap is the same atom with the gap's referent in its role. A
negated clause puts all but its subject under `not`.

The form's modality (I17) is the line's: `shall` for an obligation, `may` for a permission (a doer's `May`), and
`always` or `never` for a necessity, a line of no trigger whose one clause (`Nec`) is its part `holds`, read as a
While clause is (any K). A line that says both "shall" and "may", or "may not", is noted for spec_lf_read to refuse.
"""
import spec_lf_core as core
import spec_lf_exist
import spec_lf_member
import spec_lf_np as nps
import spec_lf_number
import spec_lf_option
import spec_lf_order
import spec_lf_read
import spec_lf_reply
import spec_lf_request
import spec_lf_set
import spec_lf_time
import spec_lf_values
from spec_lf_core import Atom, Box, NPList

ORIGIN = {"where": "while", "while": "while", "when": "trigger", "if": "trigger", "response": "response",
          "holds": "while"}
MODALITY = {"Shall": "shall", "May": "may", "MAlways": "always", "MNever": "never"}


def sense(st, n):
    """The place of verb n's entry among the entries of its word."""
    v = st.names.verbs[n]
    return sum(1 for m, w in st.names.verbs.items() if m <= n and w.term.term == v.term.term)


def frame_atom(st, n, m, slots):
    """The atom of frame m of verb n, `slots` the referent of each kind of the frame in order."""
    v = st.names.verbs[n]
    _actor(st, v, m, slots[0])
    roles, it = [("subject", slots[0])], iter(slots[1:])
    for words, kind in v.frames[m - 1][1]:
        x = next(it) if kind is not None else None
        for y in (x if isinstance(x, tuple) else (x,)):     # every option of a run's slot (b240)
            roles.append((" ".join(words) or "object", y) if kind is not None else (" ".join(words),))
    if v.aspect == "action":
        e = st.event()
        return spec_lf_request.frame(st, n, e, v.term.term, sense(st, n), tuple(roles)) or \
            Atom("event", (e, v.term.term, sense(st, n), tuple(roles)))
    return Atom("state", (v.term.term, sense(st, n), tuple(roles)))


def _actor(st, v, m, subject):
    """A frame whose subject is an actor takes that actor alone (b847), or a referent of a kind it is of: any other
    subject is no translation, so a line reads by the frame that takes it ("the notes service shall return every
    note" by the request pack's return beside the context's "the person returns <note>")."""
    actor = v.actors[m - 1] if m <= len(getattr(v, "actors", ())) else ""
    if not actor or not isinstance(subject, core.Ref):
        return
    vocab = st.vocab
    one = vocab.elements.get(actor, actor)     # two terms of one element one actor (b544)
    if (vocab.elements.get(subject.value, subject.value) == one if subject.origin == "constant"
            else subject.kind in vocab.ancestors(dict(vocab.actors).get(actor))):
        return
    raise ValueError("no translation of %s as the subject of the frame \"%s\", whose subject is %s" % (
        subject.value or "a " + subject.kind, v.texts[m - 1], actor))


def numbers(name, count):
    return [int(x) for x in name.rsplit("_", count)[1:]]


def vp(st, tree):
    """(the verb phrase's noun phrases, build(subject, their referents) -> its atom)."""
    name, a = nps.fun(tree), nps.args(tree)
    row, suffix = st.names.row(name)
    if suffix in ("Has", "Holds"):
        return [nps.np(st, a[0])], lambda s, r: Atom("rel", (row[1], r[0], s))
    member = spec_lf_member.vp(st, tree, nps)     # is-in, holds-exactly, "holds nothing" (b274)
    if member is not None:
        return member
    request = spec_lf_request.vp(st, tree, nps, frame_atom)     # an operation with its parameters (§5.1)
    if request is not None:
        return request
    if name.startswith("e_"):
        n, m = numbers(name, 2)
        found = spec_lf_option.together(st, n, m, [nps.np(st, x) for x in a])     # a run's options (b240)
        return found, lambda s, r: frame_atom(st, n, m, [s] + list(r))
    return spec_lf_exist.vp(name) or spec_lf_set.vp(st, tree, nps.owner) or _unknown(tree)


def _unknown(tree):
    raise nps.unknown(tree)


def gap(st, tree):
    """(the noun phrases of a verb phrase with a gap, build(subject, the gap's referent, their referents))."""
    name, a = nps.fun(tree), nps.args(tree)
    row, suffix = st.names.row(name)
    if suffix == "Gap":
        return [], lambda s, g, r: Atom("rel", (row[1], g, s))
    if not name.startswith("g_"):
        raise nps.unknown(tree)
    n, m, k = numbers(name, 3)
    pieces = st.names.verbs[n].frames[m - 1][1]
    slots = [i for i, (_, kind) in enumerate(pieces) if kind is not None]
    gaps = ([0] if slots[0] == 0 else []) + ([slots[-1]] if 0 < slots[-1] == len(pieces) - 1 else [])
    at = slots.index(gaps[k - 1])

    def build(s, g, r):
        r = list(r)
        return frame_atom(st, n, m, [s] + r[:at] + [g] + r[at:])
    return [nps.np(st, x) for x in a], build


def subject_of(np):
    return np.members[0].ref if isinstance(np, NPList) else np.ref


def clause(st, subject, vptree, neg):
    """(referents, conditions) of a clause: its subject's noun phrase (translated) and its verb phrase's tree."""
    saved, st.subject = st.subject, subject_of(subject)
    args, build = vp(st, vptree)
    st.subject = saved
    if neg:
        spec_lf_read.negated(st, subject_of(subject), args, vptree)     # R4
    refs, conds = st.apply([subject] + args, lambda r: build(r[0], r[1:]), 1 if neg else None)
    return refs, spec_lf_request.expand(conds)


def gapped(st, ref, subject, gaptree, neg):
    """(referents, conditions) of an object relative clause on `ref`: "a stage that sessions follow"."""
    saved, st.subject = st.subject, subject_of(subject)
    args, build = gap(st, gaptree)
    st.subject = saved
    if neg:
        spec_lf_read.negated(st, subject_of(subject), args, gaptree)    # R4
    return st.apply([subject] + args, lambda r: build(r[0], ref, r[1:]), 1 if neg else None)


def cond(st, tree):
    name, a = nps.fun(tree), nps.args(tree)
    if name in ("OneCond", "AndCond", "OrCond"):
        first = cond(st, a[0])
        if name == "OneCond":
            return first
        if name == "AndCond":
            rest = cond(st, a[1])
            return first[0] + rest[0], first[1] + rest[1]
        cases = [core.part("case", *first)]
        st.close(cases)                 # R2: the first case gives nothing to the second
        cases.append(core.part("case", *cond(st, a[1])))
        st.close(cases)
        return [], [Box("or", (), tuple(cases))]
    st.saying = tree
    rest = st.names.kind(name)[1]
    if rest == "Holds":
        return clause(st, nps.np(st, a[1]), a[2], a[0] == "PNeg")
    t, rest = st.names.attr(name)
    if t is not None and (rest == "IsOf" or rest.endswith("_Is")):
        x = nps.owner(st, a[1]) if rest == "IsOf" else nps.np(st, a[1])
        value = st.names.value(nps.fun(a[2]))
        return st.apply([x], lambda r: Atom("attr", (r[0], t.term, value)), 1 if a[0] == "PNeg" else None)
    valued = spec_lf_values.cond(st, t, rest, a) if t is not None else None     # one of, none of, has no (b240)
    if valued is not None:
        return valued
    ordered = spec_lf_order.cond(st, t, rest, a) if t is not None else None     # after, before (b240)
    if ordered is not None:
        return ordered
    counted = spec_lf_number.cond(st, tree)     # the number of Ks is more than n (b240)
    if counted is not None:
        return counted
    timed = spec_lf_time.cond(st, tree)     # after, before, within the last, the perfect (I16)
    if timed is not None:
        return timed
    raise nps.unknown(tree)


def response(st, tree):
    name, a = nps.fun(tree), nps.args(tree)
    if name in ("OneResp", "AndResp"):
        first = response(st, a[0])
        rest = response(st, a[1]) if name == "AndResp" else ([], [])
        return first[0] + rest[0], first[1] + rest[1]
    said = st.names.kind(name)[1]
    if said not in ("Shall", "May"):
        raise nps.unknown(tree)
    modal(st, MODALITY[said])
    doer, refs, conds, acts = nps.np(st, a[0]), [], [], a[1]
    while True:
        act_name, act = nps.fun(acts), nps.args(acts)
        one = act[0]
        if said == "May" and nps.args(one)[0] == "PNeg":
            spec_lf_read.note(st, 'the line says "may not", which reads as "is not allowed to" and as "is allowed not '
                                  'to": say "shall not", or say what it may do')
        st.saying = one
        r, c = clause(st, doer, nps.args(one)[1], nps.args(one)[0] == "PNeg")
        refs, conds = refs + r, conds + c
        if act_name.endswith("_OneAct"):
            return refs, conds
        acts = act[1]


def modal(st, modality):
    """The line's modality, noted when a response says another than an earlier one."""
    if st.modality not in (None, modality):
        spec_lf_read.note(st, 'the line says both "%s" and "%s": say each in a line of its own' % (st.modality, modality))
    st.modality = st.modality or modality


def necessity(st, tree):
    """(referents, conditions) of a necessity's one clause: "a session always follows a stage"."""
    a, st.saying = nps.args(tree), tree
    if st.names.kind(nps.fun(tree))[1] != "Nec":
        raise nps.unknown(tree)
    modal(st, MODALITY[a[0]])
    known = set(st.refs)
    subject = nps.np(st, a[1])
    imaged = set(st.images.values())
    refs, conds = clause(st, subject, a[2], False)
    st.given = given(st, subject, known, imaged, conds)
    return refs, conds


def given(st, subject, known, imaged, conds):
    """The referents and the conditions of a necessity's clause that are of any K, not of some K, as a box `given`:
    its subject's, and each functional image's made after the images `imaged` ("the file of the worktree"), of a thing
    given or `known` before the clause (spec_lf_invariant, b542)."""
    refs, own = introduced(subject)
    later = [(x, r) for (_, x), r in st.images.items() if r not in imaged]
    more = True
    while more:
        more = [r for x, r in later if r not in refs and (x in refs or x in known or x.origin not in core.ORIGINS[:3])]
        refs = refs + more
        own = own + [c for c in conds if isinstance(c, Atom) and c.pred == "rel" and c.args[1] in more]
    return core.part("given", refs, own)


def introduced(np):
    """(the referents a noun phrase introduces, the conditions it puts on them), its members' and nested ones' too."""
    many = isinstance(np, NPList)
    refs, conds = ([], []) if many else (([np.ref] if np.new else []) + list(np.inner), list(np.restr))
    for p in np.members if many else np.deps:
        r, c = introduced(p)
        refs, conds = refs + r, conds + c
    return refs, conds


def rule(st, tree):
    """The Form of a requirement's tree."""
    name, a = nps.fun(tree), nps.args(tree)
    parts = []

    def read(op, fn, sub):
        st.origin = ORIGIN[op]
        parts.append(core.part(op, *fn(st, sub)))
    pre = a[0]
    if nps.fun(pre) in ("While", "Where"):
        read(nps.fun(pre).lower(), cond, nps.args(pre)[0])
    elif nps.fun(pre) == "WhereWhile":
        read("where", cond, nps.args(pre)[0])
        read("while", cond, nps.args(pre)[1])
    if name in ("When", "If"):
        trig = st.saying = a[1]
        if spec_lf_reply.form_of(nps.fun(trig)):     # what the reply returned or refused with (i1228)
            read(name.lower(), lambda s, t: spec_lf_reply.trigger(s, t, clause), trig)
        elif st.names.kind(nps.fun(trig))[1] not in ("Event", "Request"):
            raise nps.unknown(trig)
        else:
            read(name.lower(), lambda s, t: clause(s, nps.np(s, nps.args(t)[0]), nps.args(t)[1], False), trig)
    read("holds" if name == "Necessary" else "response", necessity if name == "Necessary" else response, a[-1])
    fixed = tuple(r for r in st.refs if r.origin not in core.ORIGINS[:3])
    return core.Form(st.modality, fixed, tuple(parts), st.given)

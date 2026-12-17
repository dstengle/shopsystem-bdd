"""`features generate`'s scenario of a codified-2 group (the CNL 4 design, I14a): its example data, then its
requirements' steps read off their logical forms by spec_steps4 and written in the step grammar 4 (spec_rgl_steps),
each step of one reading under its keyword, a code named before its kind's noun where it reads two ways bare
(spec_steps4_code, b733), each Then a universal condition entails left out with a comment naming it (`entailed`).

An act is entailed when spec_entail answers it forced and a universal condition is among its premises; the comment
names each such condition, and the definition of refuse when the condition's trigger is a refusal and the line's is
not (the CLI pack's bridge: an error exit on a run is a refusal). Other lines that entail it are `model logic`'s L8,
not the generator's: their Then stays. A group with a construct no step words is skipped, as features_generate skips
one of codified-1.
"""
import sys

import spec_entail
import spec_language
import spec_lf
import spec_read_given
import spec_rgl_steps
import spec_steps4
import spec_steps4_code
import spec_steps4_invariant
from spec_solve_pairs import order

ALLOWED = {"given": ("SCond", "_Given", "_HoldsBlock", "_HoldsText")}
_entailed, _asks = {}, {}


class GenerateError(Exception):
    """A codified-2 group that cannot be written: an example line that is no Given of the step grammar 4; or a derived
    requirement that does not parse."""


def entailed(root, ctx):
    """{requirement id: {act number: the premises that entail it, in words}}, once per context read."""
    if id(ctx) in _entailed:
        return _entailed[id(ctx)][1]
    facts = list(ctx.domain) + [f for s in ctx.statements for f in ctx.facts[s.id]]
    bridge = spec_entail.refuse_defined(root)
    universal = {s.id for s in ctx.statements if s.capability is None}
    refusers = {s.id for s in ctx.statements if any(",does,e_refuse," in f for f in ctx.facts[s.id]
                                                    if f.startswith("trig("))}
    out = {}
    for (line, act), premises in spec_entail.entailed(facts, bridge, among=universal).items():
        said = [u + (" through the definition of refuse" if bridge and u in refusers and line not in refusers else "")
                for u in sorted(set(premises) & universal, key=order)]
        if said:
            out.setdefault(line, {})[int(act)] = " and ".join(said)
    _entailed[id(ctx)] = (ctx, out)
    return out


def asks(vocab, ctx):
    """{operation id: the doer of the first of the context's lines whose response requests it (response-request)},
    once per context read: the requester a reply trigger's scenario names (b728)."""
    if id(ctx) not in _asks:
        forms = []
        for s in ctx.statements:
            try:
                forms.append(spec_lf.form(vocab, s.tree))
            except (spec_steps4.TraceError, ValueError):
                continue
        _asks[id(ctx)] = (ctx, spec_steps4.request.asking(vocab, forms))
    return _asks[id(ctx)][1]


def _example(root, gid, group):
    """The (keyword, text, block) lines of a group's example data, each a Given of the step grammar 4."""
    out = []
    for text, block in group.given:
        if not spec_read_given.example(text, block):
            print("features generate: %s: the given line %r is not example data; left out" % (gid, text),
                  file=sys.stderr)
            continue
        try:
            trees = [t for t in spec_rgl_steps.trees(root, text) if t[0].endswith(ALLOWED["given"])]
        except spec_rgl_steps.StepError as err:
            raise GenerateError("%s: the given line %s" % (gid, err))
        if not trees:
            raise GenerateError("%s: the given line %r is no Given" % (gid, text))
        out.append(("given", spec_rgl_steps.text(spec_rgl_steps.load(root)[1], trees[0]), block))
    return out


def lines(root, ctx, cap, group, skipped=None):
    """The (keyword, text, block) lines of each scenario of a codified-2 group (a comment's keyword "#"), one a case of
    its `or` boxes (spec_steps4's `cases`), or None for a group with a construct no step words (its reason kept in
    `skipped`, by group id, when given)."""
    gid = "%s#%s" % (cap.name, group.id)
    mine = [s for s in ctx.statements if s.group == gid]
    if not mine:
        return None
    found = _worded(root, ctx, gid, [(s.id, s.tree) for s in mine], skipped)
    if not found:
        return None
    example = _example(root, gid, group)
    return [example + [(k, t, None) for k, t in steps] for steps in found]


def derived(root, ctx, requirement, skipped=None):
    """`lines` of a requirement an aggregate's structure gives (spec_derive's Derived, i1600), which has no example data."""
    parsed = spec_language.parse(root, requirement.text)
    if parsed.tree is None:
        raise GenerateError("%s: %s" % (requirement.name, parsed.refusal))
    found = _worded(root, ctx, requirement.name, [(requirement.name, parsed.tree)], skipped)
    return found and [[(k, t, None) for k, t in steps] for steps in found]


def _worded(root, ctx, gid, trees, skipped):
    """The (keyword, text) steps of each scenario of the parsed requirements `trees`, (id, tree) each, of the group or
    the derived requirement `gid`; None where none is worded (`lines`)."""
    vocab, gram = spec_rgl_steps.load(root)
    try:
        read = [(i, spec_lf.form(vocab, tree)) for i, tree in trees]
        # a permission obliges nothing, and a necessity's scenario waits on its decision's route (I17): neither has a
        # step, and a group of only such lines has no scenario, as a logic-only group of codified-1 (D9); but an
        # invariant that holds every thing of a thing is checked by a world of it (spec_steps4_invariant, i1702)
        forms = [(i, f) for i, f in read if f.modality == "shall" or spec_steps4_invariant.mine(f)]
        if not forms:     # a group of necessities no world checks: spec check's v_s3, which readiness names (i1702)
            if skipped is not None and any(f.modality in ("always", "never") for _, f in read):
                skipped[gid] = "; ".join("%s uses `always-never`, which no step words: v_s3" % i for i, f in read
                                         if f.modality in ("always", "never"))
            return None
        found = spec_steps4.cases(vocab, forms, entailed(root, ctx), asks(vocab, ctx))
        codes = spec_steps4_code.kinds(forms)     # a step of one reading, its codes named where need be (b733)
        return [[(k, t if k == "#" else spec_steps4_code.one(root, vocab, gram, k, t, codes)) for k, t in steps]
                for steps in found]
    except (spec_steps4.TraceError, ValueError) as err:
        print("features generate: %s: no scenario: %s" % (gid, err), file=sys.stderr)
        if skipped is not None:
            skipped[gid] = str(err)
        return None

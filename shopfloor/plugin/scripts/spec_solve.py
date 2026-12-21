"""`model logic` (design-r3 §6): the codified spec's requirements and universal conditions checked together, by one
brave clingo solve of the context's facts (`spec_context`, read once) and the fixed meta-encoding `grammar/check.lp`.
The shown atoms are the findings:

  L0  the check did not finish within LIMIT seconds; the findings so far are listed. Or the solve is unsatisfiable
      (check.lp has no model of the facts), naming the capabilities checked. (error)
  L1  `clash(A,B,Why)`: A and B fire on one trigger in one consistent pre-state and demand opposite things, or
      `clash(A,A,self)`: A contradicts itself. Its text has the merged pre-state of one witness, from one normal
      solve of check.lp's part `witness` for every pair (spec_solve_pairs). A pre-state that breaks an invariant, a
      line of always or never, is none, unless one of the two says the broken state by itself; and two invariants that
      cannot both hold, `contra(I,J)`, are an L1 (spec_solve_invariant, b542). (error)
  L2  two statements whose grammar 4 trees are equal: a tree is one meaning already (spec_meaning); or `repeats(R)`:
      R says one restriction twice, which holds exactly says once (spec_solve_pairs, i1635). (warning)
  L3  `bad_set`: a set no transition allows. (error)
  L4  `unreachable`: a value a pre-state needs that no transition path reaches. (warning)
  L5  `lint`: an untriggered positive event obligation, with the requirements that react to its event. (warning)
  L6  `maybe(A,B,Why,C)`: a clash whose every witness depends on the prose condition C (one side says C of a thing
      the other says more of); defining C in the controlled language decides it. (warning)
  L7  `forbid(A,B)`: a "shall not" line forbids what a "may" line permits, on one trigger (or none) in one
      consistent pre-state (I17). (warning)
  L8  a requirement each of whose Thens other requirements entail, each named with its premises (spec_entail). (warning)
  L9  a requirement that relates a thing to itself or compares a value with itself, its words (spec_solve_self). (warning)
  aside `coded(A,B)` never `fit(A,B)`: a pair that shares a code no unification keeps one thing, set aside alone,
      every other pair's findings kept. (warning)

`run(root, capability=None, extra=None)` gives the findings (`capability` a capability's name, or a requirement's id
`<capability>#r<n>`: the findings that name it), `unread` the requirements in the same scope that the check has no
translation of (spec_context's `refused`, b272), `report(findings, as_json, unread)` their text and exit code: each
unread requirement printed by its id with what it has no translation of, and never `no findings` while one is unread;
the exit stays the findings'.
"""
import json
from collections import Counter, defaultdict

import clingo
import spec_context
import spec_entail
import spec_findings
import spec_solve_invariant
import spec_solve_pairs
import spec_solve_precedence
import spec_solve_self
from plumbing import plugin_home
from spec_lf_core import split
from spec_solve_pairs import Finding
from spec_solve_pairs import order as _order

ERRORS = ("L0", "L1", "L3")
LIMIT = 20.0
CHECK = plugin_home.GRAMMAR / "check.lp"


def _ground(program):
    ctl = clingo.Control(["--warn=none"])
    ctl.add("base", [], program)
    ctl.ground([("base", [])])
    return ctl


def _solve(ctl, limit, brave=True):
    """(the shown atoms of the last model, sorted; whether the solve finished within `limit` seconds; whether it
    found a model, or did not finish) of a grounded program. Brave, the last model holds every atom some model has;
    past the limit, the atoms found so far. A brave solve decides the shown atoms first, and true, so few models reach
    them all; the solver's heuristic is put back after it, for a pair's witness is solved on the same control."""
    ctl.configuration.solve.enum_mode = "brave" if brave else "auto"
    ctl.configuration.solve.models = 0 if brave else 1
    solver = ctl.configuration.solver
    before = solver.heuristic, solver.dom_mod
    if brave:
        solver.heuristic, solver.dom_mod = "domain", "true,show"
    last = []

    def model(m):
        last[:] = [str(s) for s in m.symbols(shown=True)]
    try:
        with ctl.solve(on_model=model, async_=True) as handle:
            done = handle.wait(limit)
            if not done:
                handle.cancel()
            sat = not done or not handle.get().unsatisfiable
    finally:
        solver.heuristic, solver.dom_mod = before
    return sorted(last), done, sat


def solve(program, limit, brave=True):
    """`_solve` of `program`, grounded: its atoms and whether it finished."""
    return _solve(_ground(program), limit, brave)[:2]


def l2(statements, scope):
    seen = defaultdict(list)
    for s in statements:
        seen[s.tree].append(s)
    out = []
    for same in seen.values():
        if len(same) > 1 and any(s.capability in scope for s in same):
            ids = sorted((s.id for s in same), key=_order)
            out.append(Finding("L2", ids, "%s say the same thing" % " and ".join(ids)))
    return out


def _findings(ctl, words, atoms):
    syms = [clingo.parse_term(a) for a in atoms]
    args = defaultdict(list)
    for sym in syms:
        args[sym.name].append([s.string if s.type == clingo.SymbolType.String else s for s in sym.arguments])
    out = spec_solve_pairs.clashes(ctl, lambda c: _solve(c, LIMIT, brave=False)[0], words,
                                   [(a, b, str(w)) for a, b, w in args["clash"]],
                                   [(a, b, str(w), c) for a, b, w, c in args["maybe"]])
    out += spec_solve_invariant.findings(args["contra"]) + spec_solve_pairs.aside(args["coded"], args["fit"])
    seen = set()
    for code, name, write in (("L3", "bad_set", words.bad_set), ("L4", "unreachable", words.unreachable)):
        for r, *rest in args[name]:
            finding = Finding(code, [split(r)], write(split(r), *rest))
            if (code, finding.text) not in seen:
                seen.add((code, finding.text))
                out.append(finding)
    for a, b in args["forbid"]:     # L7 (I17): a "shall not" line that forbids what a "may" line permits
        out.append(Finding("L7", sorted({split(a), split(b)}, key=_order), words.forbid(a, b)))
    lints = defaultdict(set)
    for r, e, t in args["lint"]:
        lints[(r, e)] |= set() if isinstance(t, clingo.Symbol) else {split(t)}
    done = set()
    for (r, e), reactors in sorted(lints.items(), key=lambda kv: (_order(split(kv[0][0])), str(kv[0]))):
        reactors = sorted(reactors, key=_order)
        finding = Finding("L5", [split(r)] + reactors, words.lint(r, e, reactors))
        if (finding.ids[0], str(e)) not in done:
            done.add((finding.ids[0], str(e)))
            out.append(finding)
    return out


def _names(finding, scope):
    return any(i.rpartition("#")[0] in scope for i in finding.ids)


def run(root, capability=None, extra=None, entail=True):
    """The findings of the codified capabilities of the context at `root`, with drafted capability files `extra` laid
    over it (a draft replacing the capability of its name). The solve is always the whole context; `capability`
    keeps the findings that name one of its requirements; a requirement's id, those that name it. With `entail`
    false, no L2, L8 or L9 (the readiness bar's, decision 0112). The pairs an If line decides in that scope ride
    beside them (spec_solve_precedence, i1298)."""
    requirement = capability if capability and "#" in capability else None
    capability = capability.rpartition("#")[0] if requirement else capability
    ctx = spec_context.load(root, extra or ())
    facts = [f for s in ctx.statements for f in ctx.facts[s.id]]
    program = "\n".join(ctx.domain + facts + [spec_solve_invariant.program(ctx.invariants), CHECK.read_text()])
    ctl = _ground(program)
    atoms, done, sat = _solve(ctl, LIMIT)
    found = _findings(ctl, spec_findings.Words(root, ctx), atoms)
    scope = set(ctx.caps) if capability is None else {capability} & set(ctx.caps)
    if capability is not None:
        found = [f for f in found if _names(f, scope)]
    if entail:
        found += l2(ctx.statements, scope) + [f for f in spec_solve_pairs.repeats(atoms) if _names(f, scope)]
        found += spec_entail.findings(root, ctx, scope) + spec_solve_self.findings(root, ctx, scope)
    if requirement is not None:
        found = [f for f in found if f.code == "L0" or requirement in {split(i) for i in f.ids}]
    if not done and scope:
        found.append(Finding("L0", [], "the check did not finish in %d s; the findings so far are listed" % LIMIT))
    if not sat and scope:
        found.append(Finding("L0", [], "the check of %s is unsatisfiable: grammar/check.lp has no model of its facts, "
                             "so no finding of it can be listed" % ", ".join(sorted(scope))))
    keep = (lambda i: i == requirement) if requirement else lambda i: i.rpartition("#")[0] in scope
    return spec_solve_precedence.Findings(sorted(found, key=lambda f: (f.code, _order(f.ids[0]) if f.ids else ())),
                                          spec_solve_precedence.taken(atoms, keep))


def unread(root, capability=None, extra=None):
    """[(requirement id, what the check has no translation of)] of the requirements `run` reads in the same scope
    that spec_context could not translate: a capability's, a requirement's, or with neither every one, universal
    conditions among them."""
    ctx = spec_context.load(root, extra or ())
    if capability and "#" in capability:
        keep = lambda i: i == capability
    elif capability:
        keep = lambda i: i.rpartition("#")[0] == capability
    else:
        keep = lambda i: True
    out = [(i, why.removeprefix("refused: ")) for i, why in ctx.refused.items() if keep(i)]
    return sorted(out, key=lambda iw: _order(iw[0]))


def report(findings, as_json, unread=()):
    """(text, exit code): one line a finding, one an unread requirement, one a requirement an If line takes precedence
    over, and a count, or one JSON object; exit 1 on an L0, L1 or L3."""
    code = 1 if any(f.code in ERRORS for f in findings) else 0
    if as_json:
        return json.dumps({"findings": [f._asdict() for f in findings],
                           "unread": [{"id": i, "text": why} for i, why in unread],
                           **spec_solve_precedence.as_json(findings), "exit": code}), code
    lines = ["unread %s: %s" % (i, why) for i, why in unread] + spec_solve_precedence.said(findings)
    more = "%d requirement%s unread" % (len(unread), "" if len(unread) == 1 else "s") if unread else ""
    if not findings:
        return "\n".join(lines + (["0 findings; " + more] if unread else ["no findings"])), code
    counts = Counter(f.code for f in findings)
    tail = "%d finding%s: %s" % (len(findings), "" if len(findings) == 1 else "s",
                                 ", ".join("%d %s" % (counts[c], c) for c in sorted(counts)))
    return "\n".join(["%s %s" % (f.code, f.text) for f in findings] + lines + [tail + ("; " + more if more else "")]), code

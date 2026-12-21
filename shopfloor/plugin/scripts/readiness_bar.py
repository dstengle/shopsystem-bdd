"""The readiness bar (capability readiness; workflow simplification plan 3, D6-D9, D11): an item is passing when every
request line of the item is settled and its requirement lines are well-formed: they parse in grammar 4
(spec_language), they bring no problem of the lexicon (v_t4 to v_t13) that the lexicon without them does not have
(readiness r15), they bring no violation of a `model.lp` rule of `model check` that names a requirement of
theirs (v15m, v_s3 alike: b77, b333) or an element of its model lines (v_m4, b477), nor any other, named by its
rule and violation detail (readiness_named, items r176) but v_graph_unbound, left to the batch, no operation its model lines
add that it neither exposes nor withholds (backlog_adapter_ops' `unoffered`, items r133), `model logic` finds no L0
and no L1 naming them and reads each of them (r41), and `features generate` writes a scenario for each of them
that has a step, and none of them shares its requirement title with another of its capability (readiness_titles, b581); every stage after the lexicon's runs
whatever the stages before it found, so one run names every failing line (b305). The lines are checked on a copy of `spec/` under the temporary directory
with the item's lines laid in, removed afterwards whatever happens; `spec/` itself is never written. The copy is held
(spec_held) so its inputs are statted once a state and each line parsed once; the result before the lay is kept on
disk (readiness_before), the result of the laid state likewise (readiness_kept, i1814); a lay's parse misses are parsed
side by side (spec_prefetch); and the bar runs no `spec annotate`, compares no v_a5 or v_a6 and runs no entailment
(decision 0112, b430). The `check` design-decisions that a capability of the item's lines rests on run their tests on
the root checkout, each once a process (plan 6, D13). `whole` checks a batch's items laid together as one (i1814): every
line of them the item's, over the base's state."""
import contextlib
import io
import shutil
import tempfile
from pathlib import Path

import backlog_adapter_ops
import backlog_chore
import backlog_forms
import backlog_lines
import features_generate
import model_decisions
import readiness_before
import readiness_graphs
import readiness_kept
import readiness_named
import readiness_precedence
import readiness_prerequisites
import readiness_titles
import request_moves
import request_text
import spec_apply
import spec_catalogued
import spec_grouped
import spec_held
import spec_language
import spec_lexicon
import spec_lexicon_problems
import spec_prefetch
import spec_read
import spec_rgl_vocab
import spec_solve
import spec_solve_self
from backlog_items import rel_of
from backlog_section import Blocks
from plumbing import layout
from readiness_named import model_elements  # noqa: F401  spec_apply_check's


def request_lines(root, item):
    """(number, text, line outcome or None) of each line of the item's request but a `rewritten` one, no longer its (D11)."""
    request = getattr(item, "request", None)
    if request is None:
        return []
    found = request_moves.sections(root, request)
    outcomes = found["Outcomes"]
    return [(int(n), found["Lines"][n], outcomes.get(n)) for n in sorted(found["Lines"], key=int)
            if outcomes.get(n) != "rewritten"]


def unsettled(root, item):
    """A reason for each request line of the item that is not settled."""
    return ["line %d of request %s is %s, not settled: %s" % (n, item.request, outcome or "unanswered", text)
            for n, text, outcome in request_lines(root, item) if outcome not in request_text.SETTLED]


def _parses(copy, blocks):
    """The id of each of the item's requirements, and universal conditions (b43), that does not parse in grammar 4
    (spec_language), with its reason."""
    reasons = {}
    statements = [("%s#%s" % (b.capability, rid), text) for b in blocks for g in b.groups
                  for rid, text in g.requirements] + [("universal#%s" % uid, text) for uid, text in blocks.universal]
    for ident, text in statements:
        parsed = spec_language.parse(copy, text)
        if parsed.tree is None:
            hint = spec_language.hint(copy, text, follow=False)
            reasons[ident] = "%s: %s; parsed up to: %s; nearest words: %s" % (
                ident, parsed.refusal, hint["prefix"] or "nothing", ", ".join(hint["near"]) or "none")
    return reasons


# The rules the bar names by a stage of its own, or that read the features the copy does not have: a parse (v_p1, v_p2)
# by `_parses`, a scenario (v_s1-v_s3) by `_scenarios` (b333).
# Nor v_a5 and v_a6, the adapter contract's annotations, which the bar does not write (decision 0112); nor v_a3 and
# v_a4, the contract against its program, which the copy does not hold and an item's change has not yet built (b445):
# none names an item's requirement, and `spec check` checks them on the built tree. Skipped, so that the rule
# catalogue does not take the bar for where they are implemented (model_rules.skipped, b467).
# Nor v_graph_unbound, an operation a graph member line requests with no node binding: the binding is the graph
# adapter contract's, which only the batch writes, so the batch's finish check refuses it (items r176, batches r526).
SKIPPED_RULES = {"v_a3", "v_a4", "v_a5", "v_a6", "v_graph_unbound"}
OWN_STAGE = {"v_p1", "v_p2", "v_s1", "v_s2", "v_s3"} | SKIPPED_RULES


_FACTS = {}     # a copy's path: the facts its last `_violations` solved over, which readiness_bound reads (b721)


def _violations(copy):
    """(the violations of every `model.lp` rule `model check` finds in the copy, as (code, args), {code: label}), read
    through `model`'s facts as `model check` reads them (b333); the facts kept under `_FACTS`."""
    from model_check import solve
    from model_facts import Model
    model = Model(copy).read()
    relations, labels = solve(model)
    _FACTS[str(copy)] = model.facts
    return {(name, tuple(str(a) for a in args)) for name, args in relations
            if name.startswith("v") and name not in OWN_STAGE}, labels


def _broken(copy, blocks, before):
    """A reason for each violation of a `model.lp` rule the item's lay brings, unless the violation is in `before`,
    the copy's before the item's lines were laid (b77, b333): named by what of the item it names, else by its rule and
    violation detail (readiness_named, r176)."""
    found, labels = _violations(copy)
    return readiness_named.reasons(blocks, found - before, labels, _FACTS.pop(str(copy), []))


def _logic(copy, mine, conditions=(), unparsed=()):
    """(reasons, warnings) of `model logic` on the copy: an L0, an L1 of `mine`, a covered line (readiness_precedence)
    and each of `mine` and of the universal `conditions` not in `unparsed` it does not read refuse; an L3 or L9 warns."""
    found = spec_solve.run(copy, entail=False)        # no L2 and no L8 (decision 0112)
    reasons, warnings = readiness_precedence.read(copy, found, mine)
    for f in found + spec_solve_self.of(copy, mine):
        said = "%s %s" % (f.code, f.text)
        if f.code == "L0" or (f.code == "L1" and set(f.ids) & mine):
            reasons.append(said)
        elif f.code in ("L3", "L9") and set(f.ids) & mine:
            warnings.append(said)
    named = {**{i: i for i in mine}, **{u: "universal#%s" % u for u in conditions}}
    reasons += ["%s: no translation: %s" % (named[i], why) for i, why in spec_solve.unread(copy)
                if i in named and named[i] not in unparsed]
    return list(dict.fromkeys(reasons)), list(dict.fromkeys(warnings))


def _scenarios(copy, blocks, unparsed=()):
    """A reason for each requirement of a service capability that `features generate` writes no scenario for, unless it is
    logic-only (D9); a guarantees capability has no scenarios, and a capability a line of which is in `unparsed`
    (`<capability>#r<n>`) none checked, its parse named already (b305)."""
    reasons = []
    broken = {ident.split("#", 1)[0] for ident in unparsed}
    for block in blocks:
        path = backlog_lines.capability_file(copy, block.capability)
        if (spec_read.capability(path).frontmatter.get("group") == "guarantees" or not block.groups
                or block.capability in broken):
            continue
        skipped = {}
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                features_generate.generate(copy, path, skipped)
        except features_generate.GenerateError as err:
            reasons.append("%s: %s" % (block.capability, err))
            continue
        for ident in ("%s#%s" % (block.capability, g.id) for g in block.groups):
            if ident in skipped:
                reasons.append("%s has no scenario: %s" % (ident, skipped[ident]))
    return reasons


def _parts(root, items):
    """[(item, its blocks)] of the `items` that lay anything: a line, a universal condition (b516), a retired id (b271),
    a dedication to a job (b845), a graph, an adapter block, a move (b654), an import or a retirement (b355, b688), an
    upstream entry (i1657); a chore's (b316) left out, its check is done's to run."""
    found = [(i, backlog_lines.read(i, rel_of(root, i.name))) for i in items if backlog_chore.read(i) is None]
    return [(i, b) for i, b in found if backlog_lines.ids(b) or b.universal or b.adapters or b.moves or b.imports
            or b.retirements or b.upstreams or any(c.retired or c.serves or c.graphs for c in b)]


def _joined(parts):
    """The blocks of every part as one item's."""
    if len(parts) == 1:
        return parts[0][1]
    lists = {k: [x for _, blocks in parts for x in getattr(blocks, k)] for k in (
        "universal", "upstreams", "models", "adapters", "packs", "moves", "imports", "retirements")}
    return Blocks([b for _, blocks in parts for b in blocks], **lists)


@contextlib.contextmanager
def _copied(root, others=()):
    """A copy of `spec/` with `others` laid, its inputs statted once a state while it is held (b430), removed after."""
    copy = Path(tempfile.mkdtemp(prefix="readiness-"))
    try:
        layout.located(root).copy_spec(copy)      # backlog_lines.lay, the lexicon read before the item
        spec_catalogued.copy(root, copy)        # parsing#r6 refuses on the copy as in the context (b444)
        for other in others:
            spec_apply.lay(copy, other)
        with spec_held.held(copy):
            yield copy
    finally:
        shutil.rmtree(copy, ignore_errors=True)


def well_formed(root, item, others=None, whole=False, processes=None):
    """(reasons, warnings) of the item's requirement lines, checked on a copy of `spec/` with them laid in (D6, D7, D9),
    over the lines of `others` (a batch's items picked before it, plan 4 D7; None: the undelivered items it depends on,
    readiness_prerequisites, b1099), or, `whole`, with the lines of `others` and its own as one item's; read when kept
    (readiness_kept). An item that lays nothing (`_parts`) is not passing.
    `processes`: the pool of a check run beside others (batch_ahead), its grammars compiled side by side."""
    if not whole and backlog_chore.read(item) is not None:
        return backlog_chore.unlined(item), []
    if others is None:
        others, item = readiness_prerequisites.laid(root, item)
    parts = _parts(root, [*others, item] if whole else [item])
    if not parts:
        return [] if whole else ["it has no requirement line: give it one with `shop work line`"], []
    with _copied(root, () if whole else others) as copy:
        return readiness_kept.result(copy, [i for i, _ in parts], lambda: _laid(copy, parts, processes))


def kept(root, items):
    """Whether the result of `items` checked as one is kept, or there is nothing of them to check."""
    others, items = ((), items) if len(items) > 1 else readiness_prerequisites.alone(root, items)
    parts = _parts(root, items)
    if not parts:
        return True
    with _copied(root, others) as copy:
        return readiness_kept.get(copy, readiness_kept.key(copy, [i for i, _ in parts])) is not None


def _laid(copy, parts, processes=None):
    """well_formed's stages on the copy: the state before the lay (readiness_before), each part's lay, then each stage
    over the blocks of them all."""
    outer, blocks = spec_rgl_vocab.outer(copy), _joined(parts)
    mine = set(backlog_lines.ids(blocks))

    def unlaid():
        spec_prefetch.prefetch(copy, spec_prefetch.texts(copy), processes)
        problems = spec_lexicon_problems.counted(spec_lexicon.read(copy), outer)     # a multiset (b168)
        violations = _violations(copy)[0]
        _FACTS.pop(str(copy), None)         # the facts before the lay are no item's
        return problems, violations
    before, before_lay = readiness_before.before(copy, unlaid)
    doubled = []
    for item, own in parts:         # each over those before it: what an earlier one laid is there already
        doubled += backlog_forms.laid_already(copy, own) + backlog_adapter_ops.reasons(copy, own)  # b476; i1431, i1700
        spec_apply.lay(copy, item)       # the specification service's lay (b871)
    reasons = ["%s.md: %s" % (b.capability, p) for b in blocks
               for p in spec_read.capability(backlog_lines.capability_file(copy, b.capability)).problems]
    reasons += ["universal.md: %s" % p for p in spec_read.read_universal(copy).problems] if blocks.universal else []
    reasons += ["%s.md: a line of the item is in a requirement group: write it under its own `#### [r<n>] <title>`" % name
                for name in spec_grouped.found(copy) if name in {b.capability for b in blocks}]      # i1769, i1777
    laid = spec_rgl_vocab.outer(copy)          # the kinds of a pack the item imports (b694)
    reasons += ["the lexicon: %s %s: %s" % found for found in spec_lexicon_problems.added(
        before, spec_lexicon_problems.counted(spec_lexicon.read(copy), laid))]                     # r15, b168
    if reasons:                  # a broken lexicon breaks grammar 4's compile: no stage after it runs
        return doubled + reasons, []
    fetch = spec_prefetch.prefetch if processes is None else spec_prefetch.beside
    fetch(copy, spec_prefetch.texts(copy), processes)     # the lay's misses side by side, after the lexicon
    unparsed = _parses(copy, blocks)       # every stage after it runs whatever it finds, each line named once (b305)
    reasons, warnings = _logic(copy, mine, [uid for uid, _ in blocks.universal], unparsed)
    titled = readiness_titles.shared(copy, blocks)        # two requirements of one title collect one scenario (b581)
    titled += readiness_graphs.unjoined(copy, blocks)      # a requirement acting in a graph it joins not (i1426)
    return (doubled + titled + list(unparsed.values()) + _broken(copy, blocks, before_lay) + reasons
            + _scenarios(copy, blocks, unparsed), warnings)


_RAN = {}     # (resolved root, decision's path): its run, once a process (D13)


def rested_on(root, blocks):
    """The `check` decisions that a capability of the blocks rests on, matched by the id's last segment (a capability
    writes `design-decision/<slug>` or the full id), in file order, each once."""
    slugs = set()
    for block in (b for b in blocks if not b.new):       # a capability the item makes rests on nothing yet (b317)
        path = backlog_lines.capability_file(root, block.capability)
        if path.is_file():
            slugs |= {str(d).rstrip("/").rsplit("/", 1)[-1]
                      for d in spec_read.capability(path).frontmatter.get("rests_on") or ()}
    return [d for d in model_decisions.decisions(root) if d.runs and d.ident.rsplit("/", 1)[-1] in slugs]


def decision_reasons(root, blocks):
    """A reason for each `check` decision the item's capabilities rest on whose tests do not hold (D13)."""
    reasons = []
    for decision in rested_on(root, blocks):
        key = (str(Path(root).resolve()), decision.rel)
        if key not in _RAN:
            _RAN[key] = model_decisions.run(Path(root), decision)
        ran, slug = _RAN[key], decision.ident.rsplit("/", 1)[-1]
        if not ran.holds:
            reasons.append("design-decision %s (check) fails: %s: %s" % (slug, ", ".join(decision.tests), ran.why)
                           if decision.tests else "design-decision %s (check) names no test" % slug)
    return reasons


def check(root, item, others=None, whole=False):
    """(reasons, warnings): the request lines not settled, then the well-formed reasons (D8), laid over `others` (or,
    `whole`, with them as one item), then the `check` decisions the item's capabilities rest on that fail (D13); the
    item's own ids (`whole`, those of `others` too) are the only ones whose L1 refuses. With no `others`, over the
    undelivered items it depends on; one that does not pass is the item's reason (items r187)."""
    if others is None and (unmet := readiness_prerequisites.unmet(root, item, check)):
        return unsettled(root, item) + unmet, []
    reasons, warnings = well_formed(root, item, others, whole)
    blocks = backlog_lines.read(item, rel_of(root, item.name))
    return unsettled(root, item) + reasons + decision_reasons(root, blocks), warnings

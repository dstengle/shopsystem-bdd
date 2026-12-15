---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-426/review-1
kind: review
batch: batch-426
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/445
head: 3955aecfc620523e0a23329f005486668905aad8
range: b27f5ff232dca94f22529bfc8dfc9a46ae2d24ad..3955aecfc620523e0a23329f005486668905aad8
result: clean
---

# batch-426 review 1

## Verdict

The batch builds both lines of i1635. check.lp's new `self` rule gives an L1 when a line obliges an act on every K and forbids it on a K whose value does not rule out the obligation's restriction (consistency#r67). Its `repeats(R)` rule gives an L2 when a line says one value restriction twice, and spec_solve_pairs words that L2 to name holds exactly (consistency#r68). spec_solve adds that L2 only when `entail` is on, as it does for its other L2. The scenarios were generated (`features generate --check` passed), and inline-fact tests cover the clash, the sub-kind, the repeat both ways, another value, a row restriction and two restrictions. The new files have code-map rows. Size, checks and decision checks pass. Nothing needs fixing; there are two observations.

## Findings

### f1 Minor observation: a value restriction against another value is neither L1 nor L2, though the vocabulary's `repeat` reads as covering it
- item: i1635
- where: shopfloor/spec/vocabulary/specification.md:531
The new entry for **repeat** says a requirement repeats a restriction when it obliges "an act on every thing that meets it and forbidding the act on a thing that does not". A line such as "print every stage whose status is `open` and not print a stage whose status is `done`" forbids the act on a thing that does not meet the restriction. Read literally, the entry makes that a repeat. check.lp's `wcomp` only matches a restriction and its own negation (`onattr`/`oattr` of the same attribute and value). The test `test_another_value_is_neither` in tests/scripts/test_check_lp_within.py asserts that this line gets no finding. That behaviour is defensible, because holds exactly would not say "open" against "done" once (the attribute has more than two values). But the term's definition is looser than what is built. Hardening: make the definition say "a thing restricted by the negation of that restriction", so that a reader of r68 knows which lines give the L2.

### f2 Minor observation: cli.toml's pages#r76 and pages#r79 are rewritten by the batch
- item: -
- where: shopfloor/spec/adapters/cli.toml:2774
The rebuilt adapter contract changes pages#r76 and pages#r79 from "a text holds a mention list" to "an item holds a mention list". These are lines no item of this batch names. I checked spec/capabilities/pages.md in the Tree: its r76 (line 231) and r79 (line 240) already read "an item", and the change does not touch pages.md. So cli.toml was out of step on the base, and the batch's rebuild brought it back in line. It is not a requirement edited in place. It is recorded because the hunk is outside i1635's lines.

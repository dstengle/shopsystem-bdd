---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-256/review-1
kind: review
batch: batch-256
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/278
head: e1c1d4655b6c058d844a7930fef754364be3860b
range: 0a9d0273e198c779f9c77246640df8caff412a51..e1c1d4655b6c058d844a7930fef754364be3860b
result: clean
---

# batch-256 review 1

## Verdict

The batch builds all four items. b1171's check now counts an item named in the base branch's plan for the checked-out batch as closed. b187 makes only `one` functional (r48, r49). b230 makes a later "the K of X" name the earlier "a K of X" when the row is `one` (r37). b233 keeps an at-most count as a condition with its signature, so two contradicting counts do not clash (r50). The new feature scenarios are generated (`features generate --check` passed), the code map has rows for both new Python files and every run passed at `Head:` and at the base. Nothing needs fixing now; there are two observations.

## Findings

### f1 Minor observation: b187 adds a new L1 on the repository's own spec to EXPECTED with no backlog item for its question
- item: b187
- where: tests/scripts/conftest.py:28
Now that a blank `(many)` relation is no longer functional, the live spec gives `L1 request-watch#r6 request-watch#r7` (`entry: on → context request (many)`). The batch adds this to `EXPECTED`, and `test_model_logic_finds_no_conflict_in_the_spec` now passes over it. That is how `EXPECTED` is meant to be used, and `test_every_known_finding_still_fires` keeps it honest. But the question for the person, "is an entry on one context request?", is written only in a test comment. I searched `.shop/backlog/` for `request-watch#r6` and "entry on one context request" and found no item. CLAUDE.md says a stated intention goes into the backlog in the same turn. Suggested fix: file it with `shop work idea` so the answer (the model row `(one)`, or a reworded r6/r7) gets scheduled and the entry can come out of `EXPECTED`.

### f2 Minor observation: `of`'s docstring still says the image is never an earlier K
- item: b230
- where: plugin/scripts/spec_lf_np.py:201
The docstring says "a referent of its own (never an earlier K ...)". After b230, `again` (line 188) puts an earlier "a K of X" into `st.images`, so `of` now returns that K when the row is `one`. The docstring now says the opposite of what the code does. Fix: say that the image is the earlier "a K of X" when the row is `one` (`of-relation-again`).

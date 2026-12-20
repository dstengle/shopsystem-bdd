---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-504/review-1
kind: review
batch: batch-504
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/549
head: 91c1f14db5267c83a02502566b337e3257fa7a1e
range: 2f7d4cd63201427a4fdd15ccd91ac2bd524e8133..91c1f14db5267c83a02502566b337e3257fa7a1e
result: fix-now
---

# batch-504 review 1

## Verdict

The code builds all eight lines of i1761. One finding to fix: the finish rule's test no longer covers requirement groups, the only form this repository's capabilities use today. Two observations are recorded.

The change goes against none of the judgement decisions. It is within the size limit (733 of 1000 changed lines), the code map has its rows for the new files, and every run passed.

## Findings

### f1 Important fix now: the finish rule's requirement-group case lost its only test
- item: i1761
- where: shopfloor/tests/scenarios/batches_handlers_scenarioless.py:104
The scenarios of r516 and r517 tested `work batch done` on a workspace whose `v_s3` violation is of a requirement group: let through when another item holds the group, refused when the task's own item holds it. Their replacements, r519 and r520, take the `ALONE` capability, so they only test a requirement that no group has.

The risk I checked was that the group path is now untested. A search of `tests/` for `batch_violations` and `v_s3` finds no other test of the finish with a group. The remaining group scenario in this handler file (reviews r35) tests `work batch review`, through `batch_scenarioless.check`, not `batch_violations.finish` or `others`.

The group path is still the live one. No file in `spec/capabilities/` has a `### [r<n>]` heading, so every `v_s3` row a real finish meets today names `<capability>#g<n>`. The item's notes also say the new lines must hold of both forms until i1542. If `g.id` were dropped from `held` in `batch_violations.py`, every test would still pass, and i1758's fault would return: a task refused for another item's group.

Fix: keep the group case tested beside the new one. For example, add a script test of `batch_violations.others` and `finish` with a capability whose one line is in `g1`. It should be let through when another item of the batch holds the group, and refused naming `ledger#g1` and `v_s3` when the task's own item holds it. The product trace handler already does this for r167, by checking the grouped `shelf#r1` beside the ungrouped `notebook#r1`.

### f2 Minor observation: r518's cause `group of another item` is still defined of requirement groups only
- item: i1761
- where: -
`spec/vocabulary/specification.md` line 588 defines the cause `group of another item` as a `v_s3` violation of "a requirement group that another item of the batch holds". Line 586 (`cause`) says the same.

Batches r518 refuses a finish when the cause of a violation is not `group of another item`. Read literally, a `v_s3` violation of another item's requirement that no group has does not have that cause. So r518 refuses the finish that r519 completes. The code follows r519, so behaviour is right and only the specification's wording disagrees. The item's notes ask for i1758's "another item's group" to be read as another item's requirement.

Fix: widen the two vocabulary entries to a requirement, or its requirement group, that another item of the batch holds.

### f3 Minor observation: the v_s3 message still says "a group has no scenario" of a requirement no group has
- item: i1761
- where: shopfloor/plugin/scripts/batch_scenarioless.py:15
The labels of `v_s1`, `v_s2` and `v_graph_undeclared` were reworded to name a requirement no group has. `LABEL` here and the `v_s3` label in `model.lp` were not.

For a capability written without groups, `work batch review` therefore prints text of this form:

```
v_s3 a group has no scenario: wq#r2; run `shop features generate`, else reword the group's lines
```

The id and the rule are named, so r236 and r520 are met, but the sentence speaks of a group that does not exist. Fix: reword the label in both places, in `grammar/rules.md`, in the `design-model.md` table and in `test_model_output.py`, which matches the text.

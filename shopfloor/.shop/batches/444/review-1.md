---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-444/review-1
kind: review
batch: batch-444
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/476
head: a0ca619301ee4d65182496ec6ecce8cf978c2840
range: ca7467f039ca6d11b48aae4f5eaad8806d706682..a0ca619301ee4d65182496ec6ecce8cf978c2840
result: clean
---

# batch-444 review 1

## Verdict

The batch retires the evaluations capability, which is what i1663 asks for. It adds `status: retired` and a `retired_by:` that names design-decision 0215 by its slug. Every live line was already retired by i1655 (`retired:` lists g1–g8 and r1–r8). Every check passes at `Head:` as it did at the base. No finding holds the merge, but there are two observations.

## Findings

### f1 Minor observation: the item's retirement line writes `design-decision/0215`, which the spec check refuses, so the slug was fixed by hand
- item: i1663
- where: spec/capabilities/evaluations.md:13
The item's line is `capability evaluations by design-decision/0215`. Commits 60493f359 and b7efc6877 show that `work retire capability` copies that value as it is (`backlog_retire_capability.lay` writes `"design-decision/%s" % retirement.module`), so it wrote `retired_by: design-decision/0215`. `model_retired.problems` matches `retired_by` against the last part of each decision's id, which is the slug and not the number. So `0215` names no decision and the retired-capability check would flag it. Commit bc31050a5 changed the value by hand to the slug. That result is correct, but it is not what the item's line produces. If the specification is rebuilt from its base with i1663 again (as b7efc6877 did), the value goes back to `design-decision/0215` and the check fails again. The fix belongs outside this batch: either `work retire capability` resolves a decision number to its slug, or it refuses a value that names no decision. The item's line could also name the slug.

### f2 Minor observation: `spec check`, which reads `retired_by:`, is not among the runs
- item: -
- where: -
`## Runs` has no run of `spec check`, the check `model_retired` belongs to. Nothing in the runs confirms that `spec/capabilities/evaluations.md` raises no problem as a retired capability. From the code (`model_retired.py:52-60`) and the file at `Head:` I verified two things: the slug matches decision 0215's file name, and the file has no live `#r<n>` line. No run confirms either.

---
id: review/missingmass.io/shopsystem/evals/batch-4/review-1
kind: review
batch: batch-4
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/463
head: 5dc4206e19e0c50724d9b1b25e8e24b63ed22b13
range: a3dbee1b2baef400e92677215720dae3bc94c66b..5dc4206e19e0c50724d9b1b25e8e24b63ed22b13
result: clean
---

# batch-4 review 1

## Verdict

The batch builds i5's one requirement line exactly: `spec/index.md` now has an `## Upstreams` section naming shopfloor's bounded context. The id matches the one in shopfloor's own `spec/index.md`. One observation, about a check that was already failing at the base.

## Findings

### f1 Minor observation: the decisions check fails at both the head and the base
- item: -
- where: -
`shop spec decisions --check` gives `failed` at `Head:` and also at the base: "spec/decisions/index.md is not what `shop spec decisions` writes: run it". The batch did not change `spec/decisions/index.md`, so this failure is not the batch's. It does mean the decisions index was not checked for this change. Fix it outside this batch by running `shop spec decisions` on the base.

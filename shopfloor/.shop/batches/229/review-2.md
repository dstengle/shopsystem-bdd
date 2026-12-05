---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-229/review-2
kind: review
batch: batch-229
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/252
head: bc7cf88f62384153d7ac8b7b3aa1fbf91ee41782
range: a9389e80323f7b6d31e6b40f2328edbe027603eb..bc7cf88f62384153d7ac8b7b3aa1fbf91ee41782
result: clean
---

# batch-229 review 2

## Verdict

The fix closes f1. The batch's net change is in `/home/vscode/shopsystem-bdd/shopfloor/.shop/worktrees/batch-229-review-2/change.diff`. `install_gf` now always downloads GF and checks it against the pinned sha256. Nothing reads `$SHOPSYSTEM_GF_DEB` any more: the code, the `tools` contract and the code map no longer mention it. The r28 scenario now asserts `gf 3.12 downloaded`, which is what the real install prints. All five checks in `## Runs` pass at `Head:`, as they did at the base. No test was removed or weakened.

## Findings

None.

## Earlier findings
- f1: fixed

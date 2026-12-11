---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-345/review-1
kind: review
batch: batch-345
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/366
head: 71ef8ff90eac6b43108d6adcc60a4e846e007b0d
range: 0e78f3354122d361a17dad342d8d173f33bb3d2b..71ef8ff90eac6b43108d6adcc60a4e846e007b0d
result: clean
---

# batch-345 review 1

## Verdict

The batch builds i1423's line batches#r376. On the first refusal in a row of `shop work batch review` for a breaking scenario of no item, the batch's worktree is kept on its branch with every task's branch merged. The route now cites r376, and r374 is retired properly. The features were regenerated (`features generate --check` passed). The code map rows are updated, and every run passed at Head. No finding needs fixing now; two observations are recorded.

## Findings

### f1 Minor observation: a second refusal after a kept workspace no longer puts the batch back as it was before the first submit
- item: i1423
- where: plugin/scripts/batch_review.py:196
The risk: every refusal is meant to put the batch back. I checked how `_review` decides what to put back. On the next submit, `before` is read from the kept worktree's HEAD, which already holds the rebuild, the merges and the changelog commit of the first submit. Also, `made` is False there, because the worktree already exists.

So at the second refusal in a row (r373, the run ends refused), `_put_back` resets only to that merged head, and `_drop` removes nothing. The batch's local branch keeps the first submit's merge commits, and its worktree stays on disk after the run has ended. The module docstring and the CHANGELOG entry say "any other refusal still puts the batch back as it was". That is only true when no kept refusal came first.

No line of the batch asks for put-back at r373, so this does not hold the merge. A cheap fix would be to keep the pre-merge head of a kept refusal and reset to it, and remove the tree, when the batch is not kept again.

### f2 Minor observation: r376's scenario tests the kept workspace only with the worktrees outside the repository
- item: i1423
- where: tests/scenarios/batches_handlers_reach.py:357
`delivery()` sets `[batch] worktrees` outside the fixture repository for every scenario whose text says "the batch b1 has the workspace". That covers r376 and also r371-r373, which `batches_handlers_route_look.py` and `batches_handlers_alone.py` now route through it. The docstring says this is so U17 does not read the kept workspace as a change of the repository's files.

No assertion is weakened. But the default layout, with worktrees under `.shop/worktrees`, is no longer what these scenarios exercise for a kept workspace. Whether a kept worktree inside the repository disturbs a later command is therefore unchecked.

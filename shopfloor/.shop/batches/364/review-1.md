---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-364/review-1
kind: review
batch: batch-364
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/385
head: ce609ad3fe09c67b3cec2ecb70e8444e56c62470
range: 60f344c4cc4136e6f6940203e2d1c48eb0f884f8..ce609ad3fe09c67b3cec2ecb70e8444e56c62470
result: clean
---

# batch-364 review 1

## Verdict

The batch builds all six lines of i1486 and nothing needs fixing before the merge; three minor observations are recorded.

## Findings

### f1 Minor observation: the other prompts still tell an agent to run the resume that forgets the corrections under way
- item: i1486
- where: shopfloor/plugin/scripts/langgraph_prompts.py:89
The risk checked was an agent of the same run clearing `corrections.json` while a correction is under way. The change takes `work batch resume` out of the `correct` prompt for that reason. The `build`, `repair`, `settle` and `PROMPT_LOOK` prompts still tell their agents to run it to find a worktree, as do the matching prompts in `workflows/batch.js` (lines 96, 110 and 168). Each such call now also drops every kept correction (`batch_tasks.py:163`), and a later finish or park would then request a correction already under way a second time (r402, r403).

I found no path that reaches this today. An uncited open finding has its submit refused by `batch_fix.check` (`batch_review.py:188`) before any merge or test. That refusal carries no reason, so no repair or look at runs beside an uncommitted correction. The protection rests on that order alone. Fix: have these prompts use `git worktree list` too, or have only the driver's own resume drop the corrections.

### f2 Minor observation: a correction prompt no longer gives back a lost worktree
- item: i1486
- where: shopfloor/plugin/workflows/batch.js:143
`work batch resume` made an open finding's worktree again when it was lost (`batch_fix.trees`). The correction prompt now names `git worktree list`, which only lists the worktrees there are.

What I read that shows it: a run entered while the batch is `in-review` briefs it (r326) and does not resume it. If the task's worktree was removed by hand before that, the concluded review's correction (r312) goes to an agent whose worktree is not listed, and the prompt does not say how to get it back. Before this change the named command restored it. Fix: say in the prompt what to do when the worktree is not listed, for example `git worktree add` on the item's branch, or have the routing make the tree when it requests the correction.

### f3 Minor observation: a correction driven through the poll is not kept
- item: i1486
- where: shopfloor/plugin/scripts/batch_route_review.py:87
r404 says the batches service keeps a correction when the driver corrects a review finding. Only `work batch route` calls `batch_corrections.claim`. The `fix finding` step of `work batch next` and `work batch advance`, which `workflows/batch.js` drives, keeps none.

Nothing goes wrong from it today: `batch.js` waits for all its corrections before it advances again, and the poll does not read the kept corrections. The item's notes also give the keeping to the route. It matters only if one batch is driven by the poll and the route at once, when the route could ask again for a correction the poll had already dispatched. Fix, if that is ever supported: claim the corrections in the advance as well.

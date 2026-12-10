---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-336/review-2
kind: review
batch: batch-336
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/357
head: 482462eb6fa45a0790a59059dcaa1c40a377ce75
range: cf7ac1ab6e5fca95f492b1ff5671a636a3d48cb3..482462eb6fa45a0790a59059dcaa1c40a377ce75
result: clean
---

# batch-336 review 2

## Verdict

The fix builds r354 on `work batch run`. When the run stops `awaiting-merge`, its response is now done and names `proposed change:<pull request>`, with the pull request read from the batch's plan. The scenario's `names` Then now checks the run's response as well as the route's end. I found no new finding to fix now.

## Findings

### f5 Minor observation: the plan is read on every run, and only the stop at awaiting merge uses it
- item: i1399
- where: plugin/scripts/batch_advance.py:212
`cmd_run` calls `batch_plan.find` after `advance` on every step, not only when the step stops `awaiting-merge`. The risk I checked was a crash where a refusal belongs. `advance` has already read the same batch through `batch_next.poll`, so a missing batch fails there before this call is reached. I also checked that `pull_request` is a field of the plan (batch_plan.py:40, 128). I found no crash this change adds. Reading the plan only on the awaiting-merge branch would avoid the extra read.

## Earlier findings
- f1: fixed

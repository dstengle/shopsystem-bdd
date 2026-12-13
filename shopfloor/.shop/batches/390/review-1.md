---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-390/review-1
kind: review
batch: batch-390
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/411
head: a26b39725ddf9844da17357103a05f6914f916b1
range: 61a1b75129c6ed824db838dc94c3681b247107a4..a26b39725ddf9844da17357103a05f6914f916b1
result: clean
---

# batch-390 review 1

## Verdict

The batch builds both items' lines. I found nothing to fix before the merge and recorded four minor observations. Every check in the brief's runs passed at the head, and the features are the ones the generator writes.

The only tests removed cover behaviour this batch takes away: the implementer's look at a failure (r371, r372 and r376, retired by i1560), and the guess from a task's reached tests, which i1560's notes name as the cause.

## Findings

### f1 Minor observation: a task whose workspace cannot be made is counted as not breaking the test
- item: i1560
- where: shopfloor/plugin/scripts/batch_broken.py:147
The risk I checked was whether r461's "breaks in no workspace of a task" can be concluded without running the test in every task's workspace. It can.

`try_alone` skips a task when `tree_for` refuses, for example because a non-empty folder that is not its worktree sits at its path. It keeps nothing about the skip. `repair_together` in `batch_route_review.py` then reads only the failures that were kept. If the skipped task is the one that breaks the test, the last task is repaired in its place. Its prompt (`PROMPT_TOGETHER`) says the test was run alone on each task's own branch and failed on none, which is not true here.

`test_a_workspace_made_for_the_run_is_removed_and_one_that_cannot_be_made_tells_nothing` fixes the skip itself, but not what the routing concludes from it. The case is rare and the second refusal still ends the run (r373).

Possible hardening: keep the names of the tasks that were not tried, and say them in the repair's request.

### f2 Minor observation: a capability file whose only section is its Behaviour gets no requirement links or marks
- item: i1556
- where: shopfloor/plugin/scripts/spec_page_capability.py:73
`main` takes the first `## ` section as the purpose and renders it with `writer.blocks(body[:cut])`, without passing the requirements that `held` found. If `## Behaviour` is the first or only section, its requirements are in that part. They are then shown with no link and no unbuilt mark, against r13 and r14, while the count line still says how many are built.

I read this in the code and did not run it. Every capability file of this context starts with `## Purpose`, so none is affected today.

Possible hardening: pass the held lines that fall before `cut` to the first `blocks` call too, or cut at `## Behaviour` when it comes first.

### f3 Minor observation: the command reference does not say that a refused submit runs the failed tests on each task's branch
- item: i1560
- where: -
In `shopfloor/plugin/docs/reference/commands.md`, the section on `shop work batch review` says only that it merges, writes the changelog, runs the tests, pushes and opens the pull request. After this batch, the first refusal in a row for a breaking scenario of no item also runs the failed tests in each task's workspace, making and removing the workspaces that are gone, and keeps the batch's workspace as it was tested.

The changelog entry says the tests are run on each task's branch, but a user reading the command's reference sees neither the extra runs nor the time they take. One sentence there would cover it.

### f4 Minor observation: the change is over the size limit
- item: i1560
- where: -
The range changes 1733 lines (+1098 -635) in 51 files, against a limit of 1000. i1560 makes most of it: its commit alone is a patch of about 1600 lines. That includes the deleted `batches_handlers_route_look.py` (202 lines), the new `batches_handlers_route_tasks.py` (185 lines), and the removal of the look at a failure from the graph, the prompts and their tests. i1556 is much the smaller part.

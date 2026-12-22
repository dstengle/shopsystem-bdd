---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-537/review-1
kind: review
batch: batch-537
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/589
head: 3edf55e645bab70e097a253287b24d11804cf7a3
range: e9f7c019f8a77ccbaead53d02db71a6ddeef6bc6..3edf55e645bab70e097a253287b24d11804cf7a3
result: fix-now
---

# batch-537 review 1

## Verdict

The batch builds its seventeen lines and I found no test removed or weakened. There is one finding to fix: a corrected finding whose only commit is the settler's amendment ends the run with no exit. The other five are observations.

## Findings

### f1 Important fix now: a finding whose correction adds no commit of its own after an amendment ends the run with no exit
- item: i1820
- where: shopfloor/plugin/scripts/batch_route_review.py:106
The risk I checked: what follows r556's finish when the settler's amendment already settles the finding, so the implementer replies `done` with no further commit. This can happen when the finding is about the item's lines, or when the amendment writes everything the finding asks for.

The path, read in the code and not run:
- The settler amends the item. Its task goes from `done` to `running`, and the amendment's commit cites the finding.
- `implementers.correct` completes. The task is `running`, so `finish_corrected` (r556) requests the finish and nothing else.
- The finish is `done`. `submit_finished` (r400) reads `batch_queries.unfixed`, which now leaves amendments out through `batch_fix.corrections`. The finding still counts as open, so no submit is requested.
- `correct_finished` (r402) finds the same finding, but its correction was already claimed at r312, so `claim` returns nothing new and no correction is requested.
- The finish has no refusal reason, so the route returns no request and no exit. The graph ends with `run ending with no exit`.

This goes against r288 (a completed correction sets the finding's status to `corrected`; here it still reads `open`), and so against r400, which submits a batch with no open finding. `work batch review` itself would accept the batch, since `check` uses `for_finding`, which counts the amendment (r125).

The new path test does not reach this, because its stub implementer always commits with a `Finding:` trailer.

Fix: count a finding as corrected once its correction has completed. For example, keep the completion when `implementers.correct` is routed `done`, and have `corrections` accept the amendment's commit for a finding so kept. An amendment whose correction has not completed still corrects nothing, as i1820's notes ask. Add a path test where the correction after the settler's amendment makes no commit and the batch still reaches `awaiting-merge`.

### f2 Minor observation: a task reopened by an amendment waits for ever when the amended item is parked
- item: i1834
- where: shopfloor/plugin/scripts/batch_waiting.py:29
`ready` is read only by r560, on `batches.finish` done. If the amended item is parked before its own task is finished, no finish of that task ever comes. This happens on a second open question, on a settler that amends and then fails, or on a third refused finish.

`park` leaves the dependent's task `running`. The routes out of `batches.park` (r271, r401, r403) need every item parked or every remaining task done, so none applies and the run ends with no exit.

The same happens to a task that waits for two items when the second is parked after the first is finished.

The item's notes name this case as left out, and no line covers it, so it does not hold the merge. The changelog entry's title, "A settled question never stops the batch", promises more than is built. It needs a line of its own: when an item is parked, the driver finishes each reopened task that waited for it and for nothing else unfinished.

### f3 Minor observation: r556 can finish a task while another finding of the same item is still being corrected
- item: i1820
- where: shopfloor/plugin/scripts/batch_route_review.py:109
Two `fix now` findings of one item are corrected side by side in the same worktree. Suppose the first one's settler amends the item, which sets the task `running`, and the second one's correction then completes. `finish_corrected` requests the finish at once.

If the first correction has uncommitted edits at that moment, `batch_tasks.checked` refuses the finish for uncommitted changes. That refusal's reason matches no repair decision, and r290 parks only at the third refusal. `_nowhere` then refuses the route, and the whole run ends refused.

I read this in the code and did not run it. The line as written asks for the finish, so the code follows it. A guard for another correction of the same item under way would need a line.

### f4 Minor observation: the decisions of r563 to r565 also act on a question on a review finding, which no line says
- item: i1834
- where: shopfloor/plugin/scripts/batch_route_settle.py:211
The three lines speak of an open question on a task of an item, and i1834's notes put a question on a review finding out of its scope. `park_unamended`, `park_unended` and `park_unreasoned` carry no `@on(finding=False)`, and the module's text and a test say they are held for findings too.

The behaviour is the sensible one, since without it such a settler would end the run, so I do not ask for it to be removed. The specification should have the matching lines for a review finding, as r539, r541 and r543 match r538, r540 and r542.

### f5 Minor observation: the settler's commit of unfinished work counts as the finding's correction
- item: i1820
- where: shopfloor/plugin/agents/question-settler.md:22
The settler is told to commit the workspace's leftover changes with a `Finding:` trailer when the amendment is refused for them. That commit has no `Applied:` line, so `corrections` counts it and the finding reads `corrected` while its fix is half done.

Within one run the correction that follows completes it. If the run is killed in between, a resumed run finishes the task (r397), finds no unfixed finding and submits the half-done fix. The next review would have to catch it.

I read this in the code and did not run it. The trailer is needed for `work batch review` to accept the commit, so the fix is a mark that sets this commit apart, not dropping the trailer.

### f6 Minor observation: the change is over the size limit
- item: -
- where: -
The range changes 45 files, +1912 -356, which is 2268 lines against a limit of 1500. By their own commits, i1820 makes the larger part (about 930 lines in 16c2351bee and a3a2580b8f) and i1834 about 580 (067cece9a8). Most of the rest is generated: the batches feature and the spec corpus.

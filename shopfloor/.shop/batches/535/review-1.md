---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-535/review-1
kind: review
batch: batch-535
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/583
head: 7394e6bea6329153e3ae06891a98612614bd79ff
range: e6ebe89338d4afb856c3e7a7af64a63ed917c426..7394e6bea6329153e3ae06891a98612614bd79ff
result: fix-now
---

# batch-535 review 1

## Verdict

The batch builds the lines of i1821 and i1829 and the chore of i1828. i1820's transitions are built as its lines say, but the run stops when the settler amends the item, which its agent definition tells it to do. One finding to fix.

## Findings

### f1 Important fix now: a settler that amends the item leaves its task running, so the corrected finding's batch cannot be submitted
- item: i1820
- where: shopfloor/plugin/scripts/batch_route_settle.py:162
When a review finding is corrected, the task of its item is already `done`. The settler is told to run `shop work batch amend <item>` whenever its answer changes the item (`plugin/agents/question-settler.md`, step 3, and the `question` prompt in `langgraph_prompts.py`). `batch_amend.amend` sets every `done` task it amends back to `running`, and commits that in the plan.

This function then requests `implementers.correct`. When that is done, r269's `submit_corrected` requests `batches.submit`. Nothing on this path finishes the reopened task again:

- `batch_review.checked` refuses the submit with `task not done`.
- No routing decision holds that reason. The only decision taken is r511's, which requests nothing, so the route refuses with `graph node refused with no next request` and the run ends.

A question on a task does not have this fault, because its repair is followed by `batches.finish`.

There is a second effect. An amend with no `--finding` cites every open finding of the item (batches r171). Once the run has stopped, a resume takes those findings as having a commit (`batch_queries.unfixed`), so it does not ask for a correction that was never made.

I read this in the code and did not run it. The two new run-path tests use a settler that only answers and never amends, so they do not reach it.

Fix: have the reopened task finished after the correction and before the batch is submitted, for example by routing a done correction whose task is `running` to `batches.finish`. If that needs a change to r269, write it as a new line. Do not let the amend's commit alone count as the finding's correction. Add a run-path test in which the settler amends the item while settling a finding's question, and the batch still reaches `awaiting-merge`.

### f2 Minor observation: the change is over the size limit
- item: -
- where: -
The range changes 48 files, +1456 -330, which is 1786 changed lines against the limit of 1500. i1820 makes most of it: its routing decisions, its prompts, the new `tests/scenarios/batches_handlers_open_finding.py`, the deleted `batches_handlers_route_park.py` and the generated batches feature and corpus. i1829 and i1821 come next.

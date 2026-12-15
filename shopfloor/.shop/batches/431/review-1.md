---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-431/review-1
kind: review
batch: batch-431
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/449
head: c6a90c0d8d4f2a53c45324846f8a645d69b8d57b
range: 393751248545eca05e983052625c35e0638561f6..c6a90c0d8d4f2a53c45324846f8a645d69b8d57b
result: clean
---

# batch-431 review 1

## Verdict

The batch builds i1637. It retires batches r135, r141, r143, r144, r147, r148, r150, r153, r158, r159, r161, r162, r163, r165 and r244, with their groups, into `retired:`. It removes the `batches.poll` operation, the `poll` term and the `operations."batches.poll"` table in cli.toml, along with their scenarios and corpus entries. It also removes `batch_next.py`, its handlers, `test_batch_next.py` and `test_batch_route_next.py`. `work batch run` without the graph runner now reads where the batch stands from its status, as the item's notes ask. Every check passes at Head as it did at the base. The deleted tests and handlers only tested the retired poll, so no test of a live line was weakened. I found nothing to fix now; three observations follow.

## Findings

### f1 Minor observation: the change is over the review size limit
- item: i1637
- where: -
The `## Size` section gives 23 files, +64 -1678, against a limit of 1000 changed lines. All of it is i1637, and nearly all of it is deletions. The largest parts are the retired scenarios in `features/batches.feature`, their entries in `grammar/corpus/spec/batches.md`, `test_batch_route_next.py` (300 lines) and `batch_next.py`. Little of it needs line-by-line reading, so nothing needs to change.

### f2 Minor observation: a few comments and docs still name the retired `work batch next`
- item: -
- where: -
Some text outside the change's hunks still names `work batch next` or a deleted file:
- `plugin/docs/reference/commands.md:781`, in the section on `shop work batch route`, still says the route reads "from the same queries `shop work batch next` reads".
- `tests/scripts/test_batch_route_review.py:3` still describes the queries "`work batch next` shares".
- In the same file, the test at line 53 is still named `test_a_refused_submit_repairs_the_tasks_work_batch_next_names`.
- `tests/scenarios/batches_handlers_settle.py:11` comments `EARLIER = "i92"` as "batches_handlers_conflict's earlier item", but this batch deleted that module.

None of this changes behaviour, but a reader is sent to a command and a module that are gone. A later docs pass can reword them.

### f3 Minor observation: `work batch run` without the graph runner says `build task` for any building batch, and its new response has no test
- item: i1637
- where: plugin/scripts/batch_run.py:48
`step` maps the status alone: `building` gives `build task`, whether the batch's tasks are running, all done, failed or pending. A building batch whose tasks are all done therefore reports `build task` with every task listed, where the retired poll said `submit batch`. No line or reader depends on the instruction's text today. The lines that stay live (r325, r326, r337, r354, r423) only need the resume or brief to happen and the done or refused outcome, and `step` does give those. Two hardening options: name the instruction after what is actually left, or print only the status and the brief or folder. Neither `step` nor `text` has a unit test: I found no test in `tests/` that imports `batch_run`. Also, `## Runs` holds no run of the scenario suite, so the r325, r326, r337, r354 and r423 scenarios were not checked at Head.

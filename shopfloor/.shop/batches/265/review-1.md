---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-265/review-1
kind: review
batch: batch-265
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/287
head: fd948ae056f970cf7fc7aa2020b88798bc52c9c8
range: efa1f8cedff5cd0ada8433bfea158cbc20f888a0..fd948ae056f970cf7fc7aa2020b88798bc52c9c8
result: fix-now
---

# batch-265 review 1

## Verdict

The batch builds b1187, b1194 and b1195, and their checks and runs pass. b1188 has one finding to fix: at a resubmit after a failed review, `work batch review` can go `in-review` without ever running the whole suite.

## Findings

### f1 Important fix now: a resubmit's focused run is taken as "succeeded alone" and the whole suite is never run
- item: b1188
- where: plugin/scripts/batch_tasks.py:93
In `tests_pass`, the result of `batch_rerun.tests(root, key, run)` goes straight to `batch_rerun.alone`. `batch_review.review` passes `key=batch.name`. When an earlier review failed, the failed ids are still kept under that key; `batch_broken` relies on this for `look at failure`. On the next submit, `batch_rerun.tests` runs only those kept ids first (batch_rerun.py:51-57). If they fail again naming tests, it returns that focused run and never runs the whole suite.

`alone()` then runs the same ids a second time:

```python
command, done = batch_rerun.tests(root, key, run) if key else run(())
passed = batch_rerun.alone(root, key, run, done) if alone and key else []
```

If that second run passes, the review pushes and the batch goes `in-review`, naming the ids as `succeeded alone`. Two things are wrong with that:

- The tests that "succeed alone" here had already failed when run alone. r23, and the new vocabulary entry ("broke in a run of the whole suite ... passes when its test is run there again with only the other tests that broke"), only cover a scenario that broke in the whole suite and then passed alone.
- The whole suite never ran. Other scenarios that break in the batch's workspace go unseen, so the precondition "every scenario that breaks ... succeeds alone" is never checked.

Before this change, the same path refused the submit. This is the usual path after `look at failure`: a fix, then a resubmit.

Fix: run `alone` only on the result of a whole run. For example, have `batch_rerun.tests` say whether it returned the focused run, and refuse as before when it did. Add a test with kept ids that fail focused and pass on a second run, asserting the review is refused (or that the whole run happens).

### f2 Minor observation: an item whose only lines retire ids keeps no laid test run
- item: b1195
- where: plugin/scripts/batch_laid.py:97
`passing` returns before `passed` when `fresh(item)` is empty, and `fresh` leaves out lines that retire an id. So an item whose only requirement retires an id gets no `laid` timings line, and no parallelism is kept for it. r237 asks for a serial test run of the batch whenever the item holds a requirement and at most ten. Reproduction: open a batch with one ready item whose single line has `retires:`. `timings.jsonl` then gets no `kind: "laid"` line. No laid tests run for such an item, so this is recorded only.

### f3 Minor observation: a done of ten or fewer reached files pays for an extra collection run
- item: b1195
- where: plugin/scripts/batch_serial.py:553
`done` runs `[batch] tests --collect-only` once for every `work batch done` that reaches ten or fewer test files. This happens before the real run and before any kept-failures focused run, whatever the outcome. Collection with the unreached files left out is cheap after b1194, but it is one more pytest start per done. The CHANGELOG says a serial run saves about 5 s, and that figure does not net this cost out. Worth measuring with `measure compare` (decision 0079) when the next batch is compared with this one.

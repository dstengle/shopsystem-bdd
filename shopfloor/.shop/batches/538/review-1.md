---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-538/review-1
kind: review
batch: batch-538
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/590
head: 4ec14609f8254e4296621b872355db78a553c537
range: 751332d18047dfba30bbd291ec86fa841f1ad753..4ec14609f8254e4296621b872355db78a553c537
result: clean
---

# batch-538 review 1

## Verdict

The batch builds the lines of both items. I found nothing to fix before the merge, and two observations on the context checks are recorded below.

## Findings

### f1 Minor observation: a base merge resubmitted after a clean review runs no context check
- item: i1840
- where: -
The context checks run only in the `building` path of `shop work batch review`, in `_review` of `shopfloor/plugin/scripts/batch_review.py`. A batch that is `awaiting-merge` and has merged its base goes to `resubmit` in `shopfloor/plugin/scripts/batch_base_merge.py`. That function runs only the batch's own tests and then sets the batch to `in-review`.

If the base merge brings a new context check, or a change that breaks a watched page together with the batch's change, the pull request can reach the merge with nothing said. That is the case i1840 was written for.

This breaks no line, because reviews r48 to r50 all say `building`. I read both functions and reproduced nothing. A later item could give `resubmit` the same `batch_watched.tested` call under a line of its own.

### f2 Minor observation: a context check's test that fails once under load refuses the submit with no second run alone
- item: i1840
- where: shopfloor/plugin/scripts/batch_watched.py:93
The batch's own whole run gets a second chance: tests that failed are run again alone, and those that then pass do not refuse the submit (`tried_alone`, called by `tests_pass` in `batch_tasks.py`). `_broken` runs a context check once and refuses on any failure.

A test of another context that fails only by timing, such as one that serves a page or drives a browser, would therefore send a sound task to repair. If the same tests fail three submits in a row, its item is parked.

This is from reading the code; I ran nothing. r50 asks for the refusal when a test breaks, so no line is broken. A later item could run the ids named by `batch_rerun.failed` again alone before refusing.

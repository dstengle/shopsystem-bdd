---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-465/review-1
kind: review
batch: batch-465
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/503
head: 859565982527b03d41bab247cc1a340c65fc7ec3
range: a6710e738cb65ababa0a1a19d927bee06b5096f7..859565982527b03d41bab247cc1a340c65fc7ec3
result: clean
---

# batch-465 review 1

## Verdict

The batch builds both lines of i1706. `shop work batch done` now runs the specification check on the task's workspace through `batch_violations.finish`, as one of `checked`'s `beside` checks, and refuses with each rule's code and its violation details (batches r500). `shop work batch review`'s refusal now gives those details in its text and in its `reason` too, where it gave only the rule's code before (reviews r37). The r37 scenario asserts more than the retired r36 scenario did: the detail `aggregate ledger, entry` is checked as well as the rule. `features generate --check` passed, so the `.feature` changes are the generator's. The code-map row for `batch_violations.py` is updated. Size is 174+62 changed lines, within the 1000 limit, and every run passed at `Head:`. There is one minor observation and nothing to fix now.

## Findings

### f1 Minor observation: batch_review.py still cites the retired id reviews r36
- item: -
- where: -
The change retires reviews r36 in favour of r37, but `plugin/scripts/batch_review.py` still cites the old id in two places, and the change does not touch that file. Line 14 of its docstring reads "(batch_violations, reviews r36, i1704)". The comment on the `batch_violations.check(...)` call at line 212 reads "no rule violated (r36, i1704)". The behaviour is correct, because the call now builds r37, but anyone tracing the code from these citations reaches a retired line. Fix: change both citations to `reviews r37, i1704, i1706`.

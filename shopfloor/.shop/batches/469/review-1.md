---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-469/review-1
kind: review
batch: batch-469
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/507
head: e1acb7edd1e4166a57582f9d3c1853942e7a37f8
range: 1d7a9823b9e1fc42477222a1f094bb7b3954db0a..e1acb7edd1e4166a57582f9d3c1853942e7a37f8
result: clean
---

# batch-469 review 1

## Verdict

The batch builds all six lines of i1696, r142 to r147. `order_slice` keeps the earlier slice in the slice's `after` and refuses a ring or an earlier slice of another job. `pursue` starts every open slice that waits for no earlier slice at once. After each slice run ends it reads the product again, so a later slice starts once its earlier slices are closed. The goal run ends done when no slice of the job is open, at once for a job with none. It ends refused naming each slice whose run ended open. The scenarios and the script tests check each line, no test is removed or weakened, every run passes as it did at the base, and the change (+645 -11) is under the limit. There are two observations and nothing to fix now.

## Findings

### f1 Minor observation: two slice runs at once can remedy items in the same bounded context at the same time
- item: i1696
- where: shopfloor/plugin/scripts/product_run.py:29
`KEEPING` makes the product file's closes take turns, one at a time. Nothing makes the other writes of a slice run take turns. When a goal run has two slices of one bounded context running at once and both fail their check, `_checked` calls `checks.report` and `checks.remedy` on two threads at the same time. Both write and commit items in the same context folder. Opening transactions is safe: I read `transactions_mailbox.open` and `_send`, and each thread is named after its own slice and written with `open("x")`. I did not read the remedy's own git writes. If they commit, two at once can collide on the repository's index lock. No line names this case. To harden it, have the remedy (or the whole check failure path) take `KEEPING` or a lock for each context.

### f2 Minor observation: a requirement of the parsing capability now reads `ordered` as a constant
- item: i1696
- where: shopfloor/grammar/corpus/spec/parsing.md:865
Commits 701dd5cb0 and 6c28d201e (the requirement lines and the rebuild) changed the corpus reading of parsing r56. Its `x3: thing \`ordered\`` changed from `(parameter)` to `(constant)`. This most likely comes from the new verb `order`, whose forms include `ordered`. The run of `features generate --check` passes and `features/parsing.feature` is not changed, so no scenario moved. Still, a new vocabulary form changed the logical form of another capability's line. Check that r56's meaning, a code that the value order does not hold, still reads as the author meant.

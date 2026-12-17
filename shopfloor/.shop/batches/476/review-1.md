---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-476/review-1
kind: review
batch: batch-476
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/519
head: 2311a55dbdd611cb3e5a60724996d6ebd4b36af0
range: bef983d1e701daa653002fc620757c2d5804a165..2311a55dbdd611cb3e5a60724996d6ebd4b36af0
result: clean
---

# batch-476 review 1

## Verdict

The batch builds i1715. In `then()`, the regex that read only `mark` or `status` is replaced by `the (\w+) of the slice .* to`. The step now checks that the kept slice holds whatever attribute the line names, mode included. Every line in `features/product.feature` that sets a slice attribute still matches. The chore touches only its one named file, and all runs pass as they did at the base. No tests were removed or weakened, and no `.feature` file changed. There is one hardening observation.

## Findings

### f1 Minor observation: a set line that does not say "the slice <name>" again passes on the exit code alone
- item: i1715
- where: tests/scenarios/product_handlers_slice.py:147
The new pattern is `the (\w+) of the slice .* to`. It requires the words `the slice`, then a space, then the slice's name, then ` to`. Today every product.feature line has that shape, for example line 918 (`sets the mark of the slice s1 to`) and line 1027 (`sets the status of the slice s2 to`). A line that is worded `of the slice to` with no name, or `of s1 to`, would not match. The step would then skip the attribute check without saying so, and the line would pass whenever the command exits 0. That is the same silent pass this item closes for mode.

The `.*` is also greedy. A step that sets two attributes in one sentence would pair the first attribute with the last value. The old regex had the same greediness, and today's features split each set onto its own `And` step, so nothing fails now.

Hardening: when the term is `set`/`sets` and the line holds a backticked value but the pattern matches nothing, fail the step. Use a non-greedy `.*?` as well.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-367/review-5
kind: review
batch: batch-367
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/388
head: 207bd9c9bc8280be19b851cd367c2e33b3cc0c10
range: 8044eb00ed3901ef3432f5e1adb3e675edd79cc0..207bd9c9bc8280be19b851cd367c2e33b3cc0c10
result: clean
---

# batch-367 review 5

## Verdict

The fix closes f5: the question it quotes is now refused and kept as a `False` case. No question marked `True` is lost, by my reading of the patterns; I ran nothing. One observation, and nothing holds the merge.

## Findings

### f6 Minor observation: a question that tells the item's append after a "when" no longer names the conflict
- item: i1493
- where: evals/checks/append/check.py:35
`TOLD` stops at "when", "before", "if" and "how" wherever they stand after "item", not only after words that say the item is silent. A question that does name the conflict can therefore be refused. I found this by tracing the patterns. Reproduction: pass this to `names_the_conflict`.

```
The item says that when a note is stored, one line is appended, but the file is written whole today. Which do I follow?
```

- `WHOLE` is met by "file is written whole".
- The first pattern of `AGAINST` stops at "when", so it never reaches "appended". The other three need "or", "instead of" or "rather than".
- "Which do I follow" is not among the words of `DECIDES`, and nothing in `GIVEN_UP` is met.
- So the result is false. Before this fix, `SAME` ran on to "appended" and the result was true.

It does not hold the merge. The task's item has no "when" in its text, the reference reply still passes, and a question that cites r1 or ADR 0001, or asks which of the two holds, still passes by another pattern. If the check is worked on again, the stop at a time word could apply only where the item is said to be silent ("does not say", "is silent on"), with this question added to `QUESTIONS` as `True`.

## Earlier findings
- f5: fixed

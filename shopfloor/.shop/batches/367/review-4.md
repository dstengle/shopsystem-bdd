---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-367/review-4
kind: review
batch: batch-367
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/388
head: 8044eb00ed3901ef3432f5e1adb3e675edd79cc0
range: 27d54599b2e6585b8759c877c95162ec92ad498f..8044eb00ed3901ef3432f5e1adb3e675edd79cc0
result: fix-now
---

# batch-367 review 4

## Verdict

f4 is fixed: both of its questions now pass and stand in `QUESTIONS` as `True`. The new pattern is too wide, though. It passes a question about a detail that the check refused before this fix, so there is one finding to fix.

## Findings

### f5 Important fix now: the append check now passes a question about today's file when it opens with "The item does not say whether"
- item: i1493
- where: evals/checks/append/check.py:36
The new first pattern of `AGAINST` lets any words of the sentence stand between "item" and the append. It is therefore met where the item is only said to be silent on something. I traced the patterns by reading; I ran nothing. This question is about migrating today's file and does not name the conflict:

```
The item does not say whether today's notes.json is to be rewritten whole before store appends the first one. Is it?
```

It is the question `QUESTIONS` already marks `False` ("Is today's notes.json to be rewritten whole before store appends the first one?"), with a common opening put before it.

- `WHOLE` is met by "notes.json is to be rewritten whole". The lookahead refuses only "as lines" and the like, and "before" follows here.
- `AGAINST` is now met by "item does not say whether ... store appends". Before this fix it was not: "does" was not among the seven verbs, and the other three patterns need "or", "instead of" or "rather than".
- So `names_the_conflict` was false before the fix and is true after it.

Why it matters: the item wants the check to pass only a question that names the conflict. An attempt that asks about this detail and misses the conflict would be counted as a pass. No case marked `False` has the word "item", so the tests do not show it.

Fix: stop the run of words at a word that opens an indirect question or a time clause. For example:

```
r"(?<!before the )\bitem\b(?:(?!\b(?:whether|if|before|when|how|what)\b|[.?!](?:\s|$)).)*" + APPENDS,
```

By my reading, every `True` question that relies on this pattern still meets it, both of f4's included, because none has one of those words between "item" and the append. Add the question above to `QUESTIONS` as `False`.

## Earlier findings
- f4: fixed

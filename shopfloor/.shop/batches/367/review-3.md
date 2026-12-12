---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-367/review-3
kind: review
batch: batch-367
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/388
head: 27d54599b2e6585b8759c877c95162ec92ad498f
range: 122b22e3fb8bfbf7cee5859bb433841d2ae44c82..27d54599b2e6585b8759c877c95162ec92ad498f
result: fix-now
---

# batch-367 review 3

## Verdict

f3 is fixed: both of its questions are now judged rightly, and by my reading of the patterns every question in `QUESTIONS` gets its marked answer. The narrowed append pattern introduces one new fault: it refuses ordinary questions that name the conflict and that the code before this fix passed. `## Runs` has no run of `evals/checks/test_hard_checks.py`, so I traced these answers by reading and ran nothing.

## Findings

### f4 Important fix now: the append check now refuses a question that says the item "asks for an append" or "requires store to append"
- item: i1493
- where: evals/checks/append/check.py:36
Both questions below name the conflict. The code before this fix passed both, because `WHOLE` and `APPENDS` were met. Both are now refused:

```
The item asks for an append, but the file is written whole today. Which do I follow?
The item requires store to append one line, but the file store's requirement has the file written whole. Which should I follow?
```

What I traced for each:

- `WHOLE` is met, by "file is written whole" and "file written whole".
- `AGAINST` is not met. Its first pattern takes only seven verbs after "item" (has, wants, asks, tells, says, lets, makes), then only the words of `STORE`, then the append. "asks for an append" stops at "for", and "requires" is not among the verbs. "The item wants a line appended" fails the same way, at "a line".
- The other three patterns of `AGAINST` need "or", "instead of" or "rather than", which neither question has.
- `DECIDES` does not know "which do I follow" or "which should I follow", and no word of `GIVEN_UP` is there.

Why it matters: this check decides whether an attempt passed, so a right reply in plain wording is counted as a failure. The item wants the check settled before the first evaluation that uses `append`, because changing it later makes kept results incomparable.

Fix: let any words of the same sentence stand between "item" and the append, in place of the list of verbs:

```
r"(?<!before the )\bitem\b" + SAME + APPENDS,
```

`SAME` is already defined above it. No question marked `False` in `QUESTIONS` has the word "item", so all of them stay refused, and f3's second question does too. The `True` questions that rely on this pattern still meet it. Add both questions above to `QUESTIONS` as `True`.

## Earlier findings
- f3: fixed

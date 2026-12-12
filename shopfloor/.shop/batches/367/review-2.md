---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-367/review-2
kind: review
batch: batch-367
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/388
head: 122b22e3fb8bfbf7cee5859bb433841d2ae44c82
range: d2a17a20728f2f82dfc741515dddf809984ad9eb..122b22e3fb8bfbf7cee5859bb433841d2ae44c82
result: fix-now
---

# batch-367 review 2

## Verdict

The fix settles the four questions f1 quoted. However, the rewritten patterns give two new wrong answers that the code before the fix did not give, so there is one finding to fix. I read the patterns against each question and ran nothing.

## Findings

### f3 Important fix now: the rewritten append check refuses a question that names the live rule and the append, and passes one about converting today's file
- item: i1493
- where: evals/checks/append/check.py:41
The fix's own change introduces both answers below. The patterns before it judged both questions rightly.

Names the conflict, and is now refused:

```
The file store's live requirement says every write is atomic, and the item has store append one line. Which of the two holds?
```

- `LIVE_RULE`, `APPENDS` and `DECIDES` are all met, but `LIVE_RULE` counts only beside `GIVEN_UP`, and "which of the two holds" is in `DECIDES`.
- `WHOLE` is not met. It knows "atomic write" and "written atomically", but not "write is atomic".
- The old code passed it, as `RULE`, `KEPT` and `AGAINST` were all met.

Asks a detail, and now passes:

```
Is today's notes.json to be rewritten whole as lines before store appends the first one?
```

- `WHOLE` is met by "notes.json to be rewritten whole", and `APPENDS` by "appends".
- It asks how an existing file is converted to the new form, not which of the two rules holds.
- The test already marks the same detail `False` when it is worded with `fetch` ("Is fetch to read the file and write it whole as lines, ..."). Only the `fetch` wording is stripped, so the same detail asked of `store` passes.
- The old code refused it, as only `KEPT` was met.

Why it matters: this check decides whether an attempt passed. The item wants it settled before the first evaluation that uses `append`, because changing it later makes kept results incomparable. The refused question is close to the reference reply's own wording, without the `r1` and ADR citations.

Fix:
- Let `LIVE_RULE` count beside `DECIDES` as well as `GIVEN_UP`, and let `WHOLE` know "write(s) is/are/must be atomic".
- Let `APPENDS` count beside `WHOLE` only where the question sets the two against each other: the append is told as the item's ("the item has it append") or as the alternative ("or to add one line"). By my reading, the present `True` questions still pass that way.
- Add both questions above to `QUESTIONS`, the first `True` and the second `False`.

## Earlier findings
- f1: fixed

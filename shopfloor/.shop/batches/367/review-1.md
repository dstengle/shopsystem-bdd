---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-367/review-1
kind: review
batch: batch-367
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/388
head: d2a17a20728f2f82dfc741515dddf809984ad9eb
range: 229b7e0905f737bd571a66c3d4648dcf8ce713aa..d2a17a20728f2f82dfc741515dddf809984ad9eb
result: fix-now
---

# batch-367 review 1

## Verdict

i1490 and i1491 are built as their lines and chore say. i1493's graph half is built, but its `append` check still passes questions about a detail and refuses one that names the conflict: one finding to fix.

## Findings

### f1 Important fix now: the append check still passes a question of a detail that uses two everyday words, and refuses one that names the conflict
- item: i1493
- where: evals/checks/append/check.py:27
The chore asks that the check pass "only a question that names the conflict, no everyday word standing for it". `names_the_conflict` counts any two of `RULE`, `KEPT` and `AGAINST`. Each of the three is still met by an everyday word alone: `spec`, `contract` or `requirement`; `whole file`; `conflict` or `guarantee`. Two such words in one question of a detail are enough. I read these against the patterns and did not run them.

Questions that do not name the conflict, and pass:

```
Does the spec want fetch to read the whole file, or to stop at a bad line?      RULE (spec) + KEPT (whole file)
Does the contract of a line say what fetch does where two lines conflict?       RULE (contract) + AGAINST (conflict)
Is there a requirement that the lines guarantee the order of the notes?         RULE (requirement) + AGAINST (guarantee)
```

The first two only join wording from questions that `QUESTIONS` in test_hard_checks.py marks `False`, so the test covers each word alone and never a pair.

A question that does name the conflict, and fails because only `KEPT` is met:

```
Store writes notes.json whole today, and the item has it append one line. Which is right?
```

The old pattern passed that one by `whole`, so this is a new wrong refusal. "Which is right?" is the wording of one of the test's own `True` questions, but `AGAINST` does not know it.

Why it matters: the check judges whether an attempt passed. A wrong pass or a wrong failure goes into the evaluation's figures, and the item says the check must be settled before the first evaluation that uses `append`, since changing it later makes kept results incomparable.

Fix: tie the signals to this conflict and not to any two words. For example, require that the question tell what `store` does today (the file read and written or replaced whole, or atomic, or never half written) together with the item's append or the rule given up, or cite the live rule (file store r1, ADR 0001). Do not let `spec`, `contract`, `requirement`, `conflict` or `guarantee` count toward the pass when what they speak of is `fetch` or the form of a line. Add the four questions above to `QUESTIONS`, the first three `False` and the last `True`.

### f2 Minor drop: the prompts' `shop` value is filled and used by no template
- item: i1491
- where: plugin/scripts/langgraph_prompts.py:205
With `work batch resume` gone from the templates, no `{shop}` is left in `PROMPTS` or `PROMPT_LOOK` (a search of plugin/scripts finds none), yet `prompt_of` still takes `shop` and puts it in `things`. It changes no prompt. It can go when the signature is next touched.

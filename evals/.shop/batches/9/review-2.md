---
id: review/missingmass.io/shopsystem/evals/batch-9/review-2
kind: review
batch: batch-9
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/473
head: 25fc24dfcf2cb3e0fa68663c765c2269ee95bb90
range: 08bed518ba37a4942b6e9cc309b9b825f0a5c20f..25fc24dfcf2cb3e0fa68663c765c2269ee95bb90
result: clean
---

# batch-9 review 2

## Verdict

The fix builds r38 as written. Mentions are now counted against every planted finding, and the r38 binding now only passes under r38's own condition. f1 is fixed. One edge is left that no line covers, recorded as an observation.

## Findings

### f3 Minor observation: a finding that borders several planted findings and mentions only one unbordered planted finding keeps the nearest without being named
- item: i9
- where: evals/scripts/attempt_review.py:169
Take a fix now finding that borders two or more planted findings and mentions exactly one planted finding, where that one is elsewhere and is not among those it borders. Now `mentioned` has length 1 and `named` is empty. So `mine` falls back to the nearest bordered planted finding and `confirm` is False. The finding holds a planted finding its words never name, and it is not printed for the person to confirm. Before the fix, `named` was empty and `len(named) != 1` named it.

No line requires the old behaviour. r37 covers "mentions no planted finding", r38 covers "mentions at least two" and r36 covers a mentioned bordered one, so this case falls between them.

Reproduction with the real task `review-seeded`: a fix now finding at `notes.py:42` borders d1 and d3, and its text matches only d2's words (d2 is in `tests/scenarios/test_notes.py`). It holds whichever of d1 and d3 is nearer, and it is not named.

If this case should be confirmed, it needs a requirement line. The code would then set `confirm` when `named` is empty, as well as when `len(mentioned) != 1`.

## Earlier findings
- f1: fixed

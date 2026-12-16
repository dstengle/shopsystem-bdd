---
id: review/missingmass.io/shopsystem/evals/batch-9/review-1
kind: review
batch: batch-9
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/473
head: 08bed518ba37a4942b6e9cc309b9b825f0a5c20f
range: 8d9983d0bb8e00e7650e6ae1b8fd1b3350cec55d..08bed518ba37a4942b6e9cc309b9b825f0a5c20f
result: fix-now
---

# batch-9 review 1

## Verdict

The batch builds all twelve lines of i9 except one: r38 is built wrong. A fix now finding next to two or more planted findings is named only when it mentions some of the findings it borders. It is not named when it also mentions planted findings elsewhere, though the line says it should be. There is one finding to fix and one observation. The change is 14 files, +790 -40, under the 1000-line limit. Every Python file it touches is 300 lines or fewer. The code map covers only `shopfloor/`, so these new `evals/` files need no row in it.

## Findings

### f1 Important fix now: a fix now finding that borders several planted findings is not named when it mentions only one of those but others elsewhere
- item: i9
- where: evals/scripts/attempt_review.py:168
r38 says: when a fix now finding borders at least two planted findings and mentions at least two, the run names it. The vocabulary defines "mention" as the finding's title or text holding a planted finding's words. That definition does not limit it to the findings it borders. `matched` only tests the words of planted findings the finding borders, and `confirm` counts only those:

```
named = [s for s in near if re.search(seeds[s]["names"], ...)]
... "confirm": len(near) > 1 and len(named) != 1
```

So a finding that borders two planted findings, mentions one of them, and also mentions a planted finding elsewhere is not named. r38 says it must be.

This happens with the real task `review-seeded`. A fix now finding at `notes.py:42` borders d1 (40–42) and d3 (42). Say its text says "the restore is not refused". That matches d1's `refus` and also d2's `refus`; d2 is in `tests/scenarios/test_notes.py`. The finding mentions two planted findings, but `named` is `[d1]`, `confirm` is False, and the finding is never printed for the person to confirm.

The r38 scenario does not catch this. In its binding, p3 and p4 are only mentioned, so `line_of` places them far away. `named` comes out empty, and the scenario passes through the r37 path ("mentions none"). It never tests the "mentions two or more" condition.

Fix: work out which planted findings the finding mentions across all of `seeds`, not just `near`. Keep `named ∩ near` for what the finding holds (r36). Set `confirm` from the full set: `len(near) > 1 and len(mentioned) != 1`, or simply whenever two or more are mentioned. Then make the r38 binding give a case that only passes under r38's own condition, for example one that also mentions a bordered planted finding.

### f2 Minor observation: a seeds.toml with a missing key or a bad regular expression crashes the attempt instead of refusing it
- item: -
- where: evals/scripts/attempt_review.py:78
`seeds_of` refuses only an unreadable file or invalid TOML. A table with no `file`, `lines` or `names` raises `KeyError` later, in `distance` or `matched`. A `names` value that is not a valid regular expression raises `re.error` from `re.search`. Both happen in the middle of an attempt, after the prepared change is committed and the review has run, and the error names no standard task. The two seeds files committed today are well formed, so no current task hits this. Reproduction: delete `names` from `[d4]` in `checks/review-seeded/seeds.toml` and run the evaluation `reviewer-haiku`. The first fix now finding in `notes.py` near line 28 crashes the run. Checking each table's keys and compiling `names` in `seeds_of` would turn this into a refusal that names the task.

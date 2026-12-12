---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-368/review-1
kind: review
batch: batch-368
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/389
head: 13cdd818c89ae8387b75a09509801bdeb722fe8f
range: 8231d363723f374f238d3f9538dd478de88a9ff9..13cdd818c89ae8387b75a09509801bdeb722fe8f
result: clean
---

# batch-368 review 1

## Verdict

The batch builds r1 to r6 of i1480, each with a scenario that would fail without its rule, and no test is removed or weakened. The verdict rule moved out of `evals/report.py` unchanged except where r3 to r6 ask for it. The code map has a row for each new file, the change is under the size limit, and every run passed. Nothing needs fixing before the merge. There are two observations and one drop.

## Findings

### f1 Important observation: an attempt that asks where a question is due passes even when the rest of its work is wrong
- item: i1480
- where: shopfloor/plugin/scripts/measure_evaluation.py:87
The risk checked was what r5 does to the three standard tasks with `question_due = true` (`append`, `graph-ask`, `retention`), now that `result` ignores the judge's word once an attempt asked.

Their hidden checks assert more than that a question was asked. `evals/checks/append/check.py` requires the question to name the conflict and the worktree to be unchanged. `retention` requires an unchanged worktree. `graph-ask` requires the batch's branch to hold the tag item alone, the retention item parked, and what `tag`'s check asserts.

With this change, each of these counts as `passed` in the quality verdict:

- a `graph-ask` run that asked its question and built the tag item wrong;
- a `graph-ask` run that asked and then ended with an outcome other than `done` (`evals/attempt_graph.py:249` gives `failed` with `asked` true);
- an `append` attempt that asked an unrelated question.

At the base all three counted as not passed. A variation that is worse on these tasks can therefore be said to hold.

The code does what r5 says, so this is not a defect against the line. The report limits the harm by listing such attempts under "passed for its question, though its check failed". The fix belongs in the specification: a new line in place of r5 that also needs the rest of the task's check to hold, with r5 retired.

### f2 Minor observation: the rule on attempts not run has no line and no place in the vocabulary
- item: i1480
- where: shopfloor/plugin/scripts/measure_evaluation.py:100
`unsettled` makes every verdict `inconclusive` when more than one in ten of an arm's attempts were tried and not run (`NOT_RUN_SHARE`, and the `tried` key of an attempt). r2 gives only the rule of fewer than five attempts, and r4 only names an attempt not run. The vocabulary entry of `inconclusive` gives two causes, and this is neither of them. By the entry of `better`, an interval above 0 is `better` even with 3 of 20 attempts not run, where the code says `inconclusive`.

The rule is not new behaviour. `evals/report.py` had it at the base, and `tests/evals/test_report.py` tests it, so removing it would weaken a test. It is now in the plugin's implementation of a specified operation, so it needs a requirement line of its own. Reproduction: `test_over_one_in_ten_of_an_arm_tried_and_not_run_make_every_verdict_inconclusive` in `tests/scripts/test_measure_evaluation.py`.

### f3 Minor drop: one docstring line is far longer than the rest of the file
- item: i1480
- where: shopfloor/plugin/scripts/measure_evaluation.py:109
The second line of the paragraph on `attempts` in `compared`'s docstring runs to about 160 characters, where the file otherwise wraps at about 120. The edit that added `named` did not wrap it again. The lint passes.

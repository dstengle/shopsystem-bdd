---
id: review/missingmass.io/shopsystem/evals/batch-1/review-1
kind: review
batch: batch-1
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/457
head: 29218e3dc39ae012eed791fb5eb628d1ea5a1cff
range: fe40ce55bc07d636a4aeba1c82c21ba93c3aa420..29218e3dc39ae012eed791fb5eb628d1ea5a1cff
result: clean
---

# batch-1 review 1

## Verdict

The batch builds all seven lines of i1. `result` gives `not passed` to a broken attempt, `not passed` to an attempt that asks a question where none is due, `passed` and `not passed` by the hidden check where a question is due, and returns no result for an attempt not run. `compared` names every attempt that is broken or not run and returns the three verdicts. `unsettled` makes every verdict inconclusive when an arm has fewer than five attempts of a task. I checked the moved `measure_evaluation.py` and `report.py` against shopfloor's `plugin/scripts/measure_evaluation.py` and `evals/report.py`: the constants, functions and rules match, so behaviour is unchanged, as the item's Notes ask. Nothing needs fixing now. Four observations follow.

## Findings

### f1 Minor observation: r2 counts only attempts that ran, while the line says attempts
- item: i1
- where: evals/scripts/measure_evaluation.py:96
`unsettled` counts `ran[arm]`, which leaves out attempts that are `not run`. The line says "fewer than five attempts of the standard task", and the model counts a `not run` attempt as an attempt. Take an arm with five attempts of a task where one is `not run` because a limit left it out. The line does not make the verdicts inconclusive, but the code does (`test_an_attempt_not_run_is_no_attempt_of_its_task` asserts this). Shopfloor's rule behaves the same way, so the move is faithful. The gap is in the line's wording, not the code: a later line could say "fewer than five attempts that are not `not run`". The rule that more than one in ten attempts tried and not run makes every verdict inconclusive (`NOT_RUN_SHARE`) is likewise built without a line of its own; only the vocabulary's `inconclusive` states it.

### f2 Minor observation: the binding for "does not set the standing of the verdict v4" checks a made-up evaluation, not e1
- item: i1
- where: evals/tests/scenarios/test_evaluations.py:114
In `sets_standing`, the `does not set` branch only checks `world["other"]`. That is a second, fully settled evaluation built in the When step, and it never depends on e1's attempts. So the scenario's last Then passes whatever `compared` does for e1. The step proves nothing beyond its Given. It neither weakens nor removes an existing test, and the other Thens of g2 do check e1.

### f3 Minor observation: an attempt whose task is not among the standard tasks crashes the comparison
- item: -
- where: evals/scripts/measure_evaluation.py:88
`result` looks up `tasks[attempt["task"]]` directly. An attempt naming a task missing from the plan raises `KeyError` instead of being refused. `report.planned` only builds attempts from the plan's tasks, so no caller sends such an attempt today. This is hardening only.

### f4 Minor observation: spec decisions check fails, and no test run is among the checks
- item: -
- where: -
`shop spec decisions --check` failed at `Head:` and also at the base (`spec/decisions/index.md is not what shop spec decisions writes`), so the batch did not cause it. `## Runs` has no pytest run for `evals/tests`, so nothing here shows that the new scenarios and unit tests pass. The evals context also has no code map (`evals/docs/reference/code-map.md` does not exist). The four Python files this batch adds to evals (`measure_evaluation.py`, `report.py` and two test files) therefore have no row anywhere. Shopfloor's map still lists its own copies until the removal item lands.

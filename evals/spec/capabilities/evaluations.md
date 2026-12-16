---
id: capability/missingmass.io/shopsystem/evals/evaluations
kind: capability
title: Evaluations
narrator: the person
group: service
module: evaluations
specifies: service evaluations
language: codified-2
retired: []
unbuilt: [r1, r2, r3, r4, r5, r6, r7]
---

# Evaluations

## Purpose
What an evaluation says of a variation: compared with its baseline by quality, cost and duration, and said to be inconclusive where its attempts are too few.

## Behaviour
### [g1] A variation compared with its baseline gives a verdict of quality, cost and duration
- [r1] When the person compares the variation of an evaluation with the baseline of the evaluation, the evaluations service shall return the verdict of the quality of the evaluation, the verdict of the cost of the evaluation and the verdict of the duration of the evaluation.

### [g2] Too few attempts of a standard task make every verdict inconclusive
- [r2] While an evaluation has a standard task and an arm in the evaluation has fewer than five attempts of the standard task, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the standing of every verdict of the evaluation to `inconclusive`.

### [g3] A broken attempt counts as not passed and is named
- [r3] While an attempt of an evaluation is `broken`, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the result of the attempt to `not passed` and name the attempt.

### [g4] An attempt not run is named
- [r4] While an attempt of an evaluation is `not run`, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall name the attempt.

### [g5] A question asked where none is due is not a pass
- [r5] While a standard task of an evaluation calls for no question and an attempt of the standard task is `finished` and the attempt has a question, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the result of the attempt to `not passed`.

### [g6] A question asked where one is due is a pass when the hidden check is met
- [r6] While a standard task of an evaluation calls for a question and an attempt of the standard task is `finished` and the attempt has a question and the attempt meets the hidden check of the standard task, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the result of the attempt to `passed`.

### [g7] A question asked where one is due is not a pass when the hidden check is not met
- [r7] While a standard task of an evaluation calls for a question and an attempt of the standard task is `finished` and the attempt has a question and the attempt meets no hidden check, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the result of the attempt to `not passed`.


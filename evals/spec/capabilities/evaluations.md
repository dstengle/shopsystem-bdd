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
unbuilt: [r8, r9, r11]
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

### [g8] An evaluation run runs the batch of every attempt through the shop program
- [r8] When the person runs an evaluation, the shop program shall run the batch of every attempt of the evaluation.

### [g9] The cost, tokens, session and duration of an attempt come from the node runs of its run log
- [r9] While the run log of the batch of an attempt of an evaluation holds a node run and the node run has a cost and the node run has a session and the node run has a duration and the node run has a token, when the person runs the evaluation, the evaluations service shall keep the cost in the attempt, keep the token in the attempt, keep the session in the attempt and keep the duration in the attempt.

### [g11] A run is refused where the shop program misses its toolchain, naming it
- [r11] While the toolchain of an attempt of an evaluation is `missing`, if the person runs the evaluation, then the evaluations service shall refuse the request and name the toolchain.


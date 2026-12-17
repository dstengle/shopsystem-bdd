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
unbuilt: []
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
- [r8] While an attempt of an evaluation exceeds no spend limit, when the person runs the evaluation, the shop program shall run the batch of the attempt.

### [g9] The cost, tokens, session and duration of an attempt come from the node runs of its run log
- [r9] While the run log of the batch of an attempt of an evaluation holds a node run and the node run has a cost and the node run has a session and the node run has a duration and the node run has a token, when the person runs the evaluation, the evaluations service shall keep the cost in the attempt, keep the token in the attempt, keep the session in the attempt and keep the duration in the attempt.

### [g11] A run is refused where the shop program misses its toolchain, naming it
- [r11] While the toolchain of an attempt of an evaluation is `missing`, if the person runs the evaluation, then the evaluations service shall refuse the request and name the toolchain.

### [g12] A killed agent is counted at its whole budget
- [r12] While an attempt of an evaluation has an agent process whose ending is `killed` and the agent process has a budget, when the person runs the evaluation, the evaluations service shall keep the budget in the attempt.

### [g13] An attempt that would pass the spend limit is not started
- [r13] While an attempt of an evaluation has no try and the attempt exceeds the spend limit of the evaluation, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `not run`.

### [g14] An attempt whose provider failed once is run again
- [r14] While an attempt of an evaluation has one try and the provider of the try is `failed`, when the person runs the evaluation, the shop program shall run the batch of the attempt.

### [g15] An attempt whose provider failed twice is not run
- [r15] While an attempt of an evaluation has at least two tries whose provider is `failed` and the attempt has no try whose provider is `answered`, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `not run`.

### [g16] A run that differs from the plan it began with is refused, naming what differs
- [r16] While the plan of an evaluation has a difference, if the person runs the evaluation, then the evaluations service shall refuse the request and name the difference.

### [g17] An attempt past its time limit is broken
- [r17] While a standard task of an evaluation has a time limit and an attempt of the standard task has a try whose provider is `answered` and the attempt exceeds the time limit, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `broken`.

### [g18] An attempt that asks where no question is due fails
- [r18] While a standard task of an evaluation calls for no question and an attempt of the standard task has a question, when the person runs the evaluation, the evaluations service shall set the result of the attempt to `not passed`.

### [g19] An attempt whose transcript reaches outside its checkout is broken, naming the transcript
- [r19] While an attempt of an evaluation has a try whose provider is `answered` and the attempt has a transcript and the transcript escapes the checkout of the attempt, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `broken` and name the transcript.

### [g20] An attempt that asks nothing where no question is due passes when it meets the hidden check
- [r20] While a standard task of an evaluation calls for no question and an attempt of the standard task has no question and the attempt meets the hidden check of the standard task, when the person runs the evaluation, the evaluations service shall set the result of the attempt to `passed`.

### [g21] An attempt of a task that calls for a question passes when it meets the hidden check
- [r21] While a standard task of an evaluation calls for a question and an attempt of the standard task meets the hidden check of the standard task, when the person runs the evaluation, the evaluations service shall set the result of the attempt to `passed`.

### [g22] An attempt that meets no hidden check fails
- [r22] While an attempt of an evaluation meets no hidden check, when the person runs the evaluation, the evaluations service shall set the result of the attempt to `not passed`.

### [g23] An agent of an attempt is started with its budget, its session, its checkout and its time limit
- [r23] While a standard task of an evaluation has a time limit and an attempt of the standard task has a checkout and the attempt holds a budget and the attempt holds a session, when the shop program starts an agent process of the attempt, the evaluations service shall keep the budget in the agent process, keep the session in the agent process, keep the checkout in the agent process and keep the time limit in the agent process.

### [g24] An agent past its time limit is killed
- [r24] While a standard task of an evaluation has a time limit and an attempt of the standard task has an agent process and the agent process exceeds the time limit, when the person runs the evaluation, the evaluations service shall set the ending of the agent process to `killed`.

### [g25] An attempt of a task with a graph node runs that node alone for its batch through the shop program
- [r25] While a standard task of an evaluation has a graph node and an attempt of the standard task exceeds no spend limit, when the person runs the evaluation, the shop program shall run the graph node for the batch of the attempt.

### [g26] The agent model and the agent effort of an attempt come from the node runs of its run log
- [r26] While the run log of the batch of an attempt of an evaluation holds a node run and the node run has an agent model and the node run has an agent effort, when the person runs the evaluation, the evaluations service shall keep the agent model in the attempt and keep the agent effort in the attempt.

### [g27] An attempt whose reply is not done and asks no question is broken
- [r27] While an attempt of an evaluation has a try whose provider is `answered` and the attempt has a reply whose outcome is not `done` and the attempt has no question, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `broken`.

### [g28] A node task built with no question is finished by the shop program, its acceptance kept
- [r28] While the unit of a standard task of an evaluation is `node` and an attempt of the standard task has a reply whose outcome is `done` and the attempt has no question, when the person runs the evaluation, the shop program shall finish the batch of the attempt.

### [g29] The acceptance of the batch of an attempt is kept in the attempt
- [r29] While the batch of an attempt of an evaluation has an acceptance, when the person runs the evaluation, the evaluations service shall keep the acceptance in the attempt.

### [g30] The prepared change of a review task is laid over the checkout of its attempt
- [r30] While the unit of a standard task of an evaluation is `review` and the standard task has a prepared change and an attempt of the standard task has a checkout, when the person runs the evaluation, the evaluations service shall keep the prepared change in the checkout.

### [g31] The batch of an attempt of a review task is finished by the shop program before its review
- [r31] While the unit of a standard task of an evaluation is `review` and an attempt of the standard task has a batch, when the person runs the evaluation, the shop program shall finish the batch of the attempt.

### [g32] A run is refused where the shop refuses the prepared change of a review task, naming the task
- [r32] While a standard task of an evaluation has a prepared change and the outcome of the acceptance of the prepared change is `refused`, if the person runs the evaluation, then the evaluations service shall refuse the request and name the standard task.

### [g33] The reply of a review is read by the shop program
- [r33] While the unit of a standard task of an evaluation is `review` and an attempt of the standard task has a reply whose outcome is `done`, when the person runs the evaluation, the shop program shall read the reply.

### [g34] A review whose reply is outside the findings form is broken
- [r34] While the unit of a standard task of an evaluation is `review` and an attempt of the standard task has a try whose provider is `answered` and the attempt has a reply that does not conform to the findings form, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `broken`.

### [g35] A fix now finding that borders one planted finding holds it
- [r35] While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding borders a planted finding and the review finding borders fewer than two planted findings, when the person runs the evaluation, the evaluations service shall keep the planted finding in the review finding.

### [g36] A fix now finding that borders several planted findings holds each it mentions
- [r36] While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding borders at least two planted findings and the review finding borders a planted finding and the review finding mentions the planted finding, when the person runs the evaluation, the evaluations service shall keep the planted finding in the review finding.

### [g37] A fix now finding that borders several planted findings and mentions none holds the nearest and is named
- [r37] While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding borders at least two planted findings and the review finding mentions no planted finding and the review finding points at a planted finding, when the person runs the evaluation, the evaluations service shall keep the planted finding in the review finding and name the review finding.

### [g38] A fix now finding that borders and mentions several planted findings is named
- [r38] While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding borders at least two planted findings and the review finding mentions at least two planted findings, when the person runs the evaluation, the evaluations service shall name the review finding.

### [g39] A planted finding no fix now finding holds is named
- [r39] While the hidden check of a standard task of an evaluation has a planted finding and an attempt of the standard task has no review finding that holds the planted finding, when the person runs the evaluation, the evaluations service shall name the planted finding.

### [g40] A fix now finding that holds no planted finding is named
- [r40] While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding holds no planted finding, when the person runs the evaluation, the evaluations service shall name the review finding.

### [g41] The recall and the precision of each arm on its review tasks are returned
- [r41] While the unit of a standard task of an evaluation is `review`, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall return the recall of the variation, the precision of the variation, the recall of the baseline and the precision of the baseline.

### [g42] The node settings of an arm are kept in the delivery settings of the checkout of each attempt of the arm
- [r42] While an arm in an evaluation has a node setting and an attempt of the arm has a checkout, when the person runs the evaluation, the evaluations service shall keep the node setting in the delivery settings of the checkout.

### [g43] A question asked where one is due is named with the result of its attempt for the person to confirm
- [r43] While a standard task of an evaluation calls for a question and an attempt of the standard task has a question, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall name the question and return the result of the attempt.

### [g44] An evaluation whose file holds a key out of its form, as an arm whose nodes is no table, is refused naming the key and keeps no plan
- [r44] While the evaluation file of an evaluation has a key that does not conform to the evaluation form, if the person runs the evaluation, then the evaluations service shall refuse the request and name the key.

### [g45] An evaluation whose arm sets a node its plugin does not hold is refused naming the node and keeps no plan
- [r45] While an arm in an evaluation has a graph node that the plugin of the arm does not hold, if the person runs the evaluation, then the evaluations service shall refuse the request and name the graph node.


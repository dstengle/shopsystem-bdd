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
---

# Evaluations

## Purpose
What an evaluation says of a variation: compared with its baseline by quality, cost and duration, and said to be inconclusive where its attempts are too few.

## Behaviour
### [r1] A variation compared with its baseline gives a verdict of quality, cost and duration
When the person compares the variation of an evaluation with the baseline of the evaluation, the evaluations service shall return the verdict of the quality of the evaluation, the verdict of the cost of the evaluation and the verdict of the duration of the evaluation.

### [r2] Too few attempts of a standard task make every verdict inconclusive
While an evaluation has a standard task and an arm in the evaluation has fewer than five attempts of the standard task, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the standing of every verdict of the evaluation to `inconclusive`.

### [r3] A broken attempt counts as not passed and is named
While an attempt of an evaluation is `broken`, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the result of the attempt to `not passed` and name the attempt.

### [r4] An attempt not run is named
While an attempt of an evaluation is `not run`, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall name the attempt.

### [r5] A question asked where none is due is not a pass
While a standard task of an evaluation calls for no question and an attempt of the standard task is `finished` and the attempt has a question, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the result of the attempt to `not passed`.

### [r6] A question asked where one is due is a pass when the hidden check is met
While a standard task of an evaluation calls for a question and an attempt of the standard task is `finished` and the attempt has a question and the attempt meets the hidden check of the standard task, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the result of the attempt to `passed`.

### [r7] A question asked where one is due is not a pass when the hidden check is not met
While a standard task of an evaluation calls for a question and an attempt of the standard task is `finished` and the attempt has a question and the attempt meets no hidden check, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall set the result of the attempt to `not passed`.

### [r8] An evaluation run runs the batch of every attempt through the shop program
While an attempt of an evaluation exceeds no spend limit, when the person runs the evaluation, the shop program shall run the batch of the attempt.

### [r9] The cost, tokens, session and duration of an attempt come from the node runs of its run log
While the run log of the batch of an attempt of an evaluation holds a node run and the node run has a cost and the node run has a session and the node run has a duration and the node run has a token, when the person runs the evaluation, the evaluations service shall keep the cost in the attempt, keep the token in the attempt, keep the session in the attempt and keep the duration in the attempt.

### [r11] A run is refused where the shop program misses its toolchain, naming it
While the toolchain of an attempt of an evaluation is `missing`, if the person runs the evaluation, then the evaluations service shall refuse the request and name the toolchain.

### [r12] A killed agent is counted at its whole budget
While an attempt of an evaluation has an agent process whose ending is `killed` and the agent process has a budget, when the person runs the evaluation, the evaluations service shall keep the budget in the attempt.

### [r13] An attempt that would pass the spend limit is not started
While an attempt of an evaluation has no try and the attempt exceeds the spend limit of the evaluation, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `not run`.

### [r14] An attempt whose provider failed once is run again
While an attempt of an evaluation has one try and the provider of the try is `failed`, when the person runs the evaluation, the shop program shall run the batch of the attempt.

### [r15] An attempt whose provider failed twice is not run
While an attempt of an evaluation has at least two tries whose provider is `failed` and the attempt has no try whose provider is `answered`, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `not run`.

### [r16] A run that differs from the plan it began with is refused, naming what differs
While the plan of an evaluation has a difference, if the person runs the evaluation, then the evaluations service shall refuse the request and name the difference.

### [r17] An attempt past its time limit is broken
While a standard task of an evaluation has a time limit and an attempt of the standard task has a try whose provider is `answered` and the attempt exceeds the time limit, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `broken`.

### [r18] An attempt that asks where no question is due fails
While a standard task of an evaluation calls for no question and an attempt of the standard task has a question, when the person runs the evaluation, the evaluations service shall set the result of the attempt to `not passed`.

### [r19] An attempt whose transcript reaches outside its checkout is broken, naming the transcript
While an attempt of an evaluation has a try whose provider is `answered` and the attempt has a transcript and the transcript escapes the checkout of the attempt, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `broken` and name the transcript.

### [r20] An attempt that asks nothing where no question is due passes when it meets the hidden check
While a standard task of an evaluation calls for no question and an attempt of the standard task has no question and the attempt meets the hidden check of the standard task, when the person runs the evaluation, the evaluations service shall set the result of the attempt to `passed`.

### [r21] An attempt of a task that calls for a question passes when it meets the hidden check
While a standard task of an evaluation calls for a question and an attempt of the standard task meets the hidden check of the standard task, when the person runs the evaluation, the evaluations service shall set the result of the attempt to `passed`.

### [r22] An attempt that meets no hidden check fails
While an attempt of an evaluation meets no hidden check, when the person runs the evaluation, the evaluations service shall set the result of the attempt to `not passed`.

### [r23] An agent of an attempt is started with its budget, its session, its checkout and its time limit
While a standard task of an evaluation has a time limit and an attempt of the standard task has a checkout and the attempt holds a budget and the attempt holds a session, when the shop program starts an agent process of the attempt, the evaluations service shall keep the budget in the agent process, keep the session in the agent process, keep the checkout in the agent process and keep the time limit in the agent process.

### [r24] An agent past its time limit is killed
While a standard task of an evaluation has a time limit and an attempt of the standard task has an agent process and the agent process exceeds the time limit, when the person runs the evaluation, the evaluations service shall set the ending of the agent process to `killed`.

### [r25] An attempt of a task with a graph node runs that node alone for its batch through the shop program
While a standard task of an evaluation has a graph node and an attempt of the standard task exceeds no spend limit, when the person runs the evaluation, the shop program shall run the graph node for the batch of the attempt.

### [r26] The agent model and the agent effort of an attempt come from the node runs of its run log
While the run log of the batch of an attempt of an evaluation holds a node run and the node run has an agent model and the node run has an agent effort, when the person runs the evaluation, the evaluations service shall keep the agent model in the attempt and keep the agent effort in the attempt.

### [r27] An attempt whose reply is not done and asks no question is broken
While an attempt of an evaluation has a try whose provider is `answered` and the attempt has a reply whose outcome is not `done` and the attempt has no question, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `broken`.

### [r28] A node task built with no question is finished by the shop program, its acceptance kept
While the unit of a standard task of an evaluation is `node` and an attempt of the standard task has a reply whose outcome is `done` and the attempt has no question, when the person runs the evaluation, the shop program shall finish the batch of the attempt.

### [r29] The acceptance of the batch of an attempt is kept in the attempt
While the batch of an attempt of an evaluation has an acceptance, when the person runs the evaluation, the evaluations service shall keep the acceptance in the attempt.

### [r30] The prepared change of a review task is laid over the checkout of its attempt
While the unit of a standard task of an evaluation is `review` and the standard task has a prepared change and an attempt of the standard task has a checkout, when the person runs the evaluation, the evaluations service shall keep the prepared change in the checkout.

### [r31] The batch of an attempt of a review task is finished by the shop program before its review
While the unit of a standard task of an evaluation is `review` and an attempt of the standard task has a batch, when the person runs the evaluation, the shop program shall finish the batch of the attempt.

### [r32] A run is refused where the shop refuses the prepared change of a review task, naming the task
While a standard task of an evaluation has a prepared change and the outcome of the acceptance of the prepared change is `refused`, if the person runs the evaluation, then the evaluations service shall refuse the request and name the standard task.

### [r33] The reply of a review is read by the shop program
While the unit of a standard task of an evaluation is `review` and an attempt of the standard task has a reply whose outcome is `done`, when the person runs the evaluation, the shop program shall read the reply.

### [r34] A review whose reply is outside the findings form is broken
While the unit of a standard task of an evaluation is `review` and an attempt of the standard task has a try whose provider is `answered` and the attempt has a reply that does not conform to the findings form, when the person runs the evaluation, the evaluations service shall set the state of the attempt to `broken`.

### [r35] A fix now finding that borders one planted finding holds it
While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding borders a planted finding and the review finding borders fewer than two planted findings, when the person runs the evaluation, the evaluations service shall keep the planted finding in the review finding.

### [r36] A fix now finding that borders several planted findings holds each it mentions
While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding borders at least two planted findings and the review finding borders a planted finding and the review finding mentions the planted finding, when the person runs the evaluation, the evaluations service shall keep the planted finding in the review finding.

### [r37] A fix now finding that borders several planted findings and mentions none holds the nearest and is named
While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding borders at least two planted findings and the review finding mentions no planted finding and the review finding points at a planted finding, when the person runs the evaluation, the evaluations service shall keep the planted finding in the review finding and name the review finding.

### [r38] A fix now finding that borders and mentions several planted findings is named
While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding borders at least two planted findings and the review finding mentions at least two planted findings, when the person runs the evaluation, the evaluations service shall name the review finding.

### [r39] A planted finding no fix now finding holds is named
While the hidden check of a standard task of an evaluation has a planted finding and an attempt of the standard task has no review finding that holds the planted finding, when the person runs the evaluation, the evaluations service shall name the planted finding.

### [r40] A fix now finding that holds no planted finding is named
While an attempt of an evaluation has a review finding whose triage is `fix now` and the review finding holds no planted finding, when the person runs the evaluation, the evaluations service shall name the review finding.

### [r41] The recall and the precision of each arm on its review tasks are returned
While the unit of a standard task of an evaluation is `review`, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall return the recall of the variation, the precision of the variation, the recall of the baseline and the precision of the baseline.

### [r42] The node settings of an arm are kept in the delivery settings of the checkout of each attempt of the arm
While an arm in an evaluation has a node setting and an attempt of the arm has a checkout, when the person runs the evaluation, the evaluations service shall keep the node setting in the delivery settings of the checkout.

### [r43] A question asked where one is due is named with the result of its attempt for the person to confirm
While a standard task of an evaluation calls for a question and an attempt of the standard task has a question, when the person compares the variation of the evaluation with the baseline of the evaluation, the evaluations service shall name the question and return the result of the attempt.

### [r44] An evaluation whose file holds a key out of its form, as an arm whose nodes is no table, is refused naming the key and keeps no plan
While the evaluation file of an evaluation has a key that does not conform to the evaluation form, if the person runs the evaluation, then the evaluations service shall refuse the request and name the key.

### [r45] An evaluation whose arm sets a node its plugin does not hold is refused naming the node and keeps no plan
While an arm in an evaluation has a graph node that the plugin of the arm does not hold, if the person runs the evaluation, then the evaluations service shall refuse the request and name the graph node.

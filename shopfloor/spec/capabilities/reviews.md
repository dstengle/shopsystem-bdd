---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/reviews
kind: capability
title: Reviews
narrator: the person
group: service
module: execution
specifies: object review, object proposed change, service batches: submit
language: codified-2
retired: [g13, r13, g1, r1, g3, r3, g4, r4, g8, r8, g10, r10, g25, r25, g29, r29, g36, r36]
unbuilt: [r38]
---

# Reviews

## Purpose
A batch's change submitted for review once its tasks are done, holding only the kept changes of the items still in it.

## Behaviour

### [g2] A batch's change holds no kept change of a parked item
- [r2] While the status of an item in a batch is `needs-input` and a kept change cites the item, when the person submits
  the batch, the batches service shall keep a proposed change of the batch that does not hold the kept change.

### [g5] A batch whose tasks are done is submitted for review
- [r5] While a batch is `building` and every task of the batch is `done`, when the person submits the batch, the batches
  service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [g6] A batch is submitted with its tests run by the batch's virtual environment
- [r6] While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds a virtual environment, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [g7] A batch whose task branches touch one file without a conflict is submitted, merged in task order
- [r7] While a batch is `building` and every task of the batch is `done` and an item in the batch is `in-batch` and a kept change that touches a file cites the item and another kept change touches the file and another item in the batch is `in-batch` and the kept change cites the item and no kept change conflicts with a kept change, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the kept change and set the status of the batch to `in-review`.

### [g9] A batch awaiting its merge whose branch merged its base is submitted for review again
- [r9] While a batch is `awaiting-merge` and the workspace of the batch holds a base merge, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [g11] A person's finding on a batch awaiting its merge reopens the batch
- [r11] While a batch is `awaiting-merge`, when the person reopens the batch with a review finding, the batches service shall keep a review of the batch that holds the review finding and set the status of the batch to `building`.

### [g12] A batch not awaiting its merge is not reopened
- [r12] While a batch is not `awaiting-merge`, if the person reopens the batch with a review finding, then the batches service shall refuse the request and name the batch.

### [g14] A fix after a review of a scenario its item's change broke is accepted on submit
- [r14] While a batch is `building` and every task of the batch is `done` and a review of the batch exists and an item in the batch is `in-batch` and a scenario of the item succeeds in the workspace of the batch and the workspace of a task of the item holds a kept change that cites the item, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [g15] A batch whose amended line its task built is submitted with the line built in the batch's workspace
- [r15] While an item in a batch is `in-batch` and every task of the batch is `done` and the workspace of a task of the item holds an amendment that cites the item and a scenario of the item succeeds in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [g17] A batch submitted holds no requirement of a parked item
- [r17] While the status of an item in a batch is `needs-input` and the item holds a requirement, when the person submits the batch, the batches service shall keep a workspace of the batch that does not hold the requirement.

### [g18] A parked item's superseding decision is left out of the batch submitted
- [r18] While the status of an item in a batch is `needs-input` and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision, when the person submits the batch, the batches service shall keep a workspace of the batch that holds no design-decision that supersedes the design-decision.

### [g19] A batch submitted with a parked and an in-batch item retiring ids of one decision keeps the decision superseded
- [r19] While the status of an item in a batch is `needs-input` and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision and another item in the batch is `in-batch` and the item holds another requirement and the requirement retires the requirement id, when the person submits the batch, the batches service shall keep a workspace of the batch that holds a design-decision that supersedes the design-decision.

### [g20] A batch submitted keeps a change that cites its items, its specification rebuilt from the base with each in-batch item applied
- [r20] While an item in a batch is `in-batch`, when the person submits the batch, the batches service shall keep a proposed change of the batch that cites the item and apply the item to the specification of the workspace of the batch.

### [g21] A batch submitted again keeps a kept change of a task to a file the rebuild writes, its branch merged already too
- [r21] While a batch is `building` and every task of the batch is `done` and an item in the batch is `in-batch` and a kept change that touches an adapter contract cites the item and a proposed change of the batch holds the kept change, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the kept change.

### [g22] A fix submitted again that conflicts with another item's change already in the batch is merged by that item's branch, which settled it
- [r22] While a batch is `building` and every task of the batch is `done` and every item in the batch is `in-batch` and a review of the batch exists and a fix cites an item in the batch and a proposed change of the batch holds a kept change that conflicts with the fix and the workspace of a task of another item in the batch holds the fix, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the fix and set the status of the batch to `in-review`.

### [g23] A batch whose broken scenarios succeed alone when run again is submitted for review, naming them
- [r23] While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and every scenario that breaks in the workspace of the batch succeeds alone in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch, set the status of the batch to `in-review` and name every scenario that succeeds alone in the workspace of the batch.

### [g24] A batch with a task not done is not submitted, naming the task not done reason
- [r24] While a task of a batch is not `done`, if the person submits the batch, then the batches service shall refuse the request and name the task and the `task not done` reason.

### [g26] A batch whose task branches conflict is not submitted, naming the file, both items and the conflicting kept change reason
- [r26] While an item in a batch is `in-batch` and a kept change cites the item and another item in the batch is `in-batch` and the kept change conflicts with another kept change that cites the item and the kept change touches a file, if the person submits the batch, then the batches service shall refuse the request and name the file, the item, every item in the batch that a kept change that conflicts with the kept change cites and the `conflicting kept change` reason.

### [g27] A batch awaiting its merge with no base merge is not submitted, naming the batch with no base merge reason
- [r27] While a batch is `awaiting-merge` and the workspace of the batch holds no base merge, if the person submits the batch, then the batches service shall refuse the request and name the batch and the `batch with no base merge` reason.

### [g28] A batch with a kept change that cites no item in the batch is not submitted, naming the kept change citing no item reason
- [r28] While a workspace of a task of a batch holds a kept change that cites no item in the batch, if the person submits the batch, then the batches service shall refuse the request and name the kept change and the `kept change citing no item` reason.

### [g30] A submit whose scenario breaks alone too is refused, naming the scenario, its failure, each scenario that succeeded alone and the breaking scenario reason
- [r30] While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and the scenario does not succeed alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario, every scenario that succeeds alone in the workspace of the batch and the `breaking scenario` reason.

### [g31] A batch whose broken scenarios in a parallel test run succeed alone when run again is submitted for review, naming them
- [r31] While a batch is `building` and every task of the batch is `done` and a test run of the batch is `parallel` and a scenario breaks in the workspace of the batch and every scenario that breaks in the workspace of the batch succeeds alone in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch, set the status of the batch to `in-review` and name every scenario that succeeds alone in the workspace of the batch.

### [g32] A submit whose scenario breaks alone too in a parallel test run is refused, naming the scenario, its failure alone, each scenario that succeeded alone and the breaking scenario reason
- [r32] While a batch is `building` and every task of the batch is `done` and a test run of the batch is `parallel` and a scenario breaks in the workspace of the batch and the scenario breaks alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario, every scenario that succeeds alone in the workspace of the batch and the `breaking scenario` reason.

### [g33] A submit whose broken scenario neither succeeds nor breaks alone is refused, naming the scenario, its failure in the whole run and the breaking scenario reason
- [r33] While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and the scenario does not succeed alone in the workspace of the batch and the scenario does not break alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario and the `breaking scenario` reason.

### [g34] A batch submitted while its workspace holds an uncommitted change is put up for review with no uncommitted change in its proposed change
- [r34] While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds an uncommitted change, when the person submits the batch, the batches service shall keep a proposed change of the batch that does not hold the uncommitted change and set the status of the batch to `in-review`.

### [g35] A submit whose merged specification has a group with no scenario is refused, naming the group and v_s3
- [r35] While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds a capability and a requirement group of the capability violates `v_s3`, if the person submits the batch, then the batches service shall refuse the request and name the requirement group and `v_s3`.

### [g37] A submit whose merged specification holds a violation is refused, naming the rule and the violation detail
- [r37] While a batch is `building` and every task of the batch is `done` and the specification of the workspace of the batch holds a violation of a rule, if the person submits the batch, then the batches service shall refuse the request and name the rule and the violation detail of the violation.

### [g38] A batch awaiting its merge is not reopened while another batch is being built
- [r38] While a batch is `building` and another batch is `awaiting-merge`, if the person reopens the batch with a review finding, then the batches service shall refuse the request and name a batch whose status is `building` and the `batch being built` reason.


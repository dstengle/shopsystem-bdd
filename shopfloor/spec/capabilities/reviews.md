---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/reviews
kind: capability
title: Reviews
narrator: the person
group: service
module: execution
specifies: object review, object proposed change, service batches: submit
language: codified-2
retired: [g13, r13, g1, r1, g3, r3, g4, r4, g8, r8, g10, r10, g25, r25, g29, r29, g36, r36, r35, r50]
unbuilt: [r51, r52, r53, r54]
---

# Reviews

## Purpose
A batch's change submitted for review once its tasks are done, holding only the kept changes of the items still in it.

## Behaviour

### [r2] A batch's change holds no kept change of a parked item
While the status of an item in a batch is `needs-input` and a kept change cites the item, when the person submits the batch, the batches service shall keep a proposed change of the batch that does not hold the kept change.

### [r5] A batch whose tasks are done is submitted for review
While a batch is `building` and every task of the batch is `done`, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [r6] A batch is submitted with its tests run by the batch's virtual environment
While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds a virtual environment, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [r7] A batch whose task branches touch one file without a conflict is submitted, merged in task order
While a batch is `building` and every task of the batch is `done` and an item in the batch is `in-batch` and a kept change that touches a file cites the item and another kept change touches the file and another item in the batch is `in-batch` and the kept change cites the item and no kept change conflicts with a kept change, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the kept change and set the status of the batch to `in-review`.

### [r9] A batch awaiting its merge whose branch merged its base is submitted for review again
While a batch is `awaiting-merge` and the workspace of the batch holds a base merge, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [r11] A person's finding on a batch awaiting its merge reopens the batch
While a batch is `awaiting-merge`, when the person reopens the batch with a review finding, the batches service shall keep a review of the batch that holds the review finding and set the status of the batch to `building`.

### [r12] A batch not awaiting its merge is not reopened
While a batch is not `awaiting-merge`, if the person reopens the batch with a review finding, then the batches service shall refuse the request and name the batch.

### [r14] A fix after a review of a scenario its item's change broke is accepted on submit
While a batch is `building` and every task of the batch is `done` and a review of the batch exists and an item in the batch is `in-batch` and a scenario of the item succeeds in the workspace of the batch and the workspace of a task of the item holds a kept change that cites the item, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [r15] A batch whose amended line its task built is submitted with the line built in the batch's workspace
While an item in a batch is `in-batch` and every task of the batch is `done` and the workspace of a task of the item holds an amendment that cites the item and a scenario of the item succeeds in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch and set the status of the batch to `in-review`.

### [r17] A batch submitted holds no requirement of a parked item
While the status of an item in a batch is `needs-input` and the item holds a requirement, when the person submits the batch, the batches service shall keep a workspace of the batch that does not hold the requirement.

### [r18] A parked item's superseding decision is left out of the batch submitted
While the status of an item in a batch is `needs-input` and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision, when the person submits the batch, the batches service shall keep a workspace of the batch that holds no design-decision that supersedes the design-decision.

### [r19] A batch submitted with a parked and an in-batch item retiring ids of one decision keeps the decision superseded
While the status of an item in a batch is `needs-input` and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision and another item in the batch is `in-batch` and the item holds another requirement and the requirement retires the requirement id, when the person submits the batch, the batches service shall keep a workspace of the batch that holds a design-decision that supersedes the design-decision.

### [r20] A batch submitted keeps a change that cites its items, its specification rebuilt from the base with each in-batch item applied
While an item in a batch is `in-batch`, when the person submits the batch, the batches service shall keep a proposed change of the batch that cites the item and apply the item to the specification of the workspace of the batch.

### [r21] A batch submitted again keeps a kept change of a task to a file the rebuild writes, its branch merged already too
While a batch is `building` and every task of the batch is `done` and an item in the batch is `in-batch` and a kept change that touches an adapter contract cites the item and a proposed change of the batch holds the kept change, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the kept change.

### [r22] A fix submitted again that conflicts with another item's change already in the batch is merged by that item's branch, which settled it
While a batch is `building` and every task of the batch is `done` and every item in the batch is `in-batch` and a review of the batch exists and a fix cites an item in the batch and a proposed change of the batch holds a kept change that conflicts with the fix and the workspace of a task of another item in the batch holds the fix, when the person submits the batch, the batches service shall keep a proposed change of the batch that holds the fix and set the status of the batch to `in-review`.

### [r23] A batch whose broken scenarios succeed alone when run again is submitted for review, naming them
While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and every scenario that breaks in the workspace of the batch succeeds alone in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch, set the status of the batch to `in-review` and name every scenario that succeeds alone in the workspace of the batch.

### [r24] A batch with a task not done is not submitted, naming the task not done reason
While a task of a batch is not `done`, if the person submits the batch, then the batches service shall refuse the request and name the task and the `task not done` reason.

### [r26] A batch whose task branches conflict is not submitted, naming the file, both items and the conflicting kept change reason
While an item in a batch is `in-batch` and a kept change cites the item and another item in the batch is `in-batch` and the kept change conflicts with another kept change that cites the item and the kept change touches a file, if the person submits the batch, then the batches service shall refuse the request and name the file, the item, every item in the batch that a kept change that conflicts with the kept change cites and the `conflicting kept change` reason.

### [r27] A batch awaiting its merge with no base merge is not submitted, naming the batch with no base merge reason
While a batch is `awaiting-merge` and the workspace of the batch holds no base merge, if the person submits the batch, then the batches service shall refuse the request and name the batch and the `batch with no base merge` reason.

### [r28] A batch with a kept change that cites no item in the batch is not submitted, naming the kept change citing no item reason
While a workspace of a task of a batch holds a kept change that cites no item in the batch, if the person submits the batch, then the batches service shall refuse the request and name the kept change and the `kept change citing no item` reason.

### [r30] A submit whose scenario breaks alone too is refused, naming the scenario, its failure, each scenario that succeeded alone and the breaking scenario reason
While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and the scenario does not succeed alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario, every scenario that succeeds alone in the workspace of the batch and the `breaking scenario` reason.

### [r31] A batch whose broken scenarios in a parallel test run succeed alone when run again is submitted for review, naming them
While a batch is `building` and every task of the batch is `done` and a test run of the batch is `parallel` and a scenario breaks in the workspace of the batch and every scenario that breaks in the workspace of the batch succeeds alone in the workspace of the batch, when the person submits the batch, the batches service shall keep a proposed change of the batch, set the status of the batch to `in-review` and name every scenario that succeeds alone in the workspace of the batch.

### [r32] A submit whose scenario breaks alone too in a parallel test run is refused, naming the scenario, its failure alone, each scenario that succeeded alone and the breaking scenario reason
While a batch is `building` and every task of the batch is `done` and a test run of the batch is `parallel` and a scenario breaks in the workspace of the batch and the scenario breaks alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario, every scenario that succeeds alone in the workspace of the batch and the `breaking scenario` reason.

### [r33] A submit whose broken scenario neither succeeds nor breaks alone is refused, naming the scenario, its failure in the whole run and the breaking scenario reason
While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and the scenario does not succeed alone in the workspace of the batch and the scenario does not break alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario and the `breaking scenario` reason.

### [r34] A batch submitted while its workspace holds an uncommitted change is put up for review with no uncommitted change in its proposed change
While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds an uncommitted change, when the person submits the batch, the batches service shall keep a proposed change of the batch that does not hold the uncommitted change and set the status of the batch to `in-review`.

### [r37] A submit whose merged specification holds a violation is refused, naming the rule and the violation detail
While a batch is `building` and every task of the batch is `done` and the specification of the workspace of the batch holds a violation of a rule, if the person submits the batch, then the batches service shall refuse the request and name the rule and the violation detail of the violation.

### [r38] A batch awaiting its merge is not reopened while another batch is being built
While a batch is `building` and another batch is `awaiting-merge`, if the person reopens the batch with a review finding, then the batches service shall refuse the request and name a batch whose status is `building` and the `batch being built` reason.

### [r39] A submit whose merged specification has a requirement with no scenario is refused, naming the requirement and v_s3
While a batch is `building` and every task of the batch is `done` and the workspace of the batch holds a capability and a requirement of the capability violates `v_s3`, if the person submits the batch, then the batches service shall refuse the request and name the requirement and `v_s3`.

### [r40] A submit refused for a failed test run keeps each failed test with the first line of its error, the batch, the submit and the commit it ran on
While a test run of a batch selects a test and the test breaks, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the batches service shall keep a test failure of the batch that has the test, set the batch operation of the test failure to `submit` and keep the error line of the test failure and the kept change of the test failure.
graph: batches.run

### [r41] A submit done though a test of its test run failed, the test passing when run again alone, keeps the failed test the same way
While a test run of a batch selects a test and the test breaks, when the batches service completes the request to submit the batch, the batches service shall keep a test failure of the batch that has the test, set the batch operation of the test failure to `submit` and keep the error line of the test failure and the kept change of the test failure.
graph: batches.run

### [r42] A later submit that passes keeps the failed tests of its batch
While a batch has a test failure, when the batches service completes the request to submit the batch, the batches service shall keep the test failure.
graph: batches.run

### [r43] A batch submitted keeps, for its head, each test that passed in its test run
While a batch is `building` and every task of the batch is `done` and a test run of the batch selects a test whose verdict is `passed`, when the person submits the batch, the batches service shall keep a check result for the head of the batch that the test has.

### [r44] A batch submitted again holds no kept change of an item parked after an earlier submit merged it, the item's own branch kept
While the status of an item in a batch is `needs-input` and a kept change cites the item and the workspace of a task of the item holds the kept change and the workspace of the batch holds the kept change, when the person submits the batch, the batches service shall keep a workspace of the batch that does not hold the kept change and keep the branch of the workspace of the task.

### [r45] A batch submitted again keeps a changelog without the changelog entry of an item parked after an earlier submit
While the status of an item in a batch is `needs-input` and a task of the item has a changelog entry and the workspace of the batch holds a changelog that holds the changelog entry, when the person submits the batch, the batches service shall keep a changelog that does not hold the changelog entry.

### [r46] A batch submitted again still holds the kept change of an in-batch item merged beside a parked one
While the status of an item in a batch is `needs-input` and a kept change cites the item and the workspace of the batch holds the kept change and another item in the batch is `in-batch` and another kept change cites the item and the workspace of the batch holds the kept change and no kept change conflicts with a kept change, when the person submits the batch, the batches service shall keep a workspace of the batch that holds the kept change.

### [r47] A batch whose in-batch item's kept change needs a parked item's is not submitted, naming both items and the conflicting kept change reason
While an item in a batch is `in-batch` and a kept change cites the item and the workspace of the batch holds the kept change and the kept change conflicts with another kept change that the workspace of the batch holds and the kept change cites another item in the batch and the status of the item is `needs-input`, if the person submits the batch, then the batches service shall refuse the request and name the item, every item in the batch that a kept change that conflicts with the kept change cites and the `conflicting kept change` reason.

### [r48] A batch whose change touches a file a context check of its shop watches is submitted with the tests of that context check run beside its own
While a batch is `building` and every task of the batch is `done` and a shop file holds a context folder that holds a settings file and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and no test of the context check breaks, when the person submits the batch, the batches service shall keep a test run of the batch that selects every test of the context check, keep a proposed change of the batch and set the status of the batch to `in-review`.

### [r49] A batch whose change touches no file a context check watches is submitted with no test of the context check run
While a batch is `building` and every task of the batch is `done` and a shop file holds a context folder that holds a settings file and the settings file holds a context check and no kept change in the workspace of the batch touches a file that the context check watches, when the person submits the batch, the batches service shall not keep a test run of the batch that selects a test of the context check.

### [r51] A batch whose broken tests of a context check succeed alone when run again is submitted for review, each kept as a test failure
While a batch is `building` and every task of the batch is `done` and a shop file holds a context folder that holds a settings file and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and a test of the context check breaks and the test succeeds alone in the workspace of the batch and no test of the context check breaks alone in the workspace of the batch, when the person submits the batch, the batches service shall keep a test failure of the batch that has the test, keep a proposed change of the batch and set the status of the batch to `in-review`.

### [r52] A submit whose change breaks a test of a context check that does not succeed alone either is refused, naming the context, the test and the breaking scenario reason
While a batch is `building` and every task of the batch is `done` and a shop file holds a context folder that holds a settings file and the context folder has a context name and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and a test of the context check breaks and the test does not succeed alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the context name, the test and the `breaking scenario` reason.

### [r53] A batch submitted again after its base was merged into it has the tests of each context check that watches a file its change touches run
While a batch is `awaiting-merge` and the workspace of the batch holds a base merge and a shop file holds a context folder that holds a settings file and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and no test of the context check breaks, when the person submits the batch, the batches service shall keep a test run of the batch that selects every test of the context check, keep a proposed change of the batch and set the status of the batch to `in-review`.

### [r54] A batch submitted again after its base was merged into it is refused when a test of a context check breaks and does not succeed alone, naming the context, the test and the breaking scenario reason
While a batch is `awaiting-merge` and the workspace of the batch holds a base merge and a shop file holds a context folder that holds a settings file and the context folder has a context name and the settings file holds a context check and a kept change in the workspace of the batch touches a file and the context check watches the file and a test of the context check breaks and the test does not succeed alone in the workspace of the batch, if the person submits the batch, then the batches service shall refuse the request and name the context name, the test and the `breaking scenario` reason.


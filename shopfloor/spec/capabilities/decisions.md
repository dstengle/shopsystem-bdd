---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/decisions
kind: capability
title: Decisions
narrator: the person
group: service
module: specification
specifies: service decisions, object design-decision
language: codified-2
retired: [g7, r7, r36]
unbuilt: [r46, r47]
---

# Decisions

## Purpose
The design-decisions of this bounded context: entered with a tier, superseded by a later one, indexed, and held by the
check to their tier's enforcement.

## Behaviour

### [r1] A decision in force with no tier is a warning
While a design-decision is not `superseded` or `rejected` and the design-decision has no tier, when the person validates this specification, the specification service shall return `w_untiered`.

### [r2] A `check` decision names its test
While the tier of a design-decision is `check` and no test enforces the design-decision, if the person validates this specification, then the specification service shall fail the check and name `v_d6`.

### [r3] A `requirement` decision names its requirement
While the tier of a design-decision is `requirement` and no requirement enforces the design-decision, if the person validates this specification, then the specification service shall fail the check and name `v_d7`.

### [r4] `model decisions --check` runs the tests of the `check` decisions
While the tier of a design-decision is `check` and a test enforces the design-decision, when the person rebuilds the decisions index with the audit, the decisions service shall return the verdict of the test.

### [r5] `model decisions --check` names each failing decision
While the tier of a design-decision is `check` and a test whose verdict is `failed` enforces the design-decision, if the person rebuilds the decisions index with the audit, then the decisions service shall fail the check and name the design-decision.

### [r6] An accepted decision supersedes no accepted decision
While a design-decision whose status is `accepted` supersedes a design-decision whose status is `accepted`, if the person validates this specification, then the specification service shall fail the check and name `v_d8`.

### [r8] `work decision` refuses a decision with no tier
If the person enters a design-decision without a tier, then the decisions service shall refuse the request and name the tier.

### [r9] `work decision` refuses a decision with no summary
If the person enters a design-decision without a summary, then the decisions service shall refuse the request and name the summary.

### [r10] `work decision` refuses a decision with no text
If the person enters a design-decision without a wording, then the decisions service shall refuse the request and name the wording.

### [r11] `work decision` with `--verified-by` writes a route
When the person enters a design-decision with a route, the decisions service shall keep a design-decision that has a route.

### [r12] the check names a universal condition no decision verifies
When the person validates this specification, the specification service shall return every universal condition that no design-decision verifies.

### [r13] the check refuses a route outside the four
While the kind of a route of a design-decision is not `scenario`, `check`, `judgement` or `monitor`, if the person validates this specification, then the specification service shall fail the check and name the design-decision.

### [r14] `work decision --supersedes` marks the decision it replaces superseded
When the person enters a design-decision over a design-decision whose status is `accepted`, the decisions service shall set the status of the design-decision to `superseded` and keep the design-decision.

### [r15] `work decision --supersedes` refuses a decision not in force
If the person enters a design-decision over a design-decision whose status is not `accepted`, then the decisions service shall refuse the request and name the design-decision.

### [r16] `model decisions` writes the decisions index
When the person rebuilds the decisions index, the decisions service shall keep the decisions index.
Restates: design-model-check#r14@0.29, spec-integration#r22@0.29.

### [r17] A decision with no id
While a design-decision has no id, if the person validates this specification, then the specification service shall fail the check and name the design-decision.
Restates: design-model-check#r29@0.29.

### [r18] `model decisions --check` refuses an index that lacks an index entry
While a design-decision has an index entry that a decisions index does not hold, if the person rebuilds the decisions index with the audit, then the decisions service shall fail the check, name the decisions index and change no file.
Restates: design-model-check#r15@0.29.

### [r19] `model decisions --check` passes a current index
While no decisions index lacks an index entry, when the person rebuilds the decisions index with the audit, the decisions service shall complete the request.
Restates: design-model-check#r37@0.29.

### [r20] A decision with no Decision section
While a design-decision has no section whose heading is `Decision`, if the person validates this specification, then the specification service shall fail the check and name the design-decision.

### [r21] `work decision --amend` adds an enforcer to an accepted decision
When the person amends a design-decision whose status is `accepted` with an enforcer, the decisions service shall keep a design-decision that has an enforcer and keep the decisions index.

### [r22] `work decision --amend` adds a foundation to an accepted decision
When the person amends a design-decision whose status is `accepted` with a foundation, the decisions service shall keep a design-decision that has a foundation and keep the decisions index.

### [r23] `work decision --amend` refuses a decision not in force
If the person amends a design-decision whose status is not `accepted`, then the decisions service shall refuse the request and name the design-decision.

### [r24] `work decision --amend` with ids the decision names already changes nothing
While a design-decision whose status is `accepted` has an enforcer, when the person amends the design-decision with the enforcer, the decisions service shall complete the request and change no file.

### [r25] `work decision --amend` with a foundation the decision names already changes nothing
While a design-decision whose status is `accepted` has a foundation, when the person amends the design-decision with the foundation, the decisions service shall complete the request and change no file.

### [r26] A superseded decision may name a requirement a later line retired
While a requirement retires the requirement id of a requirement that enforces a design-decision whose status is `superseded`, when the person validates this specification, the specification service shall complete the request.

### [r27] `work decision` writes a decision in the kind form and the decisions index
When the person enters a design-decision, the decisions service shall keep a design-decision that conforms to the kind form and keep the decisions index.

### [r28] A layout file's spec folder holds an entered design-decision
While a context folder holds a layout file that has a spec folder, when the person enters a design-decision, the decisions service shall keep a design-decision in the spec folder of the layout file.

### [r29] `work decision` refuses a foundation that is no universal condition
If the person enters a design-decision with a foundation that refers to no universal condition, then the decisions service shall refuse the request and name the foundation.

### [r30] `work decision --amend` refuses a foundation that is no universal condition
If the person amends a design-decision with a foundation that refers to no universal condition, then the decisions service shall refuse the request and name the foundation.

### [r31] The check fails a decision that rests on what is no universal condition
While a design-decision has a foundation that refers to no universal condition, if the person validates this specification, then the specification service shall fail the check and name the design-decision and the foundation.

### [r32] `work decision` keeps a foundation that is a universal condition
When the person enters a design-decision with a foundation that refers to a universal condition, the decisions service shall keep a design-decision that verifies the universal condition and keep the decisions index.

### [r33] `work decision --item` commits the decision citing the item
When the person enters a design-decision with an item, the decisions service shall keep a kept change that cites the item and keep the design-decision.

### [r34] Reading a design-decision gives its whole text
When a session reads a design-decision, the decisions service shall return the design-decision.

### [r37] Listing the judgement decisions gives them in the order of their numbers
When a session lists the judgement decisions, the decisions service shall return every design-decision whose tier is `judgement` and whose status is `accepted`, ordered by decision number, in ascending order.

### [r38] Reading a design-decision that does not exist is refused, naming it
If a session reads a design-decision that does not exist, then the decisions service shall refuse the request and name the design-decision.

### [r39] The test of a check decision that passed at the same commit is not run again, its verdict given
While the tier of a design-decision is `check` and a test enforces the design-decision and the test has a check result for the head of this repository and this repository holds no uncommitted change, when the person rebuilds the decisions index with the audit, the decisions service shall return the verdict of the test and keep no test run that selects the test.

### [r40] The test of a check decision is run while a change is uncommitted
While the tier of a design-decision is `check` and a test enforces the design-decision and this repository holds an uncommitted change, when the person rebuilds the decisions index with the audit, the decisions service shall keep a test run that selects the test and return the verdict of the test.

### [r41] The test of a check decision that has not passed at the commit is run
While the tier of a design-decision is `check` and a test enforces the design-decision and the test has no check result for the head of this repository, when the person rebuilds the decisions index with the audit, the decisions service shall keep a test run that selects the test and return the verdict of the test.

### [r42] Reading a design-decision by its short name gives its whole text
When a session reads a short name that identifies a design-decision, the decisions service shall return the design-decision.

### [r43] Listing the judgement decisions gives the short name and the summary of each accepted one
While the tier of a design-decision is `judgement` and the status of the design-decision is `accepted`, when a session lists the judgement decisions, the decisions service shall return the short name of the design-decision and the summary of the design-decision.

### [r44] The list of the judgement decisions is short enough for an agent to see whole
When a session lists the judgement decisions, the decisions service shall return a judgement list that does not exceed the answer limit.

### [r45] Reading a short name that fits no design-decision is refused, naming it
If a session reads a short name that identifies no design-decision, then the decisions service shall refuse the request and name the short name.

### [r46] A design-decision entered for any code says so
When the person enters a design-decision with the audience `any code`, the decisions service shall keep a design-decision whose audience is `any code` and keep the decisions index.

### [r47] An accepted design-decision amended to be for any code says so
When the person amends a design-decision whose status is `accepted` with the audience `any code`, the decisions service shall set the audience of the design-decision to `any code` and keep the decisions index.


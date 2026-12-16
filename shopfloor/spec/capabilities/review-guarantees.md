---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/review-guarantees
kind: capability
title: Review guarantees
narrator: the session that started a review
group: guarantees
module: execution
specifies: guarantees of a review
language: codified-2
retired: [g2, r2, g17, r17]
unbuilt: [r23, r24]
---

# Review guarantees

## Purpose
What `pr-reviewer` reads and writes in reviewing a batch's change, and where its findings send the batch.

## Behaviour

### [g1] A batch submitted is reviewed
- [r1] When the batches service submits a batch, `pr-reviewer` shall review the proposed change of the batch.

### [g3] A review changes nothing but reviews
- [r3] `pr-reviewer` shall change only reviews of a proposed change.

### [g4] A first review reads every line proposed and every kept change
- [r4] While a proposed change of a batch has no review, when `pr-reviewer` reviews the proposed change, `pr-reviewer`
  shall review every requirement that an item in the batch proposes and every kept change of the batch.

### [g5] A review reads only the batch's kept changes
- [r5] When `pr-reviewer` reviews a proposed change of a batch, `pr-reviewer` shall review only kept changes of the
  batch.

### [g6] A review with a finding to fix now sends the batch back to building
- [r6] While the triage of a review finding on the proposed change of a batch is `fix now`, when a session concludes a
  review of the batch, the reviews service shall set the status of the batch to `building`.

### [g7] A re-review reads the kept changes for each finding
- [r7] While the triage of a review finding on a proposed change is `fix now`, when `pr-reviewer` reviews the proposed
  change, `pr-reviewer` shall review every kept change for the review finding.

### [g8] A clean review sends the batch to await its merge
- [r8] While a batch has a proposed change and no review finding on the proposed change whose triage is `fix now`
  exists, when a session concludes a review of the batch, the reviews service shall set the status of the batch to
  `awaiting-merge`.

### [g9] A review finding names its grade and triage
- [r9] When `pr-reviewer` reviews a proposed change, `pr-reviewer` shall name the grade of every review finding on the
  proposed change and the triage of every review finding on the proposed change.

### [g10] A review after a base merge reads only the base merge
- [r10] While the workspace of a batch holds a base merge and the proposed change of the batch has a review and no review finding on the proposed change whose triage is `fix now` exists, when `pr-reviewer` reviews the proposed change, `pr-reviewer` shall review only the base merge.

### [g11] A review reads every judgement decision in force
- [r11] While the tier of a design-decision is `judgement` and the design-decision is `accepted`, when `pr-reviewer` reviews a proposed change, `pr-reviewer` shall review the design-decision.

### [g12] A review leaves out a superseded decision
- [r12] While a design-decision is `superseded`, when `pr-reviewer` reviews a proposed change, `pr-reviewer` shall not review the design-decision.

### [g13] A review concluded keeps the reply of pr-reviewer as it gave it
- [r13] When a session concludes a review of a batch, the reviews service shall keep a review of the batch that holds the reply of `pr-reviewer`.

### [g14] A review concluded with a finding that names an item outside the batch keeps the finding with no item and names both
- [r14] While a review folder of a batch holds a findings file and the findings file holds a reply and the reply holds a review finding and the triage of the review finding is not `fix now` and the review finding cites an item that the batch does not hold, when a session concludes a review of the batch, the reviews service shall keep a review of the batch that holds a review finding that cites no item and notify the session of the review finding and the item.

### [g15] A proposed change the driver has reviewed keeps the reply of pr-reviewer in the findings file of its review folder
- [r15] While a review folder of a batch holds a review brief for the head of the batch, when the driver reviews the proposed change of the batch, the reviews service shall keep a findings file in the review folder that holds a reply of `pr-reviewer` that follows the review brief and return a review that holds the reply.

### [g16] A review that confirms an earlier finding with a status reason after its status fixes the finding and keeps the reason
- [r16] While a review of a batch confirms a review finding and the review holds a status reason for the review finding, when a session concludes the review, the reviews service shall keep the review that holds the status reason and set the status of the review finding to `fixed`.

```given
the findings file findings.md holds "- f1: fixed. Commit 84dd3e9e6 adds the missing check"
```

### [g18] A review concluded with a finding whose item line gives a title after the item's id keeps the finding citing that item
- [r18] While a review folder of a batch holds a findings file and the findings file holds a reply and the reply holds a review finding and the review finding cites an item in the batch and the review finding holds the title of the item, when a session concludes a review of the batch, the reviews service shall keep a review of the batch that holds a review finding that cites the item.

```given
the findings file findings.md holds `- item: i1 "Add a note"`
```

### [g19] A review whose reply does not conform to the findings form is not concluded, naming the reply and every slip in it at once
- [r19] While a review folder of a batch holds a findings file that holds a reply and the reply does not conform to the findings form, if a session concludes a review of the batch, then the reviews service shall refuse the request and name the reply, every slip in the reply and the `reply outside the findings form` reason.

### [g20] A review with a finding at a place its proposed change does not hold is not concluded, naming the finding and the place
- [r20] While a review folder of a batch holds a findings file that holds a reply and the reply holds a review finding that has a place and the proposed change of the batch does not hold the place, if a session concludes a review of the batch, then the reviews service shall refuse the request and name the review finding, the place and the `reply outside the findings form` reason.

```given
the findings file findings.md holds "- where: notes.py:64"
```

### [g21] A review with a finding to fix now that cites no item in the batch is not concluded, naming the finding
- [r21] While a review folder of a batch holds a findings file that holds a reply and the reply holds a review finding and the triage of the review finding is `fix now` and the review finding cites no item in the batch, if a session concludes a review of the batch, then the reviews service shall refuse the request and name the review finding and the `reply outside the findings form` reason.

### [g22] A review mended keeps the next reply of the same reviewer in the findings file of its review folder
- [r22] While a review folder of a batch holds a review brief for the head of the batch and the review folder holds a findings file that holds a reply of a dispatch, when the driver mends a review of the batch with a slip in the reply, the reviews service shall keep a findings file in the review folder that holds a reply of the dispatch that follows the review brief and return a review that holds the reply.

### [g23] A reply read in the findings form gives back the triage and the place of each of its review findings
- [r23] While a reply conforms to the findings form, when a session reads the reply, the reviews service shall return the triage of every review finding in the reply and the place of every review finding in the reply.

### [g24] A reply read outside the findings form is refused, naming every slip in it
- [r24] While a reply does not conform to the findings form, if a session reads the reply, then the reviews service shall refuse the request and name the reply, every slip in the reply and the `reply outside the findings form` reason.


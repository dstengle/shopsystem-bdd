---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-20-trial-i1748-second-run-forms-first-after-batches-494-498
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-20
---

# Trial i1748, second run: forms first after batches 494-498

# Trial i1748, second run: forms first after i1746, i1750, i1751, i1754, i1755, i1756

## What was run

The forms-first arm again, on the same ten statements as the first run (2026-12-20, record "Trial i1748: attempts per accepted line, forms first against sentences on 0.84.0"), on this checkout's code after batches 494-498. Same rules: no reading of spec/capabilities/, features/, tests/, the backlog or the first run's logs; each compose or parse call of a candidate an attempt; at most 8 a statement. The sentences arm was not run again: its first-run figures are the comparison.

## Results

| # | ref | route | attempts | against ref |
|---|---|---|---|---|
| 1 | epics#r4 | form | 3 | same |
| 2 | epics#r13 | form | 2 | same |
| 3 | epics#r18 | form | 1 | same |
| 4 | handoffs#r5 | form | 1 | same |
| 5 | handoffs#r6 | sentence | 3 | same |
| 6 | quotes#r3 | form | 1 | same |
| 7 | epics#r2 | form | 1 | same |
| 8 | epics#r9 | sentence | 2 | different for another |
| 9 | handoffs#r3 | form | 1 | other line (the trigger's handoff holds the item, not the kept one) |
| 10 | epics#r6 | sentence | 6 | same |

| run | lines from a form | attempts | a line | same as ref | given up |
|---|---|---|---|---|---|
| forms first, 1st run (0.84.0) | 1 of 10 | 30 | 3.0 | 7 | 0 |
| sentences only, 1st run | - | 21 | 2.3 | 5 | 1 |
| forms first, 2nd run | 7 of 10 | 21 | 2.1 | 8 | 0 |

Six statements took one attempt; the form's lines kept the spec's constructs (If for a refusal, set for a status) where sentences drifted.

## What the form still lacked

- Statement 5: a trigger where a thing acts with no operation of its own ("when a session starts", the intransitive construct); the trigger verbs offer only operations.
- Statements 8 and 10: a condition that is a relation alone ("an epic holds an item") is refused because the condition value slot is required, though i1746 added the member and container slots for it; the same for the second condition.
- Statement 8: the trigger second object (i1756) takes no determiner slot (i1750 gave them to the thing slots before it), so "a different epic" cannot be said.
- Statement 10: no "no" determiner on a condition's container ("an item is in no epic"); the form says only "not in the epic", another meaning.

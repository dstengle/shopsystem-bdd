---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-20-trial-i1748-third-run-forms-first-after-batches-499-501
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-20
---

# Trial i1748, third run: forms first after batches 499-501

# Trial i1748, third run: forms first after batches 499-501

Same ten statements and rules as the first two runs, on this checkout after batches 499-501 (i1752, i1763, i1764, i1765).

| run | lines from a form | attempts | a line | same as ref | given up |
|---|---|---|---|---|---|
| forms first, 1st (0.84.0) | 1 of 10 | 30 | 3.0 | 7 | 0 |
| sentences only, 1st | - | 21 | 2.3 | 5 | 1 |
| forms first, 2nd | 7 of 10 | 21 | 2.1 | 8 | 0 |
| forms first, 3rd | 10 of 10 | 18 | 1.8 | 5 | 0 |

Same as the reference: statements 4, 5, 6, 9, 10. Near: 1 ("keep the epic whose status is started" for "set the status ... and keep the epic"), 2, 3 and 7 (When ... refuse for If ... then ... refuse), 8 ("an item is in an epic" for "an epic holds an item"; "name the epic" names the different epic, as every wording did).

## Findings

1. The form now says every statement; no fallback to a sentence. Attempts a line fell from 3.0 to 1.8.
2. Fidelity depends on the route the writer takes, and the form lets two routes reach different constructs: a refusal through the response verb refuse composes a When line, through the refusal slot the spec's If line; a status set and a keep through the second act slot, or a keep of a thing whose status is the value. The second run took the spec's routes, the third did not. Items: refuse as a response verb refused, naming the refusal slot; the refusal of a response verb beside a setting names the second act slot.
3. Statement 8's refusal cannot name the epic that holds the item in any wording, form or sentence: a limit of the language's binding of "the epic", not of the form.

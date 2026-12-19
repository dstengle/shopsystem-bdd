---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-493/review-1
kind: review
batch: batch-493
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/538
head: c5c4cf79d0219b0eaf331a495733f3a140ef4110
range: dd50cbc909b3c809c734052435e850b520477db0..c5c4cf79d0219b0eaf331a495733f3a140ef4110
result: clean
---

# batch-493 review 1

## Verdict

The batch builds both items: r13 to r16 hold in the slot listing, and the chore's four files say the line form comes first. There is nothing to fix before the merge, and one observation.

## Findings

### f1 Minor observation: the slot listing leaves out verbs that `spec compose` accepts, and the skills do not say so
- item: i1749
- where: shopfloor/plugin/scripts/spec_compose_slots.py:15
The risk I checked was whether `spec slots` and `spec compose` still agree on what a response verb slot accepts. They no longer do once the form holds a `response service`.

`_Lister.act_slots` lists only the verbs `Facts.own` leaves: those of the service's own operations and those of no operation. `Builder.act` in `spec_compose.py` still picks from every verb `acting` gives. The new test `test_a_verb_of_another_service_is_not_listed_and_is_still_composed` shows this: "the epics service shall draft a bug" composes, while `draft` is not listed for the epics service.

The narrowing is what g15's title asks for, and the module docstring, `commands.md` and the changelog all state the difference, so this does not hold the merge. Two things remain:

- composition#r4 says the listing returns every element a form slot accepts. With a service held, that is no longer literally so.
- The texts i1747 changes send a shaper to `spec slots` with the slots filled so far, to learn "what the others accept" (`item-shaper.md`), and do not mention the exception. A line where one service requests another's operation, as a graph's transition does (decision 0186), has its verb missing from that listing. The shaper may take the word as missing, or fall back to a sentence.

A later fix could be one sentence in shaping-items step 2 and `item-shaper.md`, saying that another service's verb is not listed but `shop spec compose` takes it.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-498/review-1
kind: review
batch: batch-498
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/543
head: 96bb516dda5591d5bbeca378d3a8f9fad5bb0233
range: e005210c25720a66121672078b3a2253b121a328..96bb516dda5591d5bbeca378d3a8f9fad5bb0233
result: clean
---

# batch-498 review 1

## Verdict

The batch builds all three requirement lines of i1750 (composition r31, r32, r33). I found nothing to fix before the merge; there are two minor observations.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1750
- where: -
`## Size` gives 22 files, +871 -185, which is 1056 changed lines against a limit of 1000. i1750 is the batch's only item and makes all of it. The largest parts are the new `plugin/scripts/spec_compose_picked.py` (206 lines), its test file `tests/scripts/test_spec_compose_picked.py` (223 lines), and the act code moved from `spec_compose_form.py` to `spec_compose_act.py`, which counts as both added and removed.

### f2 Minor observation: the fixture of r5's scenario was narrowed so that its last step still passes
- item: i1750
- where: shopfloor/tests/scenarios/world_composition.py:76
The form of g5 was `{"condition thing": "item", "condition attribute": "status"}` and is now `{"condition attribute": "status"}`. With the item held, the new `condition thing whose value` slot rightly accepts the item's size `large`. The step "does not return the element e4" checks every slot, so it would then fail.

The assertion itself is unchanged, and r5 is still checked by the attribute held alone. But the scenario no longer covers an attribute held together with its thing.

The risk I checked was that this case had lost all coverage. It has not: `test_a_slot_is_listed_with_what_its_refusal_names` in `tests/scripts/test_spec_compose_slots.py` still lists the form with `condition thing` item, `condition attribute` status and `condition value` high, and compares the value slot's elements with the refusal's.

A closer fixture would keep the thing and name the slot e4 is absent from, as g16 and g30 do: `"e4": ("condition value", "`large`")`.

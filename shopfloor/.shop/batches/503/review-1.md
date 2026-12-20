---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-503/review-1
kind: review
batch: batch-503
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/548
head: 59dbeb54bee71d1b3bd9e34f834b1da3c246697c
range: a84b7fc35db0e184baaee22b0e4757ffc5befa79..59dbeb54bee71d1b3bd9e34f834b1da3c246697c
result: fix-now
---

# batch-503 review 1

## Verdict

The batch builds composition#r50: a response verb beside a setting is refused, and the refusal names `second verb` in its text and its names. One finding to fix: a test helper now hides that name from every other refusal test. The change is within the size limit, no run failed, and I found no judgement decision it goes against.

## Findings

### f1 Minor fix now: the test helper drops `second verb` from every refusal, so the other refusal tests are loosened
- item: i1767
- where: shopfloor/tests/scripts/test_spec_compose.py:101
`named` removes a trailing `form slot:second verb` from the names of any refusal, whatever slot was refused and whatever the form holds. `refused` and `test_a_slot_is_listed_with_what_its_refusal_names` (tests/scripts/test_spec_compose_slots.py) both read refusals through it.

Before the change, these tests compared all the names after the first with the accepted elements, so an extra name failed them. Now a refusal of, say, `trigger object` that wrongly named `second verb` would pass them all. The second act slot should be named only for a response verb beside a setting, and these tests no longer hold that.

I read the parametrize list of `test_a_slot_is_listed_with_what_its_refusal_names`. None of its forms has a setting slot, so that test did not need loosening. In the list that uses `refused`, the case that needs it is `{"setting_thing": "item", "setting_value": "idea"}, "response verb", []`.

Fix:
- Remove `named`, and put back the strict reading of the names in `refused` and in the slots test.
- Move that one setting case out of the shared list. `test_a_verb_beside_a_setting_is_refused_naming_the_second_act` already asserts exact names, so add the verb `return` to its cases.

### f2 Minor observation: the refusal sends a verb to `second verb` that `second verb` does not accept
- item: i1767
- where: shopfloor/plugin/scripts/spec_compose.py:75
The risk I checked was whether the slot named is one the writer can use. `no_verb_beside_setting` looks the verb up in `self.frames("action", self.responds)`, which gives the verbs of every service and includes frames with a second object. The second act goes through `acting`, which keeps only the response service's subjects and leaves out frames with a second object.

So a verb whose only frame takes a second object (`join` in the scenario world) is sent to `second verb` and would be refused there in turn. The line asks for the slot to be named for any model operation, so this is not a wrong answer against r50, and commands.md says `second verb` is offered no such frame. The message could say so when the second act cannot take the verb.

### f3 Minor observation: with a refusal slot also filled, the second act slot is not named
- item: i1767
- where: shopfloor/plugin/scripts/spec_compose.py:57
When the form has a refusal slot as well as a setting and a response verb, `response` takes the refusal branch first. `self.none((NEGATION, *RESPONSE[1:], *SETTING, *SECOND))` then refuses the response verb without naming `second verb`. Read literally, r50's state holds there too. The second act is also refused beside a refusal, so naming it would not help the writer, and no scenario covers the case. I read this in the code and did not run it.

### f4 Minor observation: a stray edit to the spacing of `LINE`
- item: i1767
- where: shopfloor/tests/scenarios/world_composition.py:146
`LINE = ` became `LINE= `. It has nothing to do with the item and does not match the assignments around it. Put the space back when the file is next edited.

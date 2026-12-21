---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-528/review-1
kind: review
batch: batch-528
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/571
head: 29fd8d0330d59a500940dd718c6b684f67adda61
range: c1ee6eb946b846df1de7fe19f3834a39d89c19bc..29fd8d0330d59a500940dd718c6b684f67adda61
result: fix-now
---

# batch-528 review 1

## Verdict

The batch builds the lines of i1578, i1766 and i1800. One finding to fix: `refuse` is still listed as a verb the response slot accepts, though composing with it is now refused. Taking the `refuse` case out of `test_a_form_is_composed` is not a finding: the person allowed it in i1766's answers (quote-438), and the new test covers the same form as a refusal.

## Findings

### f1 Important fix now: the response verb slot still says it accepts refuse, which compose now refuses
- item: i1766
- where: shopfloor/plugin/scripts/spec_compose.py:81
The risk I checked was that the slot listing no longer agrees with what compose takes. `no_refusal_verb` refuses `refuse` in the `response verb` slot, but nothing takes it out of what that slot is said to accept:

- `shop spec slots`: `act_slots` in `plugin/scripts/spec_compose_slots.py` lists the verbs of `self.acting(subjects, self.responds)`, and `Facts.responds` lets the request pack's `refuse` through. `tests/scripts/test_spec_compose_slots.py:29` still asserts that `refuse` is in `slots["response verb"].accepts`.
- `shop spec compose`: a wrong or missing response verb is refused through `act`'s `self.pick(verb, [f.verb for f in mine])`, so the refusal names `refuse` among the elements the slot accepts.
- `plugin/docs/reference/commands.md:2134`: the slot table still says the response verb accepts "one of the request pack's (`return`, `keep`, `refuse`)", and the page does not mention the new refusal.

Composition r4 returns every element a form slot accepts, and r3 names every element it accepts. Since this change both answers are wrong for this slot. A session that follows the listing picks `refuse` and is then refused, which is the wrong turn i1766 was written to remove.

Fix: leave `refuse` out of the verbs of the `response verb` slot, both in the listing and in the refusal's accepted elements, keeping the frame for `refusing`. Change the assertion at `test_spec_compose_slots.py:29` to say `refuse` is not accepted. Correct the table row in `commands.md` and say there that `refuse` is refused, naming `refusal object`.

### f2 Minor observation: refuse as the second verb still composes a refusal to a When line
- item: i1766
- where: shopfloor/plugin/scripts/spec_compose.py:78
`no_refusal_verb` reads only `RESPONSE[1]`, the `response verb`. From reading the code, a form with `"response verb": "return"`, `"response object": "roadmap"`, `"second verb": "refuse"` and `"second object": "request"` goes through `self.act(SECOND, ...)`, whose verbs still include `refuse`. `trees` then says "When", since no refusal slot is named. I did not run it. r49 speaks of the response slot only, and the vocabulary keeps the second act slot as a term of its own, so the line is met. The item's title, "every refusal a form composes is an If line", is not wholly true yet.

### f3 Minor observation: the claim that a batch is never smaller for the new order is not true under the review limit
- item: i1800
- where: shopfloor/plugin/docs/reference/commands.md:737
The page and the changelog entry both say "so a batch is never smaller for it". The pick is greedy under the review limit, so a different order can take fewer items. Worked example, with a limit of 1500: an epic's b1, b2 and b3 are estimated at 500 each, and a loose b4 at 800.

- The old order took b1, b2 and b3, three items.
- The new order takes b1 and b4 (1300), then leaves out b2 and b3 as over the limit, two items.

No requirement line promises the size, so the behaviour is not wrong. The sentence could say instead that the items passed over are still tried.

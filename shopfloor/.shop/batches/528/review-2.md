---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-528/review-2
kind: review
batch: batch-528
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/571
head: 5fc0b16f89bb42a679c4f416ed6be232fab2b2d4
range: 29fd8d0330d59a500940dd718c6b684f67adda61..5fc0b16f89bb42a679c4f416ed6be232fab2b2d4
result: clean
---

# batch-528 review 2

## Verdict

The fix closes f1: the response verb slot no longer accepts `refuse`, in the listing, in a refusal's accepted elements and in the docs. One new observation, about the second verb slot, does not hold the merge.

## Findings

### f4 Minor observation: the second verb slot still accepts refuse, so a When line with a refusal can still be composed
- item: i1766
- where: shopfloor/plugin/scripts/spec_compose_slots.py:262
The risk I checked was whether another response slot still lets a refusal through as a verb. The fix moves only the first act to `self.answers`. The second act still uses `self.responds`, both here in the listing and in `Builder.response` in `plugin/scripts/spec_compose.py`, and `no_refusal_verb` reads only the `response verb` slot.

From reading the code, not from a run: a form with response verb `return`, second verb `refuse` and second object `request` meets no refusal of its verb, and it is built under `When`, because `trees` writes `If` only when a refusal slot is named. `spec slots` also still offers `refuse` for `second verb`.

The text of r49 names the response verb, and the refusal verb's definition speaks of "the verb of the response", so this is an edge the line does not clearly cover. The item's title does say every refusal a form composes is an If line. The table in `plugin/docs/reference/commands.md` describes `second verb` as "as the response's verb and object", which now reads as if `refuse` were refused there too.

Possible fix, as a later item: take the second act's verbs by `self.answers` as well, and refuse `refuse` there naming `refusal object`.

## Earlier findings
- f1: fixed

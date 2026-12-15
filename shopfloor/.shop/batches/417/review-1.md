---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-417/review-1
kind: review
batch: batch-417
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/437
head: d2e81efcf28eff5e997c29dccf3b481dcc658dcd
range: e6599493da2c7097c7e306e1c204a999d4df5ef2..d2e81efcf28eff5e997c29dccf3b481dcc658dcd
result: clean
---

# batch-417 review 1

## Verdict

The batch builds all three items: the batch page (pages r52–r56), the handoff's per-epic counts (handoffs r11) and the narrowed SessionStart names table (items r144–r146). The retired lines r4, r79 and r134 have their scenarios and handlers removed together with them, and no test of a live line is weakened. The code map rows are written and every run passes. There are three minor observations about wording in the specification and the item, and nothing to fix now.

## Findings

### f1 Minor observation: g146's title and scenario titles put needs-input items among those not listed, contradicting r144
- item: i1616
- where: shopfloor/spec/capabilities/items.md:436
The title of g146 reads "A session that starts is told the names listing in place of an idea, an item in a batch or an item that needs input". Its line r146 names only `idea` and `in-batch`, and r144 says a `needs-input` item within the limit is listed. The generated scenarios carry that title. The titles of g144 and g145 say "shaped or ready" but their lines also cover `needs-input`. The code follows the lines, since `NAMED_ITEM` includes `needs-input`, so nothing behaves wrongly. But a reader of the titles would expect the opposite. Fix: in a later item, retitle the groups to match their lines.

### f2 Minor observation: the vocabulary's definition of overflow leaves out needs-input items
- item: i1616
- where: shopfloor/spec/vocabulary/tracking.md:307
The new definition of **overflow** says "An item that is shaped or ready overflows the names limit when at least the names limit of the items that are shaped or ready come before it". r144 and r145 apply overflow to `needs-input` items too, and `open_rows` in conversation_names.py ranks `needs-input` items among those counted against the limit. The test confirms this: the needs-input item b51 is ranked first. The definition is narrower than both the lines and the code. Fix: add `needs-input` to the definition.

### f3 Minor observation: the item's title names stages the batch page does not show
- item: i1625
- where: shopfloor/plugin/scripts/spec_page_batch.py:12
The title of i1625 says the page shows the batch's status "among started, building, reviewed and merged". `STAGES` is `building`, `in-review`, `awaiting-merge`, `merged`, which matches `STATUSES` in plugin/scripts/batch_plan.py. The code is right, because r52 only asks for the batch's status, and the CHANGELOG names the right stages. Only the item's title is out of step with the code.

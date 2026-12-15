---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-416/review-1
kind: review
batch: batch-416
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/436
head: afd9e7826e2a6a97c595279d1650c1f0feb6b6d8
range: b413784ca15cd5e62440cbe71e193f975d82ceb4..afd9e7826e2a6a97c595279d1650c1f0feb6b6d8
result: clean
---

# batch-416 review 1

## Verdict

The batch builds all four requirement lines. `shop spec show feature` returns the product feature, every item placed under it with its status, the number of those items and how many are delivered, and it refuses a product feature the product does not hold, naming it (product r109, r110). `shop work backlog` lists each item not delivered that an epic holds, under its epic and then under the product feature it moves forward, or under `no product feature` (items r142, r143). The new Python files are under 300 lines and have rows in the code map. Every check run at the head passed, as it did at the base. There is nothing to fix now; I have two observations.

## Findings

### f1 Minor observation: the upcoming section lists withdrawn and refused items as upcoming work
- item: i1618
- where: shopfloor/plugin/scripts/backlog_upcoming.py:25
`groups` leaves out only `delivered` items. I checked `ordered` in backlog_view.py, which feeds it: its `STATE_ORDER` covers all eight statuses, `refused` and `withdrawn` included. So an epic's withdrawn or refused item appears under `## upcoming by epic and feature`. This matches r142/r143 word for word ("whose status is not `delivered`"), but the item's title calls the section "the work not yet delivered", and a withdrawn item is not upcoming work. The way to change this is a new line that leaves out `withdrawn` and `refused` items, not a change to the code here.

### f2 Minor observation: the new feature column appears for items no epic holds
- item: i1618
- where: shopfloor/plugin/scripts/backlog_view.py:116
The state tables now get an `epic` column and a `feature` column whenever any item has one. The `feature` cell is filled for every item with a `feature:` line, including items no epic holds. r142 asks for the feature only for an item an epic holds and that is not delivered, and the upcoming section already gives it there. The extra column is a display aid, and the scenario handlers rely on it (`holds_listed` reads the row's cells). Nothing is wrong today, but the column shows something no line asks for. It could be limited to rows of epic-held items, or covered by a line.

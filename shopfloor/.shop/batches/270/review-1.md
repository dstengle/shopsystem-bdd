---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-270/review-1
kind: review
batch: batch-270
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/292
head: 3cfccf354cfd4987bd7603d8fbec8f70c9550674
range: bf8e9435c1fa8292e8652542acf951a5fe48461f..3cfccf354cfd4987bd7603d8fbec8f70c9550674
result: fix-now
---

# batch-270 review 1

## Verdict

The batch builds b1209's rank lines (r17-r19) and the roadmap's lines r20, r22, r24 and r26. It builds r25 wrong: the item order is a depth-first walk, so an item's prerequisite of low value can be placed before an item of high value that has no dependency. One finding to fix.

## Findings

### f1 Important fix now: the roadmap can place a low-value item before a high-value item with no dependency, against r25
- item: b1209
- where: plugin/scripts/epic.py:212
`epic.ordered` walks the items depth-first. It takes them sorted by `key` and places each item's prerequisites just before it. When a high-value item depends on a low-value item, that low-value item is placed as soon as the walk reaches the item that depends on it. It then comes before any other high-value item that sorts later and has no dependency.

Reproduction: an epic that is not closed holds b1 (`high-value`, depends on b3), b2 (`high-value`, no dependency) and b3 (`low-value`). Run `shop work epic roadmap`, or call `epic.ordered([b1, b2, b3], epic_roadmap.by_value)` directly. The order is b3, b1, b2. That breaks r25, which says the high-value item with no dependency (b2) comes before the low-value item (b3). b2, b3, b1 meets both r24 and r25, so the two lines do not conflict.

The new test `test_a_prerequisite_goes_before_an_item_of_higher_value` (tests/scripts/test_epic_roadmap.py:25) has the same shape and asserts the depth-first result. If b3 there were `high-value`, the expected `["b2", "b1", "b3"]` would itself break r25. The r25 scenario misses this because it holds only two items and neither has a dependency.

Fix: order the items with Kahn's algorithm. At each step, place the item that `key` ranks first among the items whose prerequisites in the list are all placed. A high-value item with no dependency is ready from the start, so it is placed before any low-value item. Keep the current cycle tolerance: when a cycle leaves no item ready, place the first remaining item by `key`. Add a test with the three items above that expects b2, b3, b1.

### f2 Minor observation: an open item held by a closed epic is in no part of the roadmap
- item: b1209
- where: plugin/scripts/epic_roadmap.py:40
`in_epics` collects the items of every epic, closed ones included. The roadmap leaves closed epics out. So an item that is still open in an epic that was closed with it unfinished (`close` does not check the epic's items) appears neither under an epic nor under "In no epic". No line says otherwise: r26 covers only items in no epic. But the item's title says the ideas outside every epic come last, and this item drops out of the roadmap the person steers by. Reproduction: an epic holds b5 with status `idea`; run `shop work epic close epic-1`, then `shop work epic roadmap`; b5 is not printed. Possible fix: build `in_epics` from the epics that are not closed only.

### f3 Minor observation: ranking an epic later can leave a gap in the ranks
- item: b1209
- where: plugin/scripts/epic.py:174
With epics A=1, B=2 and C=3, `shop work epic rank A 3` moves only C, to 4, and leaves no epic at 1 (B=2, A=3, C=4). The order still follows the ranks, so r22 holds. But the printed ranks are no longer 1..n, and a later `rank X 1` moves nothing. The item says this shifting is left to the batch, so this is recorded only as an observation.

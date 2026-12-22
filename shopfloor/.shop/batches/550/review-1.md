---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-550/review-1
kind: review
batch: batch-550
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/602
head: 2ef7514535c75ca449f5befa90b53f9db0472bf0
range: 0006d9e2d21360e2f3de81e535ab0ae327189436..2ef7514535c75ca449f5befa90b53f9db0472bf0
result: fix-now
---

# batch-550 review 1

## Verdict

The batch builds the lines of i1878, with one fault to fix: an item linked to itself is kept with that origin, and `work show` then says it has none. The checks in `## Runs` pass, the change is within its size limit, and I found no test removed or weakened.

## Findings

### f1 Minor fix now: an item whose origin is itself is shown as having no origin
- item: i1878
- where: shopfloor/plugin/scripts/backlog_origin.py:129
items#r229 says that while an item has an origin, showing the item returns that origin. `link` accepts the item itself as its origin: `reference` only checks that the item exists, and nothing compares it with the item being linked. So `shop work link origin --item i1 --origin i1` commits `origin: i1` and prints that i1 has the origin i1.

`chain` then starts with `at = item.origin`, and its loop condition `at != item.name` is false at once, so it returns an empty list. `shown` prints `  origin: -` for an empty list, the same as for an item with no origin. With `--json` the two forms disagree: `origin` is `i1` and `chain` is absent. I read this in the code and did not run it. The unit test of chains that come round covers only a loop through a second item (b1 to b2 to b1), so it does not catch this.

Fix: always put the item's own origin in the chain, and apply the stop at the item's name only to what follows it, for example:

```python
while at and at not in out and (not out or at != item.name):
```

Add a case to `test_a_chain_ends_where_a_thing_is_gone_or_comes_round` for an item whose origin is itself. Refusing the self-link is not the fix here, since no line of the batch asks for that refusal.

### f2 Minor observation: decision 0106's list of what provenance cites is narrower than the origins now kept
- item: i1878
- where: shopfloor/plugin/scripts/backlog_origin.py:57
The accepted design-decision records-are-kept-never-cited says an item's provenance "cites only quotes, requests and decisions, never a record". The new `origin:` header also names reports, review findings, batches, observations, jobs, slices and items, as items#r211 to r219 ask. A record itself is still refused, which `test_an_origin_that_does_not_exist_is_refused_naming_it` covers with `record/2026-12-01-a`, so the main point of the decision holds.

The closest case is an observation: `_observation` reads it from `observations.md` in the records folder. The code follows the lines, so nothing here needs changing. The decision's sentence no longer describes everything an item may cite, and a later decision could say that an origin is not limited to that list.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-274/review-1
kind: review
batch: batch-274
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/296
head: 139a8e4ed6304a65025d71a12fafcd4806451b3f
range: 266bdc8f3f5d225ead78d89e0c8180b69e9257a4..139a8e4ed6304a65025d71a12fafcd4806451b3f
result: clean
---

# batch-274 review 1

## Verdict

The batch builds both items. b1215's `shop work epic clusters` meets r37 to r41. It joins ideas with union-find over `depends_on`, limited to ideas in no epic, so an idea's prerequisite lands in the same cluster (r37) and a lone idea gets a cluster of its own (r38). Items held by any epic are left out (r39), and so is anything whose status is not `idea` (r40). Each row prints the item's `capability`, or `none` (r41). Each of these has a generated scenario. The new file has its code-map row and every run passed.

b1216's task commit touches only the chore files: CHANGELOG, README and test_readme_pitch. The README's new L3 text, "from `removed` to `kept`", is what `spec_findings.bad_set` prints for a line with a `from` state. No test was weakened: the L1 assertion stays, the clash test now also asserts that no L3 is printed, and the earlier L3 check moved to its own test with the stricter `from` wording. The decisions and rules I checked are met: 0179 (`--json` and a non-empty answer when nothing is left), 0185 (the command writes nothing and opens no epic) and the 300-line limit. The change is 516 lines, under the 1000 limit.

## Findings

### f1 Minor observation: clusters are ordered largest first, which no line asks for
- item: b1215
- where: plugin/scripts/epic_clusters.py:30
r37 to r41 do not say what order clusters come in. The code sorts them by size, largest first, then by lowest item number, and orders items within a cluster by dependency, then value. The commands reference and the code map describe this order, but the capability gives no Implementation section for it and no scenario checks it. It is harmless presentation, recorded so a later line can state the order or leave it unstated.

### f2 Minor drop: the scenario handler's docstring gives the row without its value column
- item: b1215
- where: tests/scenarios/epics_handlers_then_clusters.py:3
The docstring gives a row as `| <id> | <capability> | <title> |`, but `shown` prints `| id | capability | value | title |`. The regex reads only the first two cells, so behaviour is unaffected. Only the docstring is wrong.

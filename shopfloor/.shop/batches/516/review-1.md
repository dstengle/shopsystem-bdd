---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-516/review-1
kind: review
batch: batch-516
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/560
head: 21a8b1805704e389f844dca3bfa41ecee35cecfc
range: 9a4049de49a332fc59686f8720bd44ccab0ae580..21a8b1805704e389f844dca3bfa41ecee35cecfc
result: clean
---

# batch-516 review 1

## Verdict

The batch builds i1775's chore. The change stays inside the item's files (tests/scenarios, release/upgraded_suite.py, docs/reference/code-map.md). It adds the group-id table and the collection hook that tags each scenario with the group id its requirement had. On a spec that still has groups, the hook changes nothing. The upgraded-suite script takes `--at-most <n>` as the item's answer asks. Both new Python files are well under 300 lines, and each has a code-map row. No test is removed or weakened, and every check passes as it did at the base. There is no finding to fix now; two observations follow.

## Findings

### f1 Minor observation: the change is over the size limit, almost all of it the group-id table
- item: i1775
- where: shopfloor/tests/scenarios/group_ids.json:1
The change is 5 files, +1842 -3, against a limit of 1000 changed lines. Of these, 1713 lines are `tests/scenarios/group_ids.json`, the data table the item's note asks for: one capability#r<n> to g<n> entry per line, written once. The code itself (`group_ids.py`, `upgraded_suite.py`, the conftest hook and two code-map rows) is about 130 lines.

### f2 Minor observation: `--at-most` can pass a failed run when no FAILED or ERROR line is printed
- item: i1775
- where: shopfloor/release/upgraded_suite.py:44
`suite` counts failures only from stdout lines that start with `FAILED ` or `ERROR `, from pytest's `-rfE` short summary. If pytest exits 1 and none of its lines start that way, the count is 0 and `--at-most` returns 0. That could happen if the summary format changes or a plugin prints it differently, so the check would pass a failed suite. A test that both fails and errors in teardown is also counted twice. A sturdier check would read the counts from pytest's final `N failed` line, or treat exit 1 with no failures found as a failure. No client hits this today: under `-q -n auto -rfE` with this repository's pytest, the short summary is printed.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-479/review-2
kind: review
batch: batch-479
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/522
head: 3b9eabaa7442926fba9748bbe6d4ebb961b99b8d
range: 0cf82a6727bffeb29203d35c73ab8c6e4cd2d16c..3b9eabaa7442926fba9748bbe6d4ebb961b99b8d
result: clean
---

# batch-479 review 2

## Verdict

The fix builds r46. `run` now designs a transaction only when its mode is `delegated`. An `involved` one ends `accepted` with no designers request, and a new test plus the scenario Then show this. f1 is fixed. One observation remains about the follow-up the finding asked for.

## Findings

### f4 Minor observation: no backlog item says what an involved transaction's run does instead of the design
- item: i1716
- where: plugin/scripts/context_run.py:195
f1 asked for a line, written through `shop work idea`, saying what an involved context run does in place of the design: wait for the person's design-decision, then carry on. That way `run` would not just stop at `accepted`. I searched `.shop/backlog/` in the tree for `involved`. Only i1688, i1694 to i1696 and i1715 to i1717 match. i1717 makes slice and goal runs involved by default and i1715 covers slice scenarios' Then checks, so none of them covers an involved context run picking up again after the person's design. Today `run` at line 195 returns the accepted transaction. Nothing resumes it once the person keeps a design-decision, so an involved transaction is never shaped, built or delivered. No live line asks for that yet, so this does not hold the merge. Write the idea with `shop work idea` so this behaviour isn't kept only in this finding.

## Earlier findings
- f1: fixed

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-560/review-5
kind: review
batch: batch-560
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/614
head: 6c46e43400d90b12c508d6960ee3a26ceab9acfe
range: 6c46e43400d90b12c508d6960ee3a26ceab9acfe..6c46e43400d90b12c508d6960ee3a26ceab9acfe
result: fix-now
---

# batch-560 review 5

## Verdict

Tried again on 2026-12-22: keep, decide and a message an item already covers are answered well, the search found what it had to. investigate cannot save its record.

## Findings

### f6 Important fix now: investigate is denied the write of its record's body, the grant being of a form Claude Code does not take
- item: i1872
- where: shopfloor/plugin/scripts/conversation_grants.py
The row grants `Write(<scratch>/**)`. Tried with `claude -p --permission-mode dontAsk --allowedTools`: `Write(.shop/scratch/**)` denies every write, in the folder too; `Edit(.shop/scratch/**)` lets the Write tool write in the folder and nowhere else, since a path is given to Edit rules, which hold for every tool that edits a file. An investigation tried on a clone in /tmp was refused its body twice and kept no record.

Fix: grant `Edit(<scratch>/**)`, the agent still declaring the Write tool; the docstring says why it is Edit. The test of the row holds the form. Its instructions say to file at most three ideas, the most worth doing, and name the rest in the record: the trial filed six.

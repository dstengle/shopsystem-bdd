---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-239/review-1
kind: review
batch: batch-239
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/261
head: 3b43555b6788f6979dc02b7768d56f98ac369290
range: befb32654656db082ad49d748b4a1909547a2edc..3b43555b6788f6979dc02b7768d56f98ac369290
result: clean
---

# batch-239 review 1

## Verdict

The batch builds both items. b1140's chore takes `codified`, the language version and `shopsystem-bdd` out of the four skill descriptions that had them, and widens the test to the whole description. The person's answer on the item dropped the one-liner opening, and the batch leaves it out. b1095 builds items r89-r96: `work shape`, `work ready` and `work withdraw` tell each report the item refers to once the move is committed, as do `work allocate`, `work deliver`, `shop work batch start` and `shop work batch merged`. The report is closed only when the moved item was the last one it waited on. Every run passed at `Head:` as at the base, the size is within the limit, and the code map and the import contract got their rows. I found nothing to fix now.

## Findings

### f1 Minor observation: the close count trusts that the report's record names the moved item
- item: b1095
- where: shopfloor/plugin/scripts/backlog_report_news.py:912
`tell` closes the report when exactly one item is still waiting: the items the report's record marks `linked`, with the moved item set to its status before the move. This assumes the moved item is among those marks. When it is not, two things can go wrong. If the issue lacks the item's `linked` mark (a comment deleted on the host, or a `reports:` URL added by hand) and one other marked item still waits, the report is closed while that item is undone. If no marked item waits at all, the report is never closed. Either way the result matches r94/r95's literal text, which counts the items the report refers to, but not what the person meant in the item's notes ("closed once every item it refers to is delivered or withdrawn"). Hardening: put the moved item in the waiting set before counting, so the test is `waiting(...) == [item.ident]` or nothing is waiting. Reproduction: link b<a> and b<b> to an issue, delete the issue's comment marking b<a>, then deliver b<a> while b<b> is `ready`. The issue is closed.

### f2 Minor observation: reports are told while the batch lock is held
- item: b1095
- where: shopfloor/plugin/scripts/batch_start.py:957
`_committed` calls `backlog_report_news.tell` for each picked item before it returns. This is a `gh issue view` plus `gh issue comment` per report, so a slow or unreachable issue host stretches the time `shop work batch start` holds the lock and keeps its worktrees half made. A failure is only a warning, so nothing is lost. Telling the reports after the lock is released would keep the start's time independent of the host.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-484/review-1
kind: review
batch: batch-484
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/529
head: 9bd2d6a40a6bf812f3da7172405dc3884ba53ce4
range: 30e067d3af6293b94b408d4672b0d139ba4677df..9bd2d6a40a6bf812f3da7172405dc3884ba53ce4
result: clean
---

# batch-484 review 1

## Verdict

The batch builds every line of i1728. r81, r82 and r83 are built by `spec_page_board.prioritized`: the ready items come before the shaped ones, and each status's items are sorted by backlog_view's `rank_key`. r85 and r86 are built by `spec_page_board.completed`, which reads `spec_batch_merges.last` over every merged batch, newest first, and gives each delivered item with the batch that delivered it and the day it merged. r87 and r88 are built by the `work` link that every page's `--json` now holds, and by the menu's `Work` entry, which now opens `/?work`. Retiring r1 and r62 follows the item's `retired:`. The columns follow decision 0224. The code map has rows for the new files, no file is over 300 lines, and every check in the runs passed at `Head:` and at the base. No test is removed or weakened. The work-page scenarios that existed before now run on a shop with no ready, shaped or delivered items (`quiet`), so their claim that every link is to a batch still holds. The change is under the size limit.

## Findings

None.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-529/review-1
kind: review
batch: batch-529
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/573
head: cd1a30cf23618ba4701612415a066358d0e4a178
range: b71c23f8766795b8a1b484aef678b92a8ef4ee33..cd1a30cf23618ba4701612415a066358d0e4a178
result: clean
---

# batch-529 review 1

## Verdict

The batch builds its three items: `v_c4` accepts an entry whose item is `in-batch` and still fails any other undelivered status (r253, r254), `--help` may be named and is asked for of no contract, and the pick checks its items together once and falls back to the walk one by one. Nothing to fix before the merge; two observations. The change is within the size limit and every run in the brief passed.

## Findings

### f1 Minor observation: each item readied or given its go-ahead starts a whole warming of its own
- item: i1814
- where: plugin/scripts/backlog_moves.py:200
The risk I looked at was several items readied or given their go-ahead in a row, which is how a batch is usually made up. Each call of `batch_warm.start` starts a detached process, and nothing there looks for one already running or stops one that is out of date. `readiness_before.locked` shares the work only between checks of the same key. Each added item changes the state of all the picked items together, so that key differs from one warming to the next. Five go-aheads given one after another can therefore leave up to five warmings running side by side. Each checks a "together" state that the next go-ahead makes obsolete, and each sizes its pool by `spec_prefetch.shared` as if it were alone on the machine. The results stay right, and the cost is processor time just before an opening. I read this in the code and did not run it. A later item could let a new warming replace the one before it.

### f2 Minor observation: the kept results are never cleared
- item: i1814
- where: plugin/scripts/readiness_kept.py:49
The key of a kept result covers the bytes of the whole `spec/`, the plugin's scripts and grammar, and the items' lines. Any change to one of these makes every file under `readiness/kept/` unreachable, and neither `readiness_kept` nor `readiness_before` removes a file. The folder grows with each check of a new state. The files are small, holding only reasons and warnings, and `readiness_before` already behaves this way, so this is hardening only: remove files older than some age when a result is written.

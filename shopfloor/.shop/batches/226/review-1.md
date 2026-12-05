---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-226/review-1
kind: review
batch: batch-226
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/249
head: 57be950d444e85098ac34758202ded7c67a643ca
range: 8cc46e9d56e88168b8c5461b0fee1fde1548f986..57be950d444e85098ac34758202ded7c67a643ca
result: clean
---

# batch-226 review 1

## Verdict

The batch builds all four chores, and I found nothing to fix now. b1073 adds the two code-map rows. b1075 makes the conftest template look in the plugin cache under both shopfloor and shopsystem-bdd, and adds an upgrade that rewrites a conftest of the 0.41.0–0.50.0 form. b1076 makes the review checks run the scripts where the context keeps them, and makes the Rules look for CLAUDE.md from the context folder up to the git top. b1077 makes `measure batch` and `batch merged` (through `figures_of`) read the git top's project directory when the context folder's holds no transcript. Four observations follow. None of them holds the merge.

## Findings

### f1 Minor observation: the three new test files have no code-map row, and three rows now describe their files wrongly
- item: -
- where: docs/reference/code-map.md:301
CLAUDE.md says "A new concern gets a new Python file and a row there". The batch adds `tests/scripts/test_conftest_finds_shopfloor.py` (b1075), `tests/scripts/test_review_brief_runs.py` (b1076) and `tests/scripts/test_measure_batch_root_sessions.py` (b1077). None of them has a row in the code map: I searched it for each name and found none.

Three existing rows are also out of date:
- `scripts/upgrades/migrate_upgrade_conftest.py` (line 301) still names only `OLD`, not the new `EARLIER` form.
- The `batch_brief.py` row does not mention the checks named where the context keeps the scripts, or the CLAUDE.md search up to the git top.
- The `measure_batch_read.py` row does not mention `sessions_dir`.

These chores were only allowed to change `plugin/scripts` and `tests`, so they could not touch `docs/`. This is the same gap that b1073 filled for batch-225. Fix: file an item, like b1073, that adds the three rows and updates the three stale ones.

### f2 Minor observation: no check ran on this review, so size, tools check, features and bindings went unchecked
- item: -
- where: -
All five runs in `## Runs` exited 2 at the head and at the base (`python3: can't open file '.../shopfloor/scripts/tools'`). That is the fault b1076 fixes, so the batch did not cause it. It also means `tools size`, `tools check`, `features generate --check`, `features bindings --unbound` and `spec decisions --check` were not checked for this change. For the same reason, `## Rules` says "none" even though the shop's root holds CLAUDE.md. I read CLAUDE.md from the tree myself and applied it.

I counted the lines of every Python file the change touches, since the size rule could not be run. `batch_brief.py` has 288, `migrate_init.py` 246, `batch_command.py` 149, `measure_batch.py` 151, `measure_batch_read.py` 121, `migrate_upgrade_conftest.py` 78, and the new tests have 63, 67 and 48. All are within the 300-line limit. The change does not touch any `.feature` file.

### f3 Minor observation: `review_reply` still reads the reviewer's transcript from the context folder's project directory only
- item: -
- where: plugin/scripts/review_reply.py:85
b1077 fixed where `measure batch` and `batch merged` look for transcripts. `review_reply.py:85` still uses `project_dir(root)`, which has the same fault: sessions run at the shop's root, and Claude Code keeps their transcripts under the root's project directory. As a result, `shop work batch reviewed --reply` may not find this dispatch's transcript. It would then fall back to the findings file that the batch session saves.

No line of this batch names `review_reply`, so this is outside the batch. I verified the risk only by reading line 85. Fix: switch it to `measure_batch_read.sessions_dir`, recorded with `shop work idea`.

### f4 Minor observation: one stray transcript in the context folder's project directory hides every batch's transcripts at the root
- item: b1077
- where: plugin/scripts/measure_batch_read.py:112
`sessions_dir` decides once which project directory to read: the context folder's if it holds any `*.jsonl` file at all, otherwise the git top's. The choice does not depend on the batch's time window. So a single session ever opened in `shopfloor/` would make every later batch, whose sessions ran at the root, measure from the context folder's directory and report a partial cost or 0.

The item does ask for the context folder first, so this is hardening rather than a wrong answer. Reproduction: write one transcript under `project_dir(ctx)` dated outside the batch's window, and the batch's transcripts under `project_dir(top)`. `figures_of` then reports a cost of 0. A fix would be to read both directories, or to choose the one that holds transcripts within the batch's window.

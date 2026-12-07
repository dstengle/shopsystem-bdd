---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-07-recent-batches-take-longer-and-load-the-cpu
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-07
---

# Recent batches take longer and load the CPU

# Recent batches: why they take longer and load the CPU

Asked by the person on 2026-12-07 after batch-281: batches take longer and the machine's fan runs. Item i1237.
Sources: the operational review `measurements/2026-12-07-operational-review-batch-250-to-batch-281.md`, the
batch measurements, and the batch-281 workflow run's agent transcripts (wf_bb7709cc-b49).

## The trend

| batches | median wall time (s) | wall time per batch (s) |
|---|---|---|
| 270-276 (before the batch workflow) | 714 | 1061, 598, 1028, 1375, 714, 590, 356 |
| 277-281 (run by workflows/batch.js) | 1724 | 1153, 1724, 1769, 1002, 2828 |

The suite itself did not get slower: a review run stays about 85 s (59.6 s in batch-281), a done run fell from about
36 s to about 20 s. Since batch-277, when the batch workflow started, the batches have measured agents labelled "judge"
running on opus (`model.judge`), counted as planning and workflow-subagent time. In batch-281 that time was 1757 s
(median 425 s) and cost 2.78 (median 0.48), both outliers.

## batch-281, minute by minute

| agent | from | to | minutes |
|---|---|---|---|
| three implementers, in parallel | 21:59 | 22:15 | 16 (t1 was the longest; t2 and t3 were done by 22:04) |
| judge "fix task" (1) | 22:16 | 22:29 | 13 |
| judge "fix task" (2) | 22:29 | 22:37 | 8 |
| judge "submit batch" | 22:37 | 22:44 | 7 |
| reviewer, conclude, advance | 22:44 | 22:46 | 2 |

About 28 of its 47 minutes went to three judge agents after every task was done:

- **fix task (two judges, 21 min).** t1 (i1230) and t3 (i1236) both changed `spec/capabilities/parsing.md` and
  `spec/adapters/cli.toml`, so their branches conflicted. The first judge merged them by hand in t3's worktree, ran
  `shop work batch review` (215 s and 93 s waits) and a targeted test (241 s). The second judge copied the repository
  into a scratch folder and ran the whole suite there (88 s), then fixed code-map and corpus files.
- **submit batch (one judge, 7 min).** `work batch review` refused a t2 commit whose `Item:` trailer was not in the
  message's last paragraph. The judge amended it and ran `work batch review` twice (99 s, 188 s).

Every `work batch review` run merges the branches and runs the whole suite, so each judge retry costs minutes.

## The CPU fan

`pytest.ini` has `addopts = -n auto`. On this 32-core machine every full-suite run starts 32 xdist workers. The
implementers run in parallel and also run the whole suite themselves, outside `work batch done`:

| agent | full-suite runs of its own | targeted runs |
|---|---|---|
| t1 i1230 | 8 (each 70-140 s) | 26 |
| t3 i1236 | 2 | 18 |
| judge fix task (1) | 3 | 6 |

That is 13 full-suite runs of the agents' own, besides the 7 runs that shop made (3 done, 4 review). When two or three
of them overlap, 64-96 test processes run on 32 cores. Load average stood at 10.4 over 15 minutes when the batch ended.
No process was left running after the batch: the other processes are idle Claude Code sessions and VS Code's.

## What crept in

1. The batch workflow (from batch-277) hands a conflict between two items' branches, and a refused submit, to an
   opus judge agent. The judge repeats `work batch review` and full suites while it works. Batches 278, 279 and 281
   each had judge steps, and wall time doubled.
2. Implementers run the whole parallel suite on their own, several times per task, three tasks at once. That uses
   every core for minutes at a time.
3. Opening time grew too: line parse took 133 s in batch-281 (median 26 s) and the grammar 4 compile took 53 s (median
   18 s). i1220 already covers this.

## Backlog

- A new idea: a conflict between in-batch items' branches is settled as the later item's implementer step, and a
  refused submit's trailer fix by a step that does not rerun review per attempt; no judge loop.
- A new idea: implementers run only their targeted scenarios and leave the whole suite to `work batch done`, and the
  parallel tasks' suites share the cores (xdist workers divided by the running tasks).
- i1220 annotated with the batch-281 line parse and grammar compile figures.

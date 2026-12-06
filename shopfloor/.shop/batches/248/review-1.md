---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-248/review-1
kind: review
batch: batch-248
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/270
head: 76d63c8f399a495f1bd3e1b2938a51807740fdd4
range: 010c9339f1e84df40e54399206a67855cc288efc..76d63c8f399a495f1bd3e1b2938a51807740fdd4
result: fix-now
---

# batch-248 review 1

## Verdict

The batch builds b1164, and it builds b1157's measurement#r16 apart from one figure: the tool run called "full-suite runs" is not the time of full-suite runs. That figure must be fixed. There are also two minor observations.

## Findings

### f1 Important fix now: the "full-suite runs" tool run is the sum of the done and review runs, not full-suite runs
- item: b1157
- where: plugin/scripts/measure_review_figures.py:64
The line asks for the trend of the duration of every tool run. `_runs` adds a tool run called `full-suite runs` and gives it `figures.get("test_time_seconds")`. I checked where that figure comes from: `batch_timings.figures` (plugin/scripts/batch_timings.py:84-91) sets `test_time_seconds` to the sum of the batch's `done` and `review` runs, and those are its only `test_runs`. Nothing kept there times a full-suite run.

So the review prints a row whose name says one thing and whose value is another. Its value is exactly `done runs` plus `review runs`, the two rows just before it, so it counts the same time twice. Its trend and outliers are presented as full-suite time to the person reading the review. commands.md ("the time of each tool run (done, review, full-suite runs)") and the code-map row repeat the wrong name.

The scenario does not catch it, because its tool runs are bound only to `done runs` and `review runs` (tests/scenarios/telemetry_handlers_trends.py:708-709).

Fix: remove the `full-suite runs` figure, or rename it to what it is (the total of the done and review runs). Update the docs and the code-map row to match.

### f2 Minor observation: `measure`'s contract text does not name the new command
- item: b1157
- where: plugin/scripts/measure:14
The `CONTRACT` block lists `batch`, `defect`, `show` and `compare` but not `review batches`, so `measure`'s contract help says nothing about the review, what it keeps or what it refuses. Fix: add one entry for `review batches --batch <batch>`.

### f3 Minor observation: the signals leave out some of what the vocabulary's "signal" names
- item: b1157
- where: plugin/scripts/measure_review_figures.py:58
The vocabulary added by this batch defines a signal as including "refused done runs by reason", "flaky tests" and "stalls". `_signals` gives refused done runs as one count with no reason, and gives no flaky-test or stall figure. The line says "every signal of the operational review". The measurement does not record those figures today, so I graded this as hardening and not a wrong answer. To reproduce: run `shop measure review batches --batch batch-<n>` on any measured batches; the trends table has no row for flaky tests or stalls. Either narrow the vocabulary's definition or record those figures in `measure batch` first.

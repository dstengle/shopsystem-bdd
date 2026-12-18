---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-18-where-a-batch-s-wall-time-goes-and-how-to-cut-it-batches-479-486
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-18
---

# Where a batch's wall time goes, and how to cut it (batches 479-486)

# Where a batch's wall time goes, and how to cut it (batches 479–486)

An independent architect's investigation, asked for by the person on 2026-12-18 ("batches take around 20 minutes, even batch-485 which cost only $0.91 … Why does it take even 12 minutes?"). Read-only; evidence from the driver logs (`.shop/worktrees/batch-*-driver/node-runs.jsonl`), `.git/shopsystem-bdd/timings.jsonl`, the measurement records, git commit times, PR #530's `mergedAt`, and three reproduction runs in scratch clones.

## Answer

batch-485's 19 min 55 s was 7 min 46 s of machine work and 12 min 9 s of waiting: 9 min 50 s for the person to merge the pull request and 2 min 19 s more until "merged" was typed and recorded. Across seven one-item batches, wall time comes from:

1. the merge waiting on the person (28% of all wall time);
2. the first `work batch done` running on a cold parse cache (5–6 min where about 40 s is enough), in 6 of 7 batches;
3. refusal rounds: a failure found late costs a repair, another `done` and often another 3-minute whole-suite run;
4. the whole suite at review: 161–188 s on 32 cores, about twice what it took on 2026-12-07 (about 85 s).

Agent think time is small (batch-485: implementer 2 min 20 s, reviewer 28 s). Every batch since 479 held one item (`batch_size` is 7), so every fixed cost is paid once per item.

## batch-485 timeline (i1729, one line)

| from (UTC) | phase | duration | evidence |
|---|---|---|---|
| 18:17:44 → 18:18:15 | opening, `work batch start` | 30 s | pick and readiness 6 s, item check 9 s, features/corpus 5 s, catalogues 5 s, worktree 2 s |
| 18:18:22 | graph start + `batches.resume` | 2 s | node-runs |
| 18:18:24 | implementer agent | 140 s | 28 requests, $0.57 |
| 18:20:44 | `work batch done` | 41 s | 1129 tests of 89 files the change reaches, 38.6 s |
| 18:21:25 | `work batch review` | 215 s | rebuild/merge/changelog about 15 s, spec checks about 10 s, whole suite 185 s, push + PR about 4 s |
| 18:25:00 | `work batch brief` | 30 s | the 5 `[review] checks` at head and base |
| 18:25:30 | reviewer agent | 28 s | $0.29 |
| 18:25:58 | `reviews.conclude` → awaiting-merge | 4 s | |
| 18:26:01 → 18:35:51 | waiting for the person to merge | 9 min 50 s | GitHub `mergedAt` |
| 18:35:51 → 18:38:10 | waiting for "merged", then `work batch merged` | 2 min 19 s | |

The summary's "building 6 min 43 s" is start to pull request (it includes the whole-suite run); "review time 1 min 3 s" is brief + reviewer + conclude; the rest is the merge wait.

## batch-486 timeline (i1731, one line), 29 min 32 s

| phase | duration |
|---|---|
| opening (apply 33 s) | 72 s |
| implementer | 189 s |
| first `done`, cache cold | 366 s (passed) |
| `review` refused: breaking scenario | 223 s (whole suite 189 s) |
| repair agent | 34 s |
| `done` again | 38 s |
| `review` again | 225 s |
| brief | 17 s |
| reviewer, conclude refused (reply outside the findings form), `reviews.mend`, conclude | 61 + 1 + 7 + 5 s |
| waiting for the merge | 598 s |

Why the first review was refused: the opening's lines commit added model and vocabulary lines, which made the generated `plugin/docs/work-structure.md` stale. `tests/scripts/test_work_structure_page.py` was not among the tests `done` ran, because `batch_reach.unreached` diffs only from the lines commit onward. Only the whole-suite run caught it. The repair was one line and cost about 5 minutes. Separately, i1731's go-ahead was granted at 18:29:52 but its batch could not open until batch-485 merged at 18:40, since an awaiting-merge batch counts as open.

## Seven batches by phase (seconds)

| batch | implementer | first done | done again | repair/fix agents | review runs | brief | reviewer | merge wait | wall |
|---|---|---|---|---|---|---|---|---|---|
| 479 | 270 | 310 (refused: breaking) | 61 | 227 | 385 (2) | 26 | 76 | 14 | 1387 |
| 480 | 301 | 325 (refused: lint) | 35 | 51 | 404 (2) | 32 | 78 | 15 | 1263 |
| 481 | 178 | 372 | – | – | 206 | 14 | 28 | 13 | 827 |
| 482 | 418 | 397 | 33 | 342 | 418 (3, 2 refused) | 30 | 91 | 2224 | 4180 |
| 484 | 437 | 346 (refused: lint) | 39 | 13 | 205 | 13 | 45 | 282 | 1393 |
| 485 | 140 | 41 | – | – | 215 | 30 | 28 | 729 | 1195 |
| 486 | 189 | 366 | 38 | 34 | 448 (2, 1 refused) | 17 | 74 | 598 | 1772 |

Totals over 14,017 s: merge wait 3,875 s (28%); whole-suite runs about 2,050 s (15%); implementers 1,933 s (14%); first `done` above a warm run about 1,850 s (13%); refusal rounds about 1,070 s (8%); post-review fix rounds about 1,150 s (8%).

## Each phase against its floor, one-line item

| phase | 485 actual | floor | above the floor |
|---|---|---|---|
| opening | 30 s | about 10 s | readiness and item checks repeat `work ready` |
| implementer | 140 s | 60–90 s | normal agent work |
| `done` | 41 s warm, 300–400 s cold | about 10–15 s | cold cache; `test_bound` alone 28 s |
| whole suite | 185 s | about 50 s critical path (slowest test 47 s) | 6,159 tests, doubled since 2026-12-07; rerun after every refusal or fix |
| brief | 13–30 s | about 5 s | checks run at head and base; `tools check --base` repeats `done`'s lint |
| reviewer + conclude | 32 s | about 30 s | none |
| merge | 12 min 9 s | about 15 s | waiting on the person |

Cold `done` reproduced: batch-484's `done` test run took 36 s with a warm cache and 539 s with an empty `XDG_CACHE_HOME`. Cold, a few tests that read the whole live spec in one process dominate while 32 cores sit mostly idle: `test_revision_done …@live_logic` 533 s vs 12 s warm, `…@model_check` 529 s vs 8 s, `test_spec_migrated` 473 s vs 11 s, `test_bound` 454 s vs 27 s. The parse and PGF caches (`spec_parse_cache`, `spec_gf`) are keyed by a hash of the grammar's sources, so a batch whose lines change the model or vocabulary starts cold; `batch_warm` warms only the base after a merge, never the laid state of the batch being opened.

## Fixed and per-item cost

Per batch: opening about 25 s, graph start, whole suite 161–188 s per review round, brief and reviewer per round, push, merge wait, `merged` + `measure` + `spec check` about 40 s, and the block on the next batch. Per item: implementer, `done`, the cold-cache cost when its lines change the model, refusal rounds. Batches are single-item, so the fixed part (about 4–5 min of machine time plus the merge wait) is never shared.

## Recommendations, ranked by total saving over the seven batches

1. **The session merges a clean pull request itself and watches for the merge** (decision 0195 allows it; building-a-batch step 7 says the person merges). Where the person wants to look first, watch `gh pr view --json mergedAt` instead of waiting for the word. Saving about 3,800 s (27%). Risk: the look before merge on interface changes. Measure: merge wait in `measure batch`, target under 60 s.
2. **Warm the laid state at opening**: a detached warming of the task worktree (grammar 4 and step grammar compiled, every live line parsed through `spec_prefetch`) while the implementer works; or the whole-spec tests use the parallel prefetch. Saving about 1,850 s. Risk low. Measure: first `done` seconds, target under 60 s.
3. **Stop refusal rounds a cheaper check catches earlier**: the opening's lay rewrites model-generated docs; `batch_reach.unreached` counts the lines commit's changes; lint and size run before the tests and stop them on a refusal (`batch_finish.held` runs the tests to the end first). Saving about 1,070 s. Risk low. Measure: refused `batches.finish` / `batches.submit` per batch.
4. **Trim the suite**: slowest `test_codified2_scenarios` (2 × 47 s), `test_bound` 46 s, `test_docs_tutorial` 42 s, `test_tutorial_steps` 31 s, `test_vocab_audit_elsewhere` 28 s, graph-run scenarios of `test_batches` about 22 s; and at review skip tests `done` already passed when the merged tree equals the task head apart from the changelog. Saving about 900 s or more. Risk medium: the whole run caught 482 and 486. Measure: review seconds; a suite-time budget.
5. **Overlap review steps with the suite**: brief's checks during the suite run (about 200 s, riskless); the reviewer too (about 600 s; a wasted $0.30–0.50 review when the suite fails).
6. **Overlap batches or put more items in each**: open a batch while the previous awaits merge; let ready items gather. Throughput, about 4 min of fixed cost per extra item. Risk: conflicts the batch commands already handle.
7. **Opening's repeated checks**: about 100 s total. Risk low.

## Side observations

- About 113 leftover `batch-*-driver` folders under `.shop/worktrees/`.
- VS Code's file watcher used about 54% of a core during the investigation.
- `measure batch`'s wall time excludes opening: its window starts at the start commit.

---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-i1265-run-3b-the-compiled-batches-run-re-entering-batch-340-reached-awaiting-merge-with-one-clean-review
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# i1265 run 3b: the compiled batches.run re-entering batch-340 reached awaiting-merge with one clean review

# i1265 run 3b, program side: the compiled `batches.run` re-entering batch-340 reached awaiting-merge with one clean review

## Outcome in short

Run 3 ended refused at submit: test_check_scale broke while the machine was loaded, and r345 ended the run. Once the
usual batch on main had finished and the machine was quiet, the same compiled program re-entered the same batch with
the same setup:
- clone `.shop/scratch/i1265-run3` at base `7fa18a112`;
- harness `.shop/scratch/i1265-run3-harness`, `python3 run.py run3b batch-340`;
- real `claude -p` agents, `GH_TOKEN` unset, gh the stub;
- the clone's default whole-suite test command.

It ended **`done`** at `awaiting-merge` with no manual step:
- Resume took the batch, whose tasks were done, straight to submit (i1339).
- `work batch review` passed: the whole suite in 136.9 s.
- The program wrote the review brief and ran one `shopfloor:pr-reviewer`.
- The review was concluded clean: no fix-now finding, two minor observations, so there was no correction round.
- The stub was asked for `pr create` (PR "1000"), `pr comment` with `review-1.md`, and `pr ready`. Nothing reached
  GitHub and nothing was merged.

Run 3b took 215.5 s of wall time, of which the reviewer cost $0.7568.

## The run, node by node

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.49 | route from `batches.run` | resume | 0.12 |
| 0.62 | `batches.resume` | done | 0.11 |
| 0.72 | route | submit | 0.11 |
| 0.84 | `batches.submit` (`work batch review batch-340`, whole suite) | done, PR stub/1000 | 136.94 |
| 137.77 | route | brief | 0.10 |
| 137.88 | `batches.brief` (`work batch brief`) | done | 14.03 |
| 151.91 | route | `reviews.review` of the change | 0.13 |
| 152.04 | `reviews.review` (pr-reviewer, prompt: the brief's path alone) | done, findings kept | 62.93 |
| 214.97 | route | conclude | 0.14 |
| 215.11 | `reviews.conclude` (`work batch reviewed`) | done | 0.26 |
| 215.37 | route | **ends done** | 0.13 |

**Shop command time:** 152.1 s in all:

| command | count | time |
|---|---|---|
| review | 1 | 136.94 s |
| brief | 1 | 14.03 s |
| route | 6 | 0.73 s |
| reviewed | 1 | 0.26 s |
| resume | 1 | 0.11 s |

## The reviewer

| agent | wall (s) | cost | turns | input | cache-create | cache-read | output | permission denials |
|---|---|---|---|---|---|---|---|---|
| pr-reviewer | 62.9 | $0.7568 | 20 | 32 | 61,741 | 668,054 | 6,456 | 0 |

**Verdict:** both items are built, no test was removed or weakened, every run passed at `Head:` and at the base, and
nothing needs fixing before the merge.

**Findings** (both minor observations, none fix-now):
1. **i1281, `plugin/CHANGELOG.md:60`:** the entry says `work batch next` and `work batch route` both read a task
   with no lines as built. Only `batch_next.poll` calls `batch_queries.built`. The graph's route (`build_running`,
   r293, `batch_route_build.py:121-129`) still sends `implementers.build` for every running task, so under the
   LangGraph program the implementer is still asked to build a task it has nothing to commit for. See U1.
2. **i1281, `plugin/scripts/batch_next.py:47` and its lines 8-9:** two docstrings still describe `built` and
   `finish task` as being about a commit only.

## The change (batch branch `batch-340` against base `7fa18a112`): 9 files, +72 −5

| file | change |
|---|---|
| `features/batches.feature` | +14 |
| `grammar/corpus/spec/batches.md` | +21 |
| `plugin/CHANGELOG.md` | +2 |
| `plugin/scripts/batch_queries.py` | +17 −3 |
| `spec/adapters/cli.toml` | +1 |
| `spec/capabilities/batches.md` | +3 |
| `spec/modules/agents.md` | ±1 |
| `spec/vocabulary/agents.md` | ±1 |
| `tests/scenarios/batches_handlers_advance.py` | +12 |

There are 7 commits on the branch.

## Run 3 plus 3b: the program's totals

| | run 3 | run 3b | total |
|---|---|---|---|
| Cost | $1.9880 (2 builds) | $0.7568 (1 review) | **$2.7448** |
| Output tokens | 22,007 | 6,456 | **28,463** |
| New input (input + cache-create) | 130 + 117,791 | 32 + 61,741 | **162 + 179,532 = 179,694** |
| Cache-read | 3,025,062 | 668,054 | **3,693,116** |
| Wall | 528.9 s | 215.5 s | **744.4 s (12 min 24 s)**, plus the wait between runs and the 32.0 s opening |
| Building | 229.3 s | — | 229.3 s |
| Finishing | 52.1 s | — | 52.1 s |
| Submits | 247.1 s (refused on test_check_scale) | 136.9 s | 384.0 s |
| Review (brief + reviewer + conclude) | — | 77.2 s (14.0 + 62.9 + 0.3) | 77.2 s |
| Test runs | 2 done, 1 whole suite + 1 alone | 1 whole suite | 4 runs, plus the agents' own scoped runs |
| Reviews / findings | 0 | 1 clean, 2 minor observations | 1 clean |
| Manual steps | the re-entry after r345's refusal | none | 1 (re-entry) |

## Side by side with the usual workflow (batch-340 on main), same items, same base `7fa18a112`

| | usual workflow (batch.js, batch-340 on main) | compiled batches.run (runs 3 + 3b, batch-340 in the clone) |
|---|---|---|
| Got to | merged, PR 361 | awaiting-merge (stub PR 1000); never merged, by design |
| Cost | $3.29 | $2.74 |
| Output tokens | 44,185 | 28,463 |
| New input tokens | 392,927 | 179,694 (162 input + 179,532 cache-create) |
| Cache-read tokens | 6,781,596 | 3,693,116 |
| Wall | 16 min 28 s | 12 min 24 s in the two runs (plus the gap between them) |
| Opening | 35 s | 32.0 s (`work batch start`) |
| Building | 14 min 44 s | 229.3 s build + 52.1 s finish = 4 min 41 s |
| Review | 1 min 28 s | 1 min 17 s (brief 14.0 s, reviewer 62.9 s, conclude 0.3 s) |
| Test runs | 4: done t1 59 s, done t2 6 s, review 4 min 11 s refused on test_check_scale, review 2 min 2 s | 4: done t1 52.0 s, done t2 23.0 s, review 4 min 7 s refused on test_check_scale, review 2 min 17 s |
| Reviews and findings | 1, clean | 1, clean (2 minor observations) |
| Manual steps | 1: t2 finished by hand with an empty commit | 1: the re-entry after the refused submit (r345 ends the run where advance returns `look at failure`, T2 of run 3). t2 was built by an agent that made no commit ($0.42) and finished by the program |
| The same flake | test_check_scale broke the first submit in both | |

**Reading:**
- On these items the program reached the same end as the usual workflow, with about 17% less cost, 36% less output
  and half the cache-read.
- Its building was much shorter: the two builds ran in parallel, with no driver session around them.
- Its one stop was the same flake the usual batch met, and the usual batch's session handled it inside its loop
  where the program ended the run.

## Defects new in run 3b

### U1: i1281's change reaches work batch advance only, so the compiled program still builds a task whose item has no lines

- **Path:** the review of batch-340 (finding 1), checked by `git grep` on the batch branch.
- **Evidence:** `batch_queries.built` and `lineless` are called only from `batch_next.py:138` (`work batch next` and
  advance). `batch_route_build.build_running` (r293) still requests `implementers.build` for every running task. So
  in the program a model-only task (t2 here, $0.42 and 49.9 s) still gets a build that has nothing to commit, and a
  failed or refused build of it ends the run (r356).
- **Correction to run 3's record:** its observation that "once it merges, `work batch route` and `advance` go straight
  to finish" is wrong for `route`.
- **Source:** `plugin/scripts/batch_route_build.py` `build_running`; r368 names only `batches.advance`.
- **Proposed fix:** a line on r293's path that, when the batch is resumed, the driver finishes a running task whose
  item holds no requirement and no chore instead of asking to build it. The changelog's claim then holds.

Run 3's T1-T5 still stand. T1 was not exercised in 3b, which had no fan-out. T5's flake did not recur on the quiet
machine.

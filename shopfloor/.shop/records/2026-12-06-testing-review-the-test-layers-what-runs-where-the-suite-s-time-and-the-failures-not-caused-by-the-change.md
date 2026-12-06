---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-06-testing-review-the-test-layers-what-runs-where-the-suite-s-time-and-the-failures-not-caused-by-the-change
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-06
---

# Testing review: the test layers, what runs where, the suite's time and the failures not caused by the change

# Testing review (b1190): the test layers, what runs where, the suite's time and the failures not caused by the change

## Scope and method

- **What and when.** This review covers the shopfloor test suite on `main` at e71f98ad1, on 2026-12-06, on a 32-core machine. Four investigators produced the findings: an inventory of the layers, a map of what runs where, a measurement of the suite, and a history of failing and flaky tests.
- **How each claim is marked.** **[M]** means measured: run on this machine today, or read from the plugin's own run log `.git/shopsystem-bdd/timings.jsonl`. **[R]** means read in an item, a review or a commit. **[I]** means inferred from code or arithmetic and not run.
- **Load.** Other review agents ran tests in the same checkout at the same time, so the load average moved between 0.5 and 37 during the day.
  - The figures meant to be quiet come from runs at load under 2.5. Each figure below gives its load where it matters.
  - One full run started at load 22.9 and was thrown away.
  - The inventory's per-test seconds come from a run at load 19 to 32. They are inflated by roughly the same factor across all tests, so they are useful for ranking tests but not as absolute times.
- **How time and CPU were taken.** `/usr/bin/time` is not installed, so a Python wrapper using `resource.getrusage(RUSAGE_CHILDREN)` took wall time and CPU. One run also put a `git` wrapper and a `sitecustomize` (both in a scratch folder) on the path to account each process's CPU.
- **Nothing was changed.** No tracked file was changed and nothing was committed.

## The layers of tests

**Collection [M].** `python3 -m pytest --collect-only -q -n 0 -m ""` collects **4700 tests in 355 files** in 1.8 s.

- `pytest.ini:4` sets `addopts = -n auto --dist loadgroup -m "not fixture and not timing"`.
- The default run therefore selects 4695 tests. The 5 it leaves out are the `timing` tests.

| Layer | Files | Tests | What it checks | Test-seconds per full run (run #2, load 1.6) |
|---|---|---|---|---|
| tests/scenarios (pytest-bdd) | 23 test files, plus 306 handler and world files (and `__init__.py`, `conftest.py`) | 1115 | Each `test_<capability>.py` binds one `features/<capability>.feature`. Every scenario gets a fresh `tmp_path` repository and runs the shop programs as subprocesses. A requirement marked `unbuilt:` becomes a strict xfail through `plugin/scripts/work_items.py:82-90`. | 581 s (36%) |
| tests/scripts (unit and integration) | 330 | about 3562, plus 225 subtests | Tests plugin/scripts module by module. Groups by the first word of the file name: spec 749, model 450, backlog 301, batch 300, migrate 173, conversation 110, shop 106. Many import the modules directly. 85 files run programs through `tests/shop_run.py`. Also holds the conformance, trace and bound checks (test_spec_conforms, test_pr_review_trace, test_bound, test_shop_run). | 1032 s (64%) |
| tests/release | 2 | 18 | `release/publish.py`, against a local bare repository and a fake gh, with no network | 7 s (0.4%) |

**Marks [M].**

| Mark | Tests | In the default run? |
|---|---|---|
| `live_logic` | 6 | 5 of them. test_revision_done.py:121-123 is also `timing`, so addopts leaves it out. They form one xdist group on one worker (root conftest.py:72-78) and share the session fixture `spec_solve.run(REPO)` (tests/scripts/conftest.py:49-54). |
| `timing` | 5: test_revision_done.py:122, test_model_decisions.py:164, test_conversation_display.py:90, test_conversation_names.py:161, test_conversation_prompt.py:183 | No. addopts leaves them out. |
| `budget` | 2 real tests: test_cpu_budget.py:19 and test_grammar4_guards.py:156. test_batch_rerun.py:122 tests the retry itself. | Yes. An AssertionError is retried once in-process (tests/scripts/conftest.py:37-49). |
| `requirement(id)` | 13 | Yes. test_pr_review_trace.py reads them. |
| `fixture` | **0** | addopts filters it out, but no test carries it and pytest.ini does not register it, so the filter does nothing. |

**Unmarked tests that still depend on time [M].**

- **test_features_generate.py:242-252** compares `features generate --check` against a reference workload through `tests/scripts/cpu_budget.py`. It has its own single rerun, but it carries neither the `budget` nor the `timing` mark.
- **Wall-clock asserts** in the parallel run, with no mark:
  - test_check_lp.py:269, `< 0.5 s`
  - test_batch_brief_speed.py:40 and :57, `< PAUSE*2`
  - test_shop_files_bounded.py:33, `< 10 s`
  - test_check_scale.py:61-62, ratio bounds, in the live_logic group

**Tests that run on the live repository.** 72 files in tests/scripts resolve the repository root [I]. These are the heavy ones, in seconds per full run at load 19-32 [M]:

| Test | What it runs | Seconds |
|---|---|---|
| test_bound.py:37 | `features vocab --check` on the live repo | 26.4 (20.2 quiet) |
| test_features_generate.py:242 | `features generate --check` | 13.0 |
| test_decision_checks.py:27 | the same `features generate --check` | 12.3 |
| test_features_generate.py:255 `test_byte_stable` | full `features generate` on two copies | 11.8 |
| live_logic group | `spec_solve.run` (9.3 s under load, 4.6 s quiet) plus test_check_scale (17.6 s) | 27.1 on one worker |
| test_revision_done.py:24 module fixture | full `spec check --json` | 4.5 |
| test_decision_checks.py:33 | full `spec check --json` again | (not separated) |
| test_docs_tutorial.py | builds the notes example from an empty folder | 21.4 (16.5 quiet) |

**The same behaviour tested in two layers.** These are examples read from the code, not an exhaustive list:

- batches.feature:169-185 (a scenario the change does not reach) overlaps test_batch_reach.py and test_batch_reached.py.
- batches.feature:462 and :1291 (fix-now findings) overlap test_batch_reviewed.py:46.
- Broadly, 300 batch script tests sit next to 89 batch scenarios, and 173 migrate tests sit next to 59 upgrade scenarios [I].

## What runs where and how often

| # | Where | What runs | Selection | Timing tests | Retries | How often (batches 250-264) [M] |
|---|---|---|---|---|---|---|
| A | `work batch start`, laid-lines check (batch_applied.py:62 → batch_laid.py:49 → batch_tasks.run_tests) | `[batch] tests`, which defaults to `python3 -m pytest -q -p work_items` (batch_tasks.py:45) with addopts applied | Only the laid ids' unbuilt scenarios. About 350 paths go in `$SHOPSYSTEM_UNREACHED`. tests/release is still collected. | no | none | 15 "applied scenarios run" phase rows, 313 s, median 22 s; batch-264's row is 0.0 s, so 14 real runs |
| B | `work batch done` (batch_tasks.py:206-210 → batch_rerun.tests) | `[batch] tests`, non-strict, in the task worktree | The tests the change reaches (batch_reach.py:9-91, details below) | no | Rerun-first: the kept failed ids run alone, then the reached set. A budget test gets one inline retry. | 44 runs, 1586 s, median 36 s, max 65 s, 0 failed |
| C | `work batch review` (batch_review.py:164-165) | `[batch] tests`, strict, in the merged batch worktree | The whole suite minus the timing tests | no | Rerun-first under `rerun/batch-<n>`, plus the budget retry | 25 runs, 2087 s, median 84 s, max 95 s, 2 failed (both batch-264). That is 1.67 per batch: 15 first submits, 8 resubmits after fix-now rounds, 2 refused. |
| D | `work batch review` on a base merge (batch_base_merge.py:57-58) | `[batch] tests` with no key | The whole suite minus the timing tests | no | budget retry only | counted in C's kind |
| E | `work batch brief`, `[review] checks` (batch_brief.py:159-178, .shop/delivery.toml) | `tools size`, `tools check`, `features generate --check` (5 s), `features bindings --unbound`, `spec decisions --check` (6 s; one serial pytest run per check decision, `-o addopts=`; model_decisions.py:125) | The 11 check decisions' named tests | none named | none | Once per brief at the head. Once per batch at `forked_from` (cached in base-runs.json). |
| F | batch-implementer, by hand (batch_driver.py:80) | `pytest -p work_items tests/scenarios/test_<cap>.py -m "r<n> or …"` with addopts, so `-n auto` | The item's own scenarios | no | n/a | Not logged |
| G | Release (release/publish.py, published_git.py, split_since.py) | nothing: `grep -c pytest` gives 0 in all three | | | | never |
| H | CI and hooks | There is no `.github/`. plugin/hooks/hooks.json has no pytest. | | | | never |
| I | `-m timing` | Nothing runs it: no script, hook, release step or check decision | | | | **never** |

**Gated test time per batch [M/I].** Over batches 250-264 there were 2.9 tasks per batch. A mean batch spends about 2.9 done runs (106 s) + 1.67 whole-suite runs (139 s) + 1 laid run (21 s) ≈ **266 s, about 4.4 minutes of gated test wall time**. The F runs and the E checks come on top.

**What a done selects [M].** The selection was replayed for all 43 tasks against today's tree, so the counts are approximate.

- **Size.** The median selection was **662 tests**, with a range of 18 to 4695. 14 dones selected fewer than 200 tests.
  - batch-256 t2 and t3 touched `tests/scripts/conftest.py`, so they selected all 4695 tests (batch_reach.py:21, 82).
- **Time does not follow the selection.** 18 selected tests took 21.5-27.7 s. 800-1900 tests took 32-38 s. The whole suite with no unreached list took 39.4 s.

**The reach rule (batch_reach.py) [I].**

- A change to a plugin script alone never reaches a scenario test other than those of the capabilities the item's requirement ids name (:35), which are always reached.
- A change to a scenario handler reaches test_bound.py (:66), the 20-26 s test, and the item's own capabilities' scenario tests (:35), but not the scenarios of other capabilities that use the handler.
- The prefix rule (:69) sends one `batch_*.py` change to 31 files, which cost 306 test-seconds under load. One `spec_*.py` change reaches 62 files.
- tests/release always runs (:9-11).

## The full suite's time

**Runs of the default suite, one at a time [M].**

| Run | Load before | Wall | User CPU | Sys CPU | Max RSS | Result |
|---|---|---|---|---|---|---|
| #1 | 0.46 | 66.3 s | 1332 s | 322 s | 628 MiB | 4693 passed, 1 skipped, 1 xfailed |
| #2 | 1.63 | 63.5 s | 1310 s | 322 s | 627 MiB | 1 failed (test_features_generate.py:252) |
| #3 (with process accounting) | 2.31 | 69.1 s | 1359 s | 404 s | 627 MiB | 1 failed (the same test) |

- **How busy the workers are.** About 1630-1650 CPU-s over 63-66 s of wall time means **about 25 of the 32 cores busy on average**.
- **The tail [I].** Ideal packing would be 1620 test-seconds ÷ 32 ≈ 51 s, plus about 1.6 s of xdist start, so about 52 s. The measured time is 63-66 s, so **about 11-14 s goes to waiting on the slowest workers**. Single tests of 16-20 s set that tail: test_bound, test_docs_tutorial, and the live_logic group (27 s on one worker).
- **The review run.** Its median grew from 36 s (batches 75-99) to 47, 67, 80 and **84 s** (batches 250-264) [M, from timings.jsonl]. Over the same span the median done went from 18 s to 36 s.

**Slowest groups by file [M, run #2].** scenarios/test_batches.py 131.6 s (8.1%), scenarios/test_checking.py 101.9 s, scenarios/test_items.py 55.1 s, scripts/test_batch_brief.py 43.9 s, test_applying 42.8 s, test_drafting 42.5 s, test_batch_reviewed 36.8 s, test_batch_fix_loop 36.7 s, test_features_generate 36.5 s. As a family, test_batch* takes **278.6 s (17.2%)**.

- **Long tests.** The 327 tests of 1 s or more take 51% of all test-seconds. The 10 tests of 10 s or more take 141 s.

**Where the CPU goes, by process accounting [M, run #3, 1763 CPU-s].**

| Group | Runs | CPU s | Share |
|---|---|---|---|
| test code inside the 32 workers | 32 | ~386 | 22% |
| `work` subprocesses | 2089 | 349 | 20% |
| `spec` subprocesses | 867 | 169 | 10% |
| git | 78,664 | 170 | 10% |
| `features generate` | 295 | 99 | 6% |
| nested pytest runs | 52 | 52 | 3% |
| stub_gh.py | 645 | 32 | 2% |

- **Start-up cost of `work` [M, quiet].** A bare `work --help` takes 0.094 s of CPU, against 0.009 s for `python -c pass`. That makes ≈196 CPU-s (11%) of start-up including the bare interpreter, or **≈178 CPU-s, about 10% of the suite, of import cost above `python -c pass`** [I: measured start-up × measured count]. Spot-checked in the adversarial pass: 0.097 s against 0.007-0.009 s [M].

**The cost of starting pytest [M].**

- **With the default addopts.** One trivial test under the default addopts (`-n auto`) takes **1.6-1.8 s wall and ~20 CPU-s**. The same test takes 0.42 s and 0.41 CPU-s with `-n 0`, and 0.8 s with `-n 4`. On an empty selection, xdist start takes 5.4 s against 0.2 s with `-n 0`.
- **Collecting with an unreached list.** Collection with `$SHOPSYSTEM_UNREACHED` set takes **5.2-5.7 s, against 1.0-2.1 s without** (`-n 0`). The cause is `plugin/scripts/work_items.py:125-133`: `pytest_ignore_collect` calls `_unreached(config)` for every path, and `_unreached` rebuilds and `resolve()`s the whole set of about 350 paths each time. Every xdist worker pays this.
- **A test of the fix.** batch-264 t1's 51-test done was replayed with a scratch copy that builds the set once:

| Version | `-n auto` | `-n 0` |
|---|---|---|
| Original | 21.6 s (the recorded done took 21.7 s) | 25.2 s |
| Set built once | **8.2 s** | 17.7 s |

**Fixtures [M].** Setup takes 321 s over 863 tests.

- **Setup by file.** test_batch_brief 30.6 s over 15 setups. test_batch_reviewed 30.3/18. test_measure_batch 30.0/10, about 6 s each. test_batch_fix_loop 25.7/13. test_migrate_upgrade_codified 25.3/4, about 6.4 s each: `TheRepositoryAtTheFrozenCommit.setUpClass` (test_migrate_upgrade_codified.py:241-252) runs once per worker, and `--dist loadgroup` spreads the class's 5 tests over several workers, so it runs up to 5 times [I from the code; corrected: it is not rebuilt per test within a worker]. test_batch_review 24.1/13. test_batch_tasks 23.4/21.
- **batch_templates rebuilds per worker.** `tests/scripts/batch_templates.py:16` keeps `_built` per process, so every xdist worker builds each template itself.
  - Setups split cleanly in two: about 0.4 s for a copy of a template the worker already built, and 3-7 s for a build.
  - One template was built **about 11 times in one run**.
  - It also mutates `os.environ` while it builds (:83-88).
- **The live_logic fixture.** It takes 4.6 s quiet and 9.3 s under the full run.
- **The user's cache [M].** `~/.cache/shopsystem-bdd` holds 9.9 GB: pgf 4.9 GB, parse 4.5 GB, readiness 118 MB in 25,598 files. Only 7 test files set their own `XDG_CACHE_HOME`.
  - Every figure here is for a warm cache. test_features_generate.py:245-249 says its budget holds "with the parse cache warm".
  - Nothing prunes the cache [I].

**Margins of the timing tests (`-m timing -n 0`, load 2.4) [M].** The run took 19.2 s and gave **1 failed, 4 passed**.

| Test | Measured | Ceiling | Margin |
|---|---|---|---|
| test_revision_done.py:123, model logic on the live spec (CPU, best of 3) | **5.3 s** | 2 s | **fails by 2.7×**. It grew 4.2 → 4.8 → 5.3 s across b1040, b968 and today. |
| test_model_decisions.py:165 | 1.3 s | 2.5 s | 1.9× |
| the three conversation hooks | 0.03-0.06 s | 1.0 s | 16-33× |

**Margins of the budget tests [M, quiet].**

| Test | Measured | Budget | Margin |
|---|---|---|---|
| test_cpu_budget.py:20 | reference 0.333-0.387 s | band 0.175-1.05 s around QUIET 0.35 | wide |
| test_grammar4_guards.py:157 | 4.0 s alone; 11.0-11.6 s under the full run | 25 s | 7× quiet, 2.3× loaded |
| test_features_generate.py:242 (unmarked) | 4.75-4.77 s CPU, which is 13.7-14.1 references | 14.29 references (5 s quiet) | **1.5-4% headroom when quiet. It failed in 2 of 3 quiet full runs.** |

**Why the reference ratio under-corrects [M].** In a failing run, load inflated the reference 1.40× (0.35 → 0.49 s) but the command 1.54× (4.76 → 7.33 s). The reference ratio does not cancel load evenly.

## Failures that are not the change's own

**Run log, batch-76 to batch-264 [M].**

- **Overall.** There were 442 done runs (15 failed) and 315 review runs (48 failed).
- **Flaky signature.** Of the failed review runs, 21 were followed by a passing run on the same code with no fix commit in between.
- **Episodes not caused by the task.** There were **16 review episodes** in 189 batches: flaky, load-sensitive, or broken on the base.
  - They hold **25 of the 48 failed review runs**.
  - They cost **1320 s (22 min) of suite time** in failed runs and **at least 49 min of wall time** from the first failure to the pass.
  - Since batch-242, each one also sent a judging agent through `look at failure`. That cost is not measured [R/I].
- **Done failures not caused by the task.** There were 3 (batch-152 t2, 156 t1, 102 t3), about 2 min in all. The done gate had 0 failures over batches 225-264.

**Recurring causes.**

1. **The CPU budget of `features generate --check`** (test_features_generate.py:242-252). This is the worst recurrence.
   - **Episodes.** At least 7 episodes in 26 days [R/M]: b76, the 0.35.2 and 0.37.0 release plans, b436, batch-56, b574/batch-84 (4 failed runs), b956, b1183/b1184, and batch-264 (2 failed runs, 176 s, 8.3 min to pass).
   - **Every fix wore off.** A retry, then the ratio (b574), then a 23% speedup (b956) each bought days before the growing spec ate the margin.
   - **Agents loosened the budget twice.** Twice an agent raised the budget under load and a review sent it back: batch-56 (5 → 10 s), and batch-264 (0ec2a2ce5, 5 → 5.5 s, reverted in 781fb3dcd). Review-2 of batch-264 exists only because of that revert.
   - **The same head ran twice.** batch-264 ran the same head twice (13:54:33 for 84 s and 13:57:42 for 92 s, with no commit between). Under `batch_rerun.tests`, a 92 s second run means the kept failed ids passed alone and the whole suite was run again anyway [I from the code path].
2. **The copy of the shared batch template** (batch_templates.py:67-95, shutil.copytree of `outside/origin.git/objects`).
   - **Sightings.** 5 sightings, filed as 5 items: b537, b653, b717, b791, b1083. b1172 may be a sixth.
   - **Unresolved.** No fix has been made and the cause is unknown. `_built` (batch_templates.py:16) is per worker and a worker runs its tests one at a time, so another test's copy cannot change a worker's template at the same time (b717 and b791 name that race; the code rules it out). Something that outlives a test probably changes origin.git while it is copied [I]; while a template builds, the stand-in gh's variables point into the template (:83-88), so a process spawned then and left running writes there. Background git maintenance is already off [M].
   - **Not reproduced here.** It did not show in 5 full runs and 6 targeted runs of the 6 modules.
3. **test_check_scale** (b991, b1031, defect batches/215). It was fixed by b1046's relative bound and has not failed since batch-217 [M]. b1054 notes that the 16× bound may no longer catch the regression it guards against [R].
4. **Failures already on the base.** batch-186 (decision 0154, 4 failed runs) and batch-230 (decision 0173, 2 failed runs). b1118 is open, and nothing stops a recurrence.
5. **Unknown causes.** 6 of the 16 episodes (batches 111, 147, 197, 212, 233, and done 156) have no known cause.
   - Once a run passes, its failed ids are not kept: `rerun/` holds 135 `.heads` files and one failed-id file, `batch-230`, left over [M, ls].
   - timings.jsonl names no tests.
6. **Other open flaky items.** b1172 and b1173 (test_directives) have no cause found. b671 (a watch test under load) has not been seen again.

**Running tests at the same time inflates timings.** During this review a sibling process ran pytest and `features generate` in the same checkout. It doubled the measured CPU of the timing test (5.3 → 11.0 s). Gates that run at the same time as other agents' suites see that same inflation [M/I].

## Findings

1. **A done is barely cheaper than the whole suite (36 s against 39-84 s).** The cost is fixed overhead, not the tests selected.
   - `work_items.py:125-133` rebuilds the unreached set for every path pytest visits, which adds about 13 s to every done and every laid run.
   - `-n auto` pays about 5 s and 20 CPU-s of worker start even for a handful of tests.
2. **The live `features generate --check` budget is the leading cause of false review failures.**
   - It has 1.5-4% headroom when quiet and failed 2 of 3 quiet full runs today.
   - It carries no mark, and its reference ratio under-corrects for load.
3. **A failed test that passes alone still costs a whole-suite run and a judging agent.** The rerun-first path already runs the failed ids alone, but it does not stop when they pass.
4. **A resubmit after a fix-now round runs the whole suite again for a few changed files.** That happened 8 times in 15 batches, about 11 minutes [M counts, I redundancy].
5. **Timing tests run nowhere.** One fails today by 2.7×, and b968 and b1040 are two items for the same failure.
6. **The template copy race has 5 duplicate items and no fix.** Templates are also built again on every worker: about 11 builds of one template per run.
7. **The record of failures cannot diagnose flakiness.** No failed test id or error text is kept once a run passes.
8. **Live-repo work is repeated.**
   - `features generate --check` runs twice inside the suite (test_features_generate.py:242, test_decision_checks.py:27) and twice more in the brief: as a `[review] check`, and inside `spec decisions --check`, since a check decision names test_decision_checks.py::test_the_features_are_what_features_generate_writes.
   - Full `spec check` runs twice in the suite.
   - `spec decisions --check` reruns, serially, tests the review suite has just passed on the same head.
9. **The reach rule is both too wide and too narrow.**
   - Too wide: the prefix rule pulls whole families (batch_* 306 s), any conftest change pulls everything, and tests/release always runs.
   - Too narrow: a handler change does not reach its scenarios.
10. **Smaller issues.**
    - The `fixture` filter in addopts matches no test. It is left from decision 0043 (feature files tagged `@fixture`), which is superseded; no feature carries `@fixture`.
    - `batch-implementer.md:51` says done "runs the whole suite", and `batch.js:40` says advance "may run the whole test suite for minutes". Both are stale (plugin/docs/reference/commands.md:720-723 already says done runs the reached tests).
    - `work` imports cost about 11% of suite CPU.
    - test_migrate_upgrade_codified's `setUpClass` runs on every worker its tests land on (up to 5 times).
    - The 9.9 GB user cache is never pruned, and budget tests depend on it being warm.

## Recommendations, ranked

| # | Recommendation | Evidence | Expected saving | Item |
|---|---|---|---|---|
| 1 | Build the unreached set once per pytest session in `work_items.py` | Collection takes 5.2-5.7 s with the list, against 1.0-2.1 s without. A 51-test done took 21.6 s and took 8.2 s with the fix [M]. | About 13 s per done and per laid run, ≈50 s per batch, ≈13 min over 15 batches [I] | new |
| 2 | Take the live `features generate --check` budget out of the gating run (and fix its load correction) | 1.5-4% quiet headroom, 2 of 3 quiet runs failed, 7+ episodes, 2 budget raises refused [M/R] | Most of the false review failures: ~22 min suite time and a judging agent per episode historically | b1187, with b1189 for the speedup |
| 3 | When the kept failed ids pass alone, report it instead of rerunning the whole suite | batch-264's second run took 92 s on the same head [M/I] | One whole-suite run (~84 s) plus a judging agent per flaky failure | b1188 |
| 4 | Run small selections with `-n 0` or a few workers | xdist start 5.4 s vs 0.2 s; ~20 CPU-s vs 0.4 per start [M] | ~5 s per laid run, small done and acceptance run | new |
| 5 | A resubmit runs only what the commits since the last passing head reach | 8 of 25 whole-suite runs were resubmits [M] | ~11 min over 15 batches [I] | b1186 |
| 6 | One item for the template copy race, keeping its error text | b537, b653, b717, b791, b1083 [R] | 5 recorded episodes (~4 min each plus an agent) | b537 (merge b653, b717, b791, b1083; check b1172) |
| 7 | Build each batch template once per run, not once per worker | One template built ~11 times; builds take 3-7 s against 0.4 s for copies [M] | ~25-30 test-seconds of setup per run [I] | new |
| 8 | Keep each failed run's failed ids and first error lines | 6 of 16 episodes have no known cause [M] | Diagnosis of flaky tests becomes possible | new |
| 9 | Model logic on the live spec meets its timing ceiling again | 5.3 s vs 2 s, grew from 4.2 s [M] | A real check instead of dead weight | b968 (merge b1040) |
| 10 | Timing tests get a run outside the gate | `-m timing` runs nowhere [M] | Regressions surface instead of staying hidden | new |
| 11 | Failures already on the base are named apart | batch-186 and batch-230 [M/R] | 6 failed runs, ~2 rounds | b1118 |
| 12 | Drop the duplicate live-repo runs | Listed in finding 8 [M] | ~12-17 test-seconds per run, 5-6 s per brief [I] | new |
| 13 | Narrow the reach rule and make a handler change reach its scenarios | batch_reach.py:21, 66, 69, 82 [I]; the batch_* family takes 306 test-seconds | Smaller dones; catches handler breakage at done | b1186 |
| 14 | Remove the dead `fixture` filter | No test carries it [M] | Clarity | new |
| 15 | Correct the stale text about what done and advance run | batch-implementer.md:51, batch.js:40 | Agents expect the right run time | new |
| 16 | Cut `work`'s import time | (0.094 - 0.009) s × 2089 runs ≈ 178 CPU-s [I] | ~10% of suite CPU [I] | new |
| 17 | Split the 16-27 s single tests | test_bound, test_docs_tutorial, the live_logic group [M] | ~10 s of wall time in the parallel tail [I] | new (b469 covers test_bound.py's test_every_scenario_has_exactly_one_test, not the 20 s test_bound.py:37) |
| 18 | Build test_migrate_upgrade_codified's repository once per run (one xdist group for the class) | 6.4 s × 4 setups [M] | ~20 test-seconds [I] | new |
| 19 | Give budget tests a known cache state | 9.9 GB cache, never pruned [M]; budgets assume a warm cache [R] | Budgets hold the same on a fresh machine [I] | new |

## Adversarial check (corrections and spot-checks)

- **Corrected:** handler and world file count (306, not 309); `live_logic` tests in the default run (5 of 6); laid runs in batches 250-264 (14, batch-264's phase row is 0.0 s); the reach rule always reaches the item's own capabilities' scenario tests (batch_reach.py:35); `rerun/` keeps one failed-id file (batch-230); test_migrate_upgrade_codified's repeat is `setUpClass` per worker, not per test; b469 is a different test of test_bound.py; `work` import cost above a bare interpreter is ≈178 CPU-s (10%); the template copy cannot be raced by another test's copy within a worker; the brief runs `features generate --check` twice; the commands.md path is plugin/docs/reference/commands.md.
- **Spot-checked [M, load 1.5-1.7]:** `work --help` 0.097 s CPU against 0.007-0.009 s for `python -c pass` (claimed 0.094 / 0.009). Collection at `-n 0` with a laid run's unreached list (353 paths): 5.77-5.85 s for 107 tests, against 0.99-1.00 s for 4695 without it (claimed 5.2-5.7 / 1.0-2.1). `features generate --check` 4.79-4.86 s CPU (claimed 4.75-4.77; the headroom against 5 s is 3-4% or less). `spec logic --json` 5.33-5.35 s CPU (claimed 5.3). timings.jsonl counts for batches 250-264 (44 dones, 1586 s, median 35.6 s; 25 reviews, 2087 s, median 83.6 s, 2 failed) and batches 76-264 (442 dones, 15 failed; 315 reviews, 48 failed) match.

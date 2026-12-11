---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1265-run-5-batches-run-with-real-agents-on-i1426-and-i1263-after-0-68-0-submit-passed-after-a-conflict-settle-the-run-refused-at-conclude-on-the-findings-item-form
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1265 run 5: batches.run with real agents on i1426 and i1263 after 0.68.0: submit passed after a conflict settle, the run refused at conclude on the findings' item form

# i1265 run 5, program side: the compiled `batches.run` with real agents on i1263 and i1426, after release 0.68.0

## Outcome in short

The program built both tasks in parallel with real `claude -p` agents. Both tasks added the same new file,
`plugin/scripts/readiness_graphs.py`, so the first submit was refused with `conflicting kept change`. The settle loop
then went like this:
- A repair merged t1's branch into t2's.
- `work batch done` refused that merge as a `kept change touching a feature`, because it brought in t1's apply of
  `features/`.
- A second repair took the merge out again with `git reset --hard`.
- The next submit passed: git's rerere, which is on in the batch's merge, replayed the first repair's resolution of
  `readiness_graphs.py` from `.git/rr-cache`.

The whole-suite review passed (145.3 s, 1-minute load up to 29 on 32 CPUs). The brief was written, the draft pull
request was made on the gh stub (`pull/1000`), and the pr-reviewer ran. It found 2 `fix now` findings and 2
observations.

`work batch reviewed` then refused the findings file. The reviewer had written `- item: i1426 "work ready refuses …
in a…"` (the id followed by a shortened title). That is not an item id, so `parse_findings` refused it as "not an item
of the batch". The refusal has no declared reason, so `batches.run`'s graph has no transition for it, and the route
ended the run **refused** (`graph node outcome no graph transition takes`). This is W2.

The one re-entry the brief allows (run 5b) re-ran brief, review and conclude. A fresh pr-reviewer made the same
`- item:` slip, and the run ended refused the same way.

So there was no correction round and no `awaiting-merge`. batch-346 stays `in-review`, with both tasks done, review-1's
brief and findings in its workspace, and the stub's pull request 1000. Wall time: 831.6 s + 64.5 s. Agent cost:
$7.40.

## Setup (run 3/4's method)

**Base and repositories**
- Base: `main` at `e3c835ed3` exactly.
- Bare remote: `shopfloor/.shop/scratch/i1265-run5-remote.git`, given `main` by `git push <remote>
  e3c835ed3:refs/heads/main` from the main checkout, with its HEAD set to `refs/heads/main`.
- Clone: `shopfloor/.shop/scratch/i1265-run5`, with the main checkout's git identity. Its only `ready` items were
  i1263 and i1426.

**Environment**
- `GH_TOKEN` was unset and `SHOPSYSTEM_WORK_GH` was the harness's `gh_stub.py`.
- The agents were real (claude-opus-5-5). There was no `.venv`, so `python3` was the system interpreter.

**Harness:** `shopfloor/.shop/scratch/i1265-run5-harness/` is run 4's `start.py`, `compile.py`, `run.py`,
`gh_stub.py` and `summarize.py`, copied and pointed at the run 5 clone. Two scripts were added:
- `loadlog.py` samples the load average every 15 s;
- `bashcalls.py` lists an agent transcript's Bash calls.

The program and the shop were not changed.

**Batch:** `work batch start` (44.7 s) made batch-346:
- t1: i1263 (batches r377, drafting r140), branch `batch-346-i1263`.
- t2: i1426 (items r131, r132), branch `batch-346-i1426`.

**Compile** (`shop spec compile --target langgraph --operation batches.run --json`, straight from the clone):
- Returned in 0.9 s with `errors: []`. `program.py` is 605 lines.
- The notices are run 4's, among them `replied reason no member requirement has: reviews.conclude: refused: reply
  outside the findings form`.

**Test command:** the clone's default, the whole suite.

**Load average** (5-minute): 4.2 at the start. During the first submit it was 6.9-8.0 (1-minute 7.7-15.6); during
the second it was 5.1-13.4 (1-minute 3.4-29.1). The main session was idle, as the brief arranged.

## The run, node by node (run 5: `python3 run.py run5 batch-346`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.49 | route from `batches.run` | resume | 0.13 |
| 0.63 | `batches.resume` | done | 0.21 |
| 0.84 | route | build t1, build t2 | 0.12 |
| 0.96 | `work directives --hook` ×2 | done | 0.09, 0.09 |
| 1.05 | `implementers.build` t2 i1426 | done, commit `2b6294e2a` | 299.61 |
| 1.05 | `implementers.build` t1 i1263 | done, commits `9a6038077`, `6a9d03445` | 399.32 |
| 300.65 | route from t2's build | finish t2 | 0.14 |
| **300.80** | `batches.finish` t2 | done | 35.13 |
| 335.93 | route from t2's finish | (nothing: t1 not done) | 0.11 |
| 400.36 | route from t1's build | finish t1 | 0.13 |
| 400.50 | `batches.finish` t1 | done | 41.06 |
| 441.55 | route | submit | 0.10 |
| 441.65 | `batches.submit` | **refused: conflicting kept change** (i1426, `readiness_graphs.py`) | 22.32 |
| 463.97 | route | `implementers.repair` t2: merge `batch-346-i1263` into `batch-346-i1426` | 0.13 |
| 464.10 | `implementers.repair` t2 | done, merge commit `732381012` | 69.17 |
| 533.27 | route | finish t2 | 0.14 |
| 533.41 | `batches.finish` t2 | **refused: kept change touching a feature** (`732381012`) | 0.21 |
| 533.61 | route | `implementers.repair` t2 (refused finish 1) | 0.13 |
| 533.74 | `implementers.repair` t2 | done: `git reset --hard 2b6294e2a`, the merge taken out | 51.56 |
| 585.30 | route | finish t2 | 0.13 |
| 585.44 | `batches.finish` t2 | done | 30.71 |
| 616.15 | route | submit | 0.10 |
| 616.25 | `batches.submit` (whole suite) | **done**, draft PR `pull/1000` (stub) | 145.33 |
| 761.58 | route | brief | 0.10 |
| 761.68 | `batches.brief` | done | 10.00 |
| 771.67 | route | `reviews.review` | 0.09 |
| 771.77 | `reviews.review` (pr-reviewer) | done: 2 fix now, 2 observations | 59.47 |
| 831.24 | route | conclude | 0.13 |
| 831.37 | `reviews.conclude` (`work batch reviewed`) | **refused**: `- item: i1426 "…" is not an item of the batch` | 0.13 |
| 831.50 | route | **refused**: `graph node outcome no graph transition takes` (reviews.conclude, refused) | 0.11 |

Wall time was 831.6 s.

### Run 5b: the re-entry (`python3 run.py run5b batch-346`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.49 | route from `batches.run` | brief | 0.14 |
| 0.64 | `batches.brief` | done | 6.64 |
| 7.27 | route | `reviews.review` | 0.10 |
| 7.38 | `reviews.review` (pr-reviewer) | done: the same 2 fix now and 1 observation | 56.82 |
| 64.20 | route | conclude | 0.14 |
| 64.34 | `reviews.conclude` | **refused**: the same `- item: i1426 "…"` slip | 0.11 |
| 64.45 | route | **refused**: no transition | 0.08 |

Wall time was 64.5 s.

### Shop commands' time

| command | run 5 | run 5b |
|---|---|---|
| review (submit) | 2, 167.65 s (22.3 + 145.3) | - |
| done (finish) | 4, 107.11 s (35.1, 41.1, 0.2, 30.7) | - |
| brief | 1, 10.00 s | 1, 6.64 s |
| route | 15, 1.79 s | 4, 0.46 s |
| resume | 1, 0.21 s | - |
| directives | 2, 0.18 s | - |
| reviewed | 1, 0.13 s | 1, 0.11 s |
| **total** | **287.1 s** | **7.2 s** |

Outside the runs: `work batch start` took 44.7 s and the compile 0.9 s.

## Agents

| agent | node | wall (s) | cost | turns | input | cache-create | cache-read | output | denials |
|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t2 i1426 | 299.6 | $2.2671 | 84 | 108 | 111,483 | 4,140,946 | 27,333 | 0 |
| batch-implementer | build t1 i1263 | 399.3 | $3.0926 | 105 | 160 | 131,346 | 6,512,483 | 36,936 | 0 |
| batch-implementer | repair t2 (merge) | 69.2 | $0.3862 | 21 | 36 | 22,117 | 368,568 | 6,771 | 0 |
| batch-implementer | repair t2 (refused finish) | 51.6 | $0.2483 | 14 | 26 | 15,339 | 223,658 | 4,037 | 0 |
| pr-reviewer | review (run 5) | 59.5 | $0.7512 | 13 | 16 | 69,070 | 336,722 | 6,564 | 0 |
| pr-reviewer | review (run 5b) | 56.8 | $0.6541 | 13 | 14 | 59,594 | 272,946 | 6,137 | 0 |
| **total** | | 935.9 agent-s | **$7.3996** | 250 | 360 | 408,949 | 11,855,323 | 87,778 | **0** |

## The change (batch-346 against base `e3c835ed3`)

- **`batch-346`** (the submit's merge of both tasks): 20 files, +513 −19.
  - It holds `readiness_graphs.py` with both items' functions. That came from rerere's replay of repair 1's resolution:
    the file is identical to the one in `732381012`.
  - It has two code-map rows for that file. Repair 1 had folded them into one, but rerere replays only conflicted
    hunks, so the fold was lost.
- **`batch-346-i1263`** (t1): 16 files, +274 −17.
- **`batch-346-i1426`** (t2): 10 files, +239 −2. It is back at `2b6294e2a` after repair 2's reset.

**Review 1** (run 5), +513 −19 of the 1000 limit:
- **f1 Important fix now** (i1426): `tools check` fails at Head on ruff ISC004 in
  `tests/scenarios/readiness_handlers_graph.py:19`, an implicit string concatenation in a tuple.
- **f2 Minor fix now** (i1263): the code map has two rows for `scripts/readiness_graphs.py`, and the file holds two
  concerns.
- **Minor observation** (i1426): r131's check excludes a member's request of its own graph's operation, which the line
  does not.
- **Minor observation** (i1263): drafting r140 was already met by `backlog_graph.join`. The batch only declares it and
  tests it.

Run 5b's reviewer gave the same two fix-now findings and the first observation. Neither review was concluded, so 0
reviews were recorded.

## Did the 0.68.0 fixes and run-4 checks hold?

| fix | item | held? | evidence |
|---|---|---|---|
| V1: a failed test is run alone by the id pytest collects | i1421 | **not exercised; holds in source** | No whole-suite run failed: submit 1 was refused before tests ran, and submit 2 passed. A direct probe showed `batch_rerun.collected` dropping `@live_logic`, and `failed` returning the id without the group |
| V2: the look-at never submits | i1422 | **not exercised** | No breaking scenario, so no look-at. `PROMPT_LOOK` now says "never submit the batch" |
| V3: after a refused submit for a breaking scenario, the workspace is kept for the look-at | i1423 | **not exercised** | No breaking-scenario refusal |
| V4: `shop tools check` takes `--root` | i1424 | **held** | t1 ran `tools --root <t1 worktree> check --base batch-346` and t2 ran `tools check --root <t2 worktree> --base e2671aeb6`. No `python3 -c` workaround, no `cd` |
| i1425: test_check_scale asserts only what holds under load | i1425 | **held (one sample)** | The whole suite passed in submit 2 at a 1-minute load up to 29.1 |
| T1: no superstep wait | i1416 | **held** | t2's finish started at 300.80 s, 0.15 s after its build returned. t1's build ran on to 400.36 s |
| T3: the refusal names the failure | i1418 | **not exercised** | No failed test. The refusals that did come named their cause: the conflicting file, and the kept change touching a feature |
| T4: no denied commands | i1419 | **held** | 0 denials over 250 turns of 6 agents |

## Figures for the side-by-side (program, run 5 + 5b)

| | program (batch-346 in the clone) |
|---|---|
| Got to | Submit passed on the second try; PR made (stub); review 1 ran with 2 fix-now findings; conclude refused twice on the findings' `- item:` form; the run ended refused (no transition). Batch `in-review`, no correction round |
| Cost | $7.40 (builds $2.27 t2 + $3.09 t1; repairs $0.39 + $0.25; reviews $0.75 + $0.65) |
| Tokens (output / new input / cache-read) | 87,778 / 409,309 (360 input + 408,949 cache-create) / 11,855,323 |
| Wall | 831.6 s (run 5) + 64.5 s (5b) = **896.1 s (14 min 56 s)** |
| Opening | 44.7 s (`work batch start`) + 0.9 s compile |
| Building | 400.4 s (both builds in parallel: 299.6 s and 399.3 s) |
| Finishing | t2 35.1 s (from 300.8 s), t1 41.1 s (from 400.5 s), t2 again 0.2 s (refused) and 30.7 s |
| Submit / settle / review | submits 22.3 s (refused) + 145.3 s; settle 120.7 s of repairs over 2 rounds; brief 10.0 + 6.6 s; review 59.5 + 56.8 s |
| Test runs | 4 `work batch done`; 1 whole-suite review (passed; submit 1 refused before tests); plus the builders' and repairers' scoped runs |
| Reviews and findings | 2 reviewer runs, 0 concluded; 2 fix now + 2 observations (5b: 2 + 1) |
| Shop command time in the runs | 294.3 s (287.1 + 7.2) |
| Manual steps | 1 re-entry (5b), refused the same way |

## Defects

### W1: settling a conflict by merging the other task's branch is refused at finish as a kept change touching a feature, so the merge is undone and the resolution reaches the batch only through rerere, losing its non-conflicting edits

- **Path:** submit refused (`conflicting kept change`), then repair t2, then finish t2 refused, then repair t2, then
  finish, then submit, on batch-346.
- **Evidence:**
  - The settle prompt (`PROMPTS["merge"]`) told t2's repair to "merge batch-346-i1263 into batch-346-i1426". The
    agent did, in `732381012`, folding both versions of `readiness_graphs.py` and both code-map rows into one.
  - `work batch done batch-346 t2` then refused it: `kept change touching a feature: kept change:732381012`. The merge
    brought t1's `features/batches.feature` and `features/drafting.feature` with it.
  - Repair 2 (prompt: "Fix what the refusal names") ran `git reset --hard 2b6294e2a`, taking the merge out.
  - The next submit merged cleanly only because the batch merge runs with rerere on. `.git/rr-cache` held the
    resolution recorded when repair 1 committed its merge: `readiness_graphs.py` at `b711efe8f` is identical to
    `732381012`'s.
  - The code-map fold was not a conflicted hunk, so it was lost. That loss is review finding f2.
- **Source:**
  - `plugin/scripts/batch_kept.py` `refuse`, with `batch_commits.touching_feature` counting a merge of another
    in-batch task's branch as this task's kept change;
  - `plugin/scripts/langgraph_prompts.py` `PROMPTS["merge"]`;
  - `plugin/scripts/batch_route_review.py`'s settle of `conflicting kept change`;
  - `plugin/scripts/batch_merge.py` (`RERERE`).
- **Cost:** 2 repairs ($0.63, 120.7 s), 2 extra finishes and a refused submit (22.3 s), and one review finding (f2).
- **Proposed fix:** a line that `work batch done` does not count, as a task's kept changes touching a feature, the
  commits that came onto its branch through a merge of another in-batch task's branch, the settle of a conflicting
  kept change. Or a line that the batches service has a conflicting kept change settled in the batch's workspace,
  with the resolution kept for the submit, and never on a task's branch.

### W2: a findings `- item:` that carries a title after the id is refused with no declared reason, and `batches.run` has no transition for it, so the run ends at conclude

- **Path:** `reviews.conclude` after `reviews.review`, run 5 and run 5b. Two fresh pr-reviewers made the same slip.
- **Evidence:**
  - The findings had `- item: i1426 "work ready refuses an item whose line a driver acts on in a…"` and `- item:
    i1263 "A group's graph line naming an operation with no graph decl…"`. Their observations had a bare `- item:
    i1426`.
  - `work batch reviewed` refused with `…: - item: i1426 "…" is not an item of the batch`, with `names: []` and no
    reason.
  - The route then refused with `graph node outcome no graph transition takes` (`graph node:reviews.conclude`,
    `operation outcome:refused`). The compile had already noted that `reviews.conclude: refused: reply outside the
    findings form` has no member requirement.
  - `plugin/agents/pr-reviewer.md` does say "`- item:` is the item's id exactly".
- **Source:**
  - `plugin/scripts/batch_findings.py` `parse_findings`: the not-an-item refusal is raised outside `_form`, so it does
    not carry `OUTSIDE`. `_value` takes the whole line as the id.
  - `spec/capabilities` lines of `batches.run`'s graph: no transition for `reviews.conclude` refused.
- **Cost:** the run and its re-entry ended at conclude, so there was no correction round. One more review cost
  $0.65.
- **Proposed fix:**
  - A line that `work batch reviewed` reads `- item:` by its leading item id (the text after it, such as a quoted
    title, ignored), or refuses a value that is not an id as a reply outside the findings form.
  - A line in `batches.run`'s graph that a conclude refused as a reply outside the findings form sends the reviewer
    back once, naming the refusal, before the run ends refused.

### W3: `shop tools check --base` skips Python files not yet committed, so an implementer's check passes and the committed change fails

- **Path:** build t2, batch-346.
- **Evidence:**
  - t2 ran `shop tools check --root <t2 worktree> --base e2671aeb6` before committing. It answered `outcome: passed`.
  - The new `tests/scenarios/readiness_handlers_graph.py` was still untracked then (`git add` came after).
  - Run again on the committed branch, the same command answers `outcome: failed`, with ruff `ISC004` at line 19. The
    review brief's `tools check --base e3c835ed3` failed the same way, which is finding f1.
- **Source:** `plugin/scripts/tools_check.py`. The changed files are `git diff --name-status … <since>`, which leaves
  out untracked files.
- **Proposed fix:** a line that `tools check` with a base revision checks every Python file that differs from it in
  the working tree, files not yet tracked included.

### Observations (not defects of the program)

- **No gate before review runs `tools check`.** Neither `work batch done` nor `work batch review` runs it; only the
  brief does, so f1 reached the reviewer. With W3 fixed, the builder's own check would have caught it.
- **Repair 2's `git reset --hard`** took out the settlement its own task had made. Its prompt named only the refusal,
  not the conflict the merge had settled. That is part of W1's path.
- **Reviewer finding (i1263):** drafting r140 was already met before the batch, which only declares it and tests it.
- **No harness mistake.** 5b is the one re-entry the brief allows. A further re-entry would hit W2 again.

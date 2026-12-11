---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1265-run-7-batches-run-with-real-agents-on-b246-and-b183-after-0-70-0-both-built-the-run-refused-at-submit-because-the-look-at-s-uncommitted-workspace-edit-broke-the-rebuild-and-its-branch-fix-conflicts-with-the-gathered-changelog
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1265 run 7: batches.run with real agents on b246 and b183 after 0.70.0: both built, the run refused at submit because the look-at's uncommitted workspace edit broke the rebuild and its branch fix conflicts with the gathered changelog

# i1265 run 7, program side: the compiled `batches.run` with real agents on b183 and b246, after release 0.70.0

## Outcome in short

The program built both tasks in parallel with real `claude -p` agents. Both builds were done and both finishes passed.
The first whole-suite submit was refused as `breaking scenario`. It ran 2 failed, 5163 passed in 124 s; one of the two
failed tests passed when run alone. The test that broke was
`tests/scripts/test_retirement.py::test_no_kept_skill_or_agent_names_a_deleted_one`, a test of no item. t2's
changelog entry (`plugin/changelog.d/batch-351-t2.md`) gave its example with `work start`, a retired command. The test
reads only the gathered `CHANGELOG.md`, so it could see the entry only after the submit's gather, not at t2's finish.

The route sent an implementer to look at the failure (r376). As i1433 asks, the look-at committed its fix on t2's
branch (`92c03674d`, `work start` changed to `work ready` in the changelog entry). It also made the same one-word edit to
the workspace's `CHANGELOG.md`, left uncommitted, "only so I could run the test there". The second submit rebuilt
the specification over the kept workspace. `git status --porcelain` showed the unstaged edit but nothing was staged,
so `git commit -q` failed ("On branch batch-351 ..."). The submit was refused with git's message as its reason. The route
has no transition for that reason, so the program ended `refused` with `graph node outcome no graph transition takes`.

The one re-entry the brief allows (run 7b) went straight to submit. The refused submit had put the workspace back to
its kept head `4c4a751fb`, whose gather commit deletes `changelog.d/batch-351-t2.md`. Merging t2's branch again
brought the look-at's change to that same file, a modify/delete conflict. The submit was refused as `conflicting kept
change` (item b246, that file). The route has no next request for that reason from `batches.submit`, so 7b ended
`refused` in 14.9 s.

The run reached no review and no `awaiting-merge`. batch-351 stays `building`, with both tasks done. No pull request was
made: the gh stub saw only `auth status`, from `work batch start`. Wall time was 578.7 s + 14.9 s. Agent cost was $2.28.
Defects: Y1 (the look-at's uncommitted workspace edit breaks the rebuild commit), Y2 (a task-branch fix to a gathered
changelog entry conflicts with the kept workspace) and Y3 (a changelog entry's retired name is caught only by the
whole-suite review).

## Setup (run 6's method)

**Base and repositories**
- Base: `main` at `6aed31f51` exactly (`6aed31f5121240a3cdeda6116e932d45671b3341`).
- Bare remote: `shopfloor/.shop/scratch/i1265-run7-remote.git`, given `main` by `git push <remote>
  6aed31f51…:refs/heads/main` from the main checkout, with its HEAD set to `refs/heads/main`.
- Clone: `shopfloor/.shop/scratch/i1265-run7`, with the main checkout's git identity. Its only `ready` items were b183
  (a chore) and b246 (parsing r54 plus two model lines; it adds no operation).

**Environment**
- `GH_TOKEN` was unset and `SHOPSYSTEM_WORK_GH` was the harness's `gh_stub.py`.
- The agents were real (claude-opus-5-5). `python3` was the system interpreter (3.11.15).

**Harness:** `shopfloor/.shop/scratch/i1265-run7-harness/` holds run 6's `start.py`, `compile.py`, `run.py`,
`gh_stub.py`, `summarize.py`, `loadlog.py` and `bashcalls.py`. They were copied (copy only) and their clone paths
pointed at run 7. The program and the shop were not changed.

**Batch:** `work batch start` (46.9 s) made batch-351:
- t1: b183 (a chore: `spec_lf_core.py`, `code-map.md`), branch `batch-351-b183`.
- t2: b246 (parsing r54), branch `batch-351-b246`.

The batch brief names each task's lint command as `shop tools check --root <the task's worktree> --base
6aed31f5121240a3cdeda6116e932d45671b3341` (i1432).

**Compile** (`shop spec compile --target langgraph --operation batches.run --json`, straight from the clone):
- Returned in 1.0 s with `errors: []`. `program.py` is 612 lines (run 6: 605).
- Notices, the same as run 6's:
  - `reviews.review: failed` has no member requirement that handles it.
  - `batches.submit: refused: task not done` and `batches.submit: refused: batch with no base merge` have no replied
    reason.

**Test command:** the clone's default, the whole suite.

**Load average** (1-minute, the main session idle):
- Builds: 1.3 to 8.5.
- t2's finish (192-380 s): 8.5 falling to 1.5. For most of it the load was below 3.
- Submit 1 (whole suite, 153 s): 9.1, rising to 31.2 at 488 s, then 13.5 at its end. The 5-minute average peaked at
  12.4.
- Look-at and submit 2: 13.5 down to 8.8.

## The run, node by node (run 7: `python3 run.py run7 batch-351`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.45 | route from `batches.run` | resume | 0.10 |
| 0.55 | `batches.resume` | done | 0.18 |
| 0.73 | route | build t1, build t2 | 0.11 |
| 0.84 | `work directives --hook` ×2 | done | 0.09, 0.10 |
| 0.94 | `implementers.build` t1 b183 (chore) | done, commit `a3cb351f6` | 38.45 |
| 0.93 | `implementers.build` t2 b246 | done, commit `773874c91` | 191.29 |
| 39.39 | route from t1's build | finish t1 | 0.13 |
| **39.53** | `batches.finish` t1 | done | 20.12 |
| 59.65 | route from t1's finish | (nothing: t2 not done) | 0.10 |
| 192.23 | route from t2's build | finish t2 | 0.14 |
| 192.37 | `batches.finish` t2 | done | **187.53** |
| 379.89 | route | submit | 0.10 |
| 380.00 | `batches.submit` (whole suite: 2 failed, 5163 passed in 124 s; one succeeded alone) | **refused: breaking scenario** (`test_no_kept_skill_or_agent_names_a_deleted_one`: `CHANGELOG.md:58 names work start`) | 153.04 |
| 533.04 | route | `implementers.look at` (r376) | 0.56 |
| 533.60 | `implementers.look at` | done: fix committed on `batch-351-b246` as `92c03674d`; the same edit left uncommitted in the workspace's `CHANGELOG.md` | 30.90 |
| 564.51 | route | submit (r371) | 0.14 |
| 564.65 | `batches.submit` | **refused**: reason `git commit -q -m batch-351: the specification rebuilt … failed: On branch batch-351` | 13.97 |
| 578.62 | route | **refused: `graph node outcome no graph transition takes`** (`batches.submit`, refused, that reason) | 0.08 |

Wall time was 578.7 s.

### Run 7b: the re-entry (`python3 run.py run7b batch-351`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.50 | route from `batches.run` | resume | 0.14 |
| 0.64 | `batches.resume` | done | 0.12 |
| 0.76 | route | submit | 0.13 |
| 0.88 | `batches.submit` | **refused: conflicting kept change** (item b246, `shopfloor/plugin/changelog.d/batch-351-t2.md`) | 13.92 |
| 14.80 | route | **refused: `graph node refused with no next request`** (`batches.submit`, `conflicting kept change`) | 0.12 |

Wall time was 14.9 s.

### Shop commands' time

| command | run 7 | run 7b |
|---|---|---|
| review (submit) | 2, 167.01 s (153.04 + 13.97) | 1, 13.92 s |
| done (finish) | 2, 207.65 s (20.12, 187.53) | - |
| route | 9, 1.46 s | 3, 0.39 s |
| directives | 2, 0.19 s | - |
| resume | 1, 0.18 s | 1, 0.12 s |
| **total** | **376.5 s** | **14.4 s** |

Outside the runs, `work batch start` took 46.9 s and the compile 1.0 s.

## Agents

| agent | node | wall (s) | cost | turns | input | cache-create | cache-read | output | denials |
|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t1 b183 (chore) | 38.5 | $0.3456 | 17 | 24 | 27,217 | 253,938 | 3,847 | 0 |
| batch-implementer | build t2 b246 | 191.3 | $1.7087 | 63 | 84 | 102,776 | 2,821,655 | 16,090 | 0 |
| batch-implementer | look at (submit 1's failure) | 30.9 | $0.2304 | 13 | 20 | 17,069 | 199,899 | 2,690 | 0 |
| **total** | | 260.6 agent-s | **$2.2846** | 93 | 128 | 147,062 | 3,275,492 | 22,627 | **0** |

No pr-reviewer ran.

## The change (against base `6aed31f51`)

- **`batch-351`** (the workspace, at `4c4a751fb`): the spec rebuild, both tasks merged and the changelog gathered. 13
  files, +55 −10. It does not hold the look-at's fix: the submits that would have merged it were refused and put back.
- **`batch-351-b246`** (t2): 11 files, +53 −4 (with the look-at's `92c03674d`). It holds `spec_lf_option.py` (+6 −1),
  two scenario handler files, the lay's spec, feature, corpus, `constructs.md` and `cli.toml` requirement lines, and
  its changelog entry.
- **`batch-351-b183`** (t1): 2 files, +1 −6: `spec_lf_core.py` (the dead `State.bound` removed) and the `code-map.md`
  row.

There was no review and so no findings: the run never reached brief, review or conclude.

## Did the 0.70.0 fixes and the earlier checks hold?

| fix | item | held? | evidence |
|---|---|---|---|
| X2: each task's brief and implementer prompt name its check as `shop tools check --root <task worktree> --base <batch base>` | i1432 | **held (exercised by both builders, the chore's included)** | The brief's "Lint command" for t1 and t2 is `… tools check --root <the task's worktree> --base 6aed31f5…`. The build prompt says to run it "so it checks your own change, never the base checkout". t1, the chore builder, ran exactly that after its commit, and so did t2 (bashcalls). In run 6 the chore builder ran it in the base checkout with no `--root` |
| i1433: a look-at commits its fix on the task's branch, not only in the workspace | i1433 | **held, but the run still failed (Y1, Y2)** | The look-at prompt names the task's branch and how to find its worktree. The look-at committed `92c03674d` on `batch-351-b246` in t2's worktree, citing `Item: b246`. It also left the same edit uncommitted in the workspace, which broke the next submit's rebuild commit (Y1). On the re-entry, the branch fix conflicted with the kept workspace's gather commit (Y2) |
| X1 / i1431: an added operation's CLI table | i1431 | **not exercised** | b246 adds no operation (its `cli.toml` change is one requirement line under an existing `language.parse` table), and b183 is a chore |
| W1: a settling merge of another task's branch is not refused at finish | i1427 | **not exercised** | The tasks touched disjoint files, so no settle came up at finish. At submit, `conflicting kept change` came up (7b) with no route out of it (Y2) |
| W2: `- item: <id> "title"` read by its id; a reply outside the findings form is reviewed again once (r380) | i1428 | **not exercised** | No review ran |
| W3: `tools check --base` covers uncommitted files | i1429 | **not exercised as such** | t1 ran the check after committing. t2 ran it before `git add` with its changes uncommitted, and it found nothing. No lint error came up to tell either way |
| V1: a failed test is run alone by its collected id | i1421 | **held** | Submit 1's whole suite failed 2. `test_directives.py::test_a_session_that_starts_with_more_than_ten_live_directives_is_told_the_directive_review` "succeeded alone" and was not counted. The retirement test failed alone and was named |
| V2: the look-at never submits | i1422 | **held** | The look-at's Bash calls: `work batch resume` (its prompt tells it to, to print the task worktrees), two single-test pytest runs and one `git commit` on t2's branch. There was no `work batch review` |
| V3: after a refused breaking-scenario submit, the workspace is kept for the look-at | i1423 | **held** | The look-at ran the failed test in `.shop/worktrees/batch-351` on the merged change. It is that kept workspace that Y1 and Y2 then trip over |
| V4: `shop tools check` takes `--root` | i1424 | **held** | Both builders used `--root <their worktree>` |
| T1: no superstep wait | i1416 | **held** | t1's finish started at 39.53 s, 0.14 s after its build returned. t2's build ran on to 192.2 s |
| T3: the refusal names the failure | i1418 | **held** | Submit 1's refusal named the scenario and its failure text (`CHANGELOG.md:58 names work start`). The look-at's prompt carried both |
| T4: no denied commands | i1419 | **held** | 0 denials over 93 turns of 3 agents |

## Figures for the side-by-side (program, run 7 + 7b)

| | program (batch-351 in the clone) |
|---|---|
| Got to | Both tasks built and finished. Submit refused for a breaking scenario of no item (a retired name in t2's changelog entry). One look-at, whose fix was right and committed on t2's branch. The next submit failed on the look-at's uncommitted workspace edit, which no transition takes, and the re-entry was refused as a conflicting kept change, which no next request takes. Batch `building`, no PR, no review |
| Cost | $2.28 (builds $0.35 t1 + $1.71 t2; look-at $0.23) |
| Tokens (output / new input / cache-read) | 22,627 / 147,190 (128 input + 147,062 cache-create) / 3,275,492 |
| Wall | 578.7 s (run 7) + 14.9 s (7b) = **593.6 s (9 min 54 s)** |
| Opening | 46.9 s (`work batch start`) + 1.0 s compile |
| Building | 191.3 s (both builds in parallel: 38.5 s and 191.3 s) |
| Finishing | t1 20.1 s (from 39.5 s), t2 187.5 s (from 192.4 s) |
| Submit / look-at | submits 153.0 s (refused) + 14.0 s (refused, git) + 13.9 s (7b, refused, conflict); look-at 30.9 s |
| Review | none (0 s) |
| Test runs | 2 `work batch done`; 1 whole-suite review (2 failed, 5163 passed, one of them passing alone); the failed tests run alone; plus the builders' and the look-at's scoped runs |
| Reviews and findings | 0 reviews, 0 findings |
| Shop command time in the runs | 390.9 s (376.5 + 14.4) |
| Manual steps | 1 re-entry (7b), refused differently |

Against run 6 (646.3 s, $2.48, same stage reached), run 7 was 52.7 s faster and $0.20 cheaper. Like run 6, it ended at
the submit after one look-at.

**Parity with the usual workflow: not reached.** The run did not get to `awaiting-merge` and no review was concluded.
The usual workflow's driver would have resubmitted after the look-at with its fix in place. Neither the look-at's
uncommitted workspace edit nor the changelog modify/delete conflict has a path in the program.

## Defects

### Y1: a look-at's uncommitted edit in the kept workspace makes the next submit's spec-rebuild commit fail, and the route has no transition for that refusal

- **Path:** submit 1 (refused: breaking scenario), then look at, then submit 2 (refused with git's message), then
  route (refused: no graph transition takes it).
- **Evidence:**
  - The look-at's reply: "I made the same one-word change in the workspace's `CHANGELOG.md` only so I could run the
    test there; the next submit rebuilds the workspace from the task branches anyway." It did not commit that edit.
  - The next submit failed with `work: git commit -q -m batch-351: the specification rebuilt from its base with … Item:
    b246 failed: On branch batch-351`. That is git's "Changes not staged for commit" output. The reflog shows no
    rebuild commit after `4c4a751fb`, then `reset: moving to 4c4a751fb` (the put-back).
  - The route answered `graph node outcome no graph transition takes` (`batches.submit`, `refused`, that reason). The
    program ended `refused` with no `ends`.
- **Source:**
  - `plugin/scripts/batch_rebuild.py` `rebuild`. It commits when `git status --porcelain` is non-empty, but `git
    commit` takes only what `taken` and `built_on` staged. An unstaged change in the kept workspace makes the status
    non-empty with nothing staged.
  - `plugin/scripts/batch_review.py` `_review`. It rebuilds over the workspace kept for the look-at (r376) without
    putting back or refusing on that workspace's uncommitted changes.
  - The look-at prompt (`plugin/scripts/langgraph_prompts.py`, i1433) says the workspace is one "which the next submit
    rebuilds from the tasks' branches". It does not: the rebuild and the merges run over the kept workspace's head.
  - The route (`batch_route_review.py`) has no transition for a submit refused for a reason other than its
    named ones.
- **Cost:** the run itself (no review, no `awaiting-merge`), plus 14.0 s.
- **Proposed fix (requirement terms), any of:**
  - A line that a submit after a look-at starts from the kept workspace's last commit, with any uncommitted change
    there discarded, so only what a branch holds is submitted.
  - A line that the look-at leaves the batch's workspace with no uncommitted change when it replies done.
  - A line that a submit refused for a reason no route requirement names ends the run `failed`, naming the reason, not
    with a missing transition.

### Y2: after a refused submit, the kept workspace's gather commit has deleted the task's changelog entry, so a look-at's fix of that entry on the task's branch is a conflicting kept change at the next submit, which no route requirement takes

- **Path:** run 7b: resume, then submit (refused: conflicting kept change, b246,
  `plugin/changelog.d/batch-351-t2.md`), then route (refused: `graph node refused with no next request`).
- **Evidence:**
  - The workspace's kept head `4c4a751fb` ("the changelog entries of its tasks written into the changelog") deletes
    `plugin/changelog.d/batch-351-t2.md` and writes the entry into `CHANGELOG.md`.
  - t2's branch, after the look-at, changes that same file (`92c03674d`). Merging the branch into the kept workspace is
    a modify/delete conflict on it.
  - The route from `batches.submit` with `conflicting kept change` gives no next request. At finish the same reason
    leads to `fix task` (W1).
- **Source:**
  - `plugin/scripts/batch_review.py` `_kept_for_look` and `_review`. The workspace is kept at the head the refused
    submit tested, which includes `batch_changelog.gather`'s deletion of the entries. The next submit merges the task
    branches onto it again.
  - `plugin/scripts/batch_changelog.py` `gather` deletes the entries the branches still hold.
  - i1433 moved the look-at's fix to the task's branch without making the kept workspace take a branch change to a
    file the workspace has gathered.
  - The route has no requirement for `batches.submit: refused: conflicting kept change`.
- **Cost:** the re-entry (14.9 s), and the run's parity.
- **Proposed fix (requirement terms), any of:**
  - A line that a submit after a look-at rebuilds the batch's workspace from its base, merging each task's branch
    anew, so a fix committed on a task's branch is taken whatever the kept workspace gathered.
  - A line that the kept workspace keeps the head before the changelog gather, so a task's changelog entry stays a
    file the next merge can change.
  - A line that a submit refused as `conflicting kept change` routes to `fix task` of the item it names, as a finish
    refused for that reason does.

### Y3: a task's changelog entry that names a retired command passes its finish and is caught only by the whole-suite review

- **Path:** build t2, then finish t2 (done), then submit 1 (refused: breaking scenario of no item).
- **Evidence:**
  - t2's `changelog.d/batch-351-t2.md` gave its example as a line that "runs `work start` with the `--json` and
    `--json` options". `work start` is a retired command name.
  - `tests/scripts/test_retirement.py` `texts()` reads skills, agents, the manifest folder and `CHANGELOG.md` less its
    history. It does not read `changelog.d/`. A task's entry is in `CHANGELOG.md` only after the submit's gather.
  - t2's finish (`work batch done`, 187.5 s) passed. The test failed only in the whole suite at submit (153 s), and
    then needed a look-at.
- **Source:** `tests/scripts/test_retirement.py` (`texts`), and the batch's changelog design: entries are kept in
  `plugin/changelog.d/` until the submit gathers them (b1185).
- **Cost:** a whole-suite review (153 s), a look-at ($0.23, 30.9 s), and through Y1 and Y2 the run itself.
- **Proposed fix (requirement terms):** a line that the check of retired names covers each changelog entry not yet
  gathered (`plugin/changelog.d/*.md`) as it covers `CHANGELOG.md`'s unreleased section, so a task's finish refuses
  an entry that names a retired command.

### Observations (not defects of the program)

- **t2's finish took 187.5 s** (t1's took 20.1 s; run 6's slow finish took 199.7 s). The load was mostly below 3, so
  the time is the reach of b246's change (parsing, the corpus and the scenario handlers), not contention. That
  reached test set still could not include the retirement test's sight of the entry (Y3).
- **The look-at was right and cheap** ($0.23, 30.9 s). It found the cause, fixed it where i1433 says and committed
  it. It failed only because of the kept workspace (Y1, Y2).
- **The look-at ran `shop work batch resume batch-351`**, as its prompt tells it to, to print the task worktrees. It
  changed nothing in the batch, but a read-only way to name the worktrees would suit a step that must not change the
  batch.
- **The flaky directive test** (`test_a_session_that_starts_with_more_than_ten_live_directives_is_told_the_directive_review`)
  failed in the whole suite under load (1-minute load about 30) and passed alone. V1 kept it from counting.
- **No harness mistake.** 7b is the one re-entry the brief allows. The clone's batch was not merged and no real PR was
  made.

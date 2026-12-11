---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1265-run-4-batches-run-with-real-agents-on-i1362-and-i1276-after-0-67-0-both-built-the-run-refused-at-submit-because-the-review-never-runs-a-failed-live-logic-test-alone
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1265 run 4: batches.run with real agents on i1362 and i1276 after 0.67.0: both built, the run refused at submit because the review never runs a failed live_logic test alone

# i1265 run 4, program side: the compiled `batches.run` with real agents on i1276 and i1362, after release 0.67.0

## Outcome in short

The program built both tasks in parallel with real `claude -p` agents and finished both. Under T1's fix, each task's
finish started as soon as its own build returned. The submit was then refused with `breaking scenario` on
`tests/scripts/test_check_scale.py::test_a_four_times_scaled_spec_grounds_near_linear_and_in_time@live_logic`, the
same load-sensitive test as in run 3. The 5-minute load average was 36-44 on 32 CPUs, with the main session's batch
running beside this one.

T2's new path ran: the route sent `implementers.look at` (r374). The look-at agent:
- found the test passes alone on main, on both task branches and on their merge (15-16 s of CPU time, ratio 13.5-14.2
  of 16);
- ran `work batch review` itself twice, and both were refused on the same test;
- replied `failed` with a reason (the test's own margin, which no item of the batch owns).

r372 ended the run **refused**. The single re-entry the brief allows (run 4b) went straight to submit. That submit
was refused again, and because the batch was now refused four times in a row, r373 ended the run refused with no
look.

So there was no review, no pull request (the gh stub saw only `auth status`) and no merge. batch-343 stays
`building` with t1 and t2 `done`.

The root cause of both refusals is a new defect, **V1**. The review's run alone of a failed test passes pytest the id
as the xdist run printed it, `<id>@live_logic`. pytest cannot collect that id (exit 4, `ERROR: not found`), so:
- the test never runs alone;
- the rescue of a test that "succeeds alone" (b1188, reviews r23) can never apply to a `live_logic` test;
- the refusal names no failure (T3's fix is bypassed);
- the look-at is sent `failure: []`.

This also corrects run 3's record. Its "failed again when the review ran it alone" was this same not-found run, not a
second failure of the test.

Wall time: 1439.5 s (run 4) plus 261.5 s (4b). Agent cost: $3.46.

## Setup (run 3's method)

**Base and repositories**
- Base: `main` at `fd0e3868b` exactly.
- Bare remote: `shopfloor/.shop/scratch/i1265-run4-remote.git`, given `main` by `git push <remote> fd0e3868b:refs/heads/main`
  from the main checkout, with its HEAD set to `refs/heads/main`.
- Clone: `shopfloor/.shop/scratch/i1265-run4`, with the main checkout's git identity.

**Environment**
- `GH_TOKEN` was unset and `SHOPSYSTEM_WORK_GH` was the harness's `gh_stub.py`. No scripted `claude` was on `PATH`;
  the agents were real (claude-opus-5-5).
- The clone holds no `.venv`, and neither does the main checkout. So `agent_env`'s "venv first on PATH" (T4) had no
  venv to put first, and `python3` was the system interpreter.

**Harness:** `shopfloor/.shop/scratch/i1265-run4-harness/` is run 3's harness copied, with its run 3 outputs taken
out. `start.py` and `compile.py` point at the run 4 clone; `run.py`, `gh_stub.py` and `summarize.py` are unchanged.

**Batch:** `work batch start` (39.3 s, not part of the run) made batch-343 in the clone:
- t1: i1276 (graphs r77, r78), branch `batch-343-i1276`.
- t2: i1362 (batches r375), branch `batch-343-i1362`.

**Compile** (`shop spec compile --target langgraph --operation batches.run --json`, straight from the clone):
- Returned in 0.9 s with `errors: []`. `program.py` is 607 lines.
- Notices, the same as run 3's:
  - `operation outcome no member requirement handles: reviews.review: failed`
  - `replied reason no member requirement has: reviews.conclude: refused: reply outside the findings form,
    batches.submit: refused: task not done, batches.submit: refused: batch with no base merge`

**Test command:** the clone's default, the whole suite (`-n auto --dist loadgroup`).

**Load average:** 1.8 at the start, 36-44 during the submits, 32.6 after 4b.

## The run, node by node (run 4: `python3 run.py run4 batch-343`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.36 | route from `batches.run` | resume | 0.11 |
| 0.47 | `batches.resume` | done | 0.17 |
| 0.65 | route | build t1, build t2 | 0.14 |
| 0.79 | `work directives --hook` ×2 | done | 0.13, 0.15 |
| 0.92 | `implementers.build` t1 i1276 | done, 1 commit `e0d3fa3c0` | 217.39 |
| 0.94 | `implementers.build` t2 i1362 | done, 1 commit `153e75260` | 247.14 |
| 218.31 | route from t1's build | finish t1 | 0.11 |
| **218.42** | `batches.finish` t1 (`work batch done batch-343 t1`) | done | 54.37 |
| 248.08 | route from t2's build | finish t2 | 0.22 |
| 248.30 | `batches.finish` t2 | done | 215.47 |
| 272.79 | route from t1's finish | (nothing: t2 not done) | 0.36 |
| 463.77 | route from t2's finish | submit | 0.12 |
| 463.88 | `batches.submit` (`work batch review batch-343`) | **refused: breaking scenario** (test_check_scale; names only `scenario:`, no `failure:`) | 262.69 |
| 726.58 | route from submit | `implementers.look at` (r374), `failure: []` | 0.58 |
| 727.16 | `implementers.look at` (batch-implementer) | **failed** (the test's margin; ran `work batch review` twice itself) | 712.22 |
| 1439.37 | route from look at | **ends refused** (r372), naming the scenario | 0.12 |

**T1 held.** t1's finish started at 218.42 s, 0.1 s after its own build returned. t2's build was still running then,
up to 248.08 s. In run 3, t2's finish waited 178.6 s for t1's build.

The source is `chained` in the compiled program (`langgraph_runtime`): each task's next node runs in a thread of its
own, inside the same LangGraph node run.

### Run 4b: the re-entry (`python3 run.py run4b batch-343`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.36 | route | resume | 0.11 |
| 0.47 | `batches.resume` | done | 0.10 |
| 0.58 | route | submit (both tasks done) | 0.10 |
| 0.68 | `batches.submit` | **refused: breaking scenario**, the same test | 260.31 |
| 260.99 | route | **ends refused** (r373: refused at least twice in a row; no look) | 0.55 |

### Shop commands' time

| command | run 4 | run 4b |
|---|---|---|
| review | 1, 262.69 s | 1, 260.31 s |
| done | 2, 269.84 s (54.4 + 215.5, overlapping) | - |
| route | 8, 1.76 s | 3, 0.76 s |
| directives | 2, 0.28 s | - |
| resume | 1, 0.17 s | 1, 0.10 s |
| **total** | **534.7 s** | **261.2 s** |

In addition, the look-at agent ran `work batch review` twice inside its own node run, at about 250 s and 265 s
(transcript timestamps 00:08:02-00:12:12 and 00:13:28-00:17:50).

Outside the runs: `work batch start` 39.3 s, compile 0.9 s.

## Agents

| agent | node | wall (s) | cost | turns | input | cache-create | cache-read | output | denials |
|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t1 i1276 | 217.4 | $1.5595 | 64 | 82 | 82,646 | 2,596,729 | 18,935 | 0 |
| batch-implementer | build t2 i1362 | 247.1 | $1.4484 | 56 | 86 | 73,230 | 2,303,893 | 20,074 | 0 |
| batch-implementer | look at (test_check_scale) | 712.2 | $0.4540 | 32 | 46 | 24,475 | 474,184 | 8,160 | 0 |
| **total** | | 1176.8 agent-s | **$3.4620** | 152 | 214 | 180,351 | 5,374,806 | 47,169 | **0** |

Run 4b ran no agent ($0).

The look-at spent 639 s of its 712 s in tools. Its tool calls:
- ran the test alone 5 times, by file path: on t2's branch, on t1's branch, at the base, on the merge of both, and
  one run that collected nothing after it had removed the worktree;
- added the batch's workspace with `git worktree add --detach`, merged both task branches into it, then ran
  `worktree remove --force` on it;
- ran `work batch review` twice;
- wrote a scratch ratio script to `/tmp/b343_scale_ratio.py` and ran it.

## The change (task branches against base `fd0e3868b`)

The batch branch `batch-343` is at the base: the refused review put it back.

**`batch-343-i1276`** (t1), 9 files, +141 −8:
- The lay's lines commit `c748f810c`: `features/graphs.feature` +39, `grammar/corpus/spec/graphs.md` +50,
  `spec/capabilities/graphs.md` +6, `spec/adapters/cli.toml` +2.
- t1's commit `e0d3fa3c0`:
  - `plugin/scripts/spec_graph.py` +15 −1;
  - `plugin/scripts/spec_graph_render.py` +26 −3;
  - `tests/scenarios/graphs_handlers.py` ±8;
  - `graphs_handlers_wrapped.py` +2;
  - its changelog fragment.
- The agent reports that r77 and r78 were red first on their Then lines (no exit node for `returned`, and the Mermaid
  render's `KeyError`) and then passed.

**`batch-343-i1362`** (t2), 14 files, +196 −17:
- The lay's lines commit `f6d79faed`.
- t2's commit `153e75260`:
  - `plugin/scripts/batch_commits.py` +34;
  - `plugin/scripts/batch_tasks.py` ±17;
  - a new `tests/scenarios/batches_handlers_joining.py` +100;
  - `features/batches.feature` +19;
  - `grammar/corpus/spec/batches.md` +22;
  - a code-map row;
  - corpus, module and vocabulary edits;
  - its changelog fragment.

**Review:** none ran (0 reviews, 0 findings).

## Did the 0.67.0 fixes hold?

| fix | item | held? | evidence |
|---|---|---|---|
| T1: a task's next node starts as soon as its own returns | i1416 | **held** | t1's finish started at 218.42 s, while t2's build ran to 248.08 s |
| T2: a submit refused for a breaking scenario of no item has an implementer look at it, then submits again | i1417 | **held as routed; did not get the batch through** | The route sent `implementers.look at` (r374). The look replied `failed`, so r372 ended the run, and r371's re-submit was never reached. The look also submitted the batch itself twice (V2) and worked in a workspace that did not exist (V3) |
| T3: the refusal names the failure | i1418 | **did not hold in this run** | The refusal names only `scenario:…`, and the look was sent `failure: []`. The code (`batch_rerun.breaking_alone`, `named`) is there, but the alone run never ran the test (V1), so it found no failure to name |
| T4: the implementer's prompt names its allowed commands; the venv first on PATH | i1419 | **held** (prompt part) | 0 denials over 152 turns of 3 agents, against 6 in run 3's 85 turns. The venv part was not exercised: no `.venv` in the clone. One gap remains (V4) |
| U1: the route finishes a model-only task with no build | i1420 | **not exercised** | Both items hold requirements, so both were built. r370 (`batch_route_build.finish_unbuildable`) is in the source |

## Figures for the side-by-side (program, run 4 + 4b)

| | program (batch-343 in the clone) |
|---|---|
| Got to | Submit refused twice; the look-at failed; the run ended refused (r372, then r373 in 4b). No review, no PR, batch `building` with both tasks done |
| Cost | $3.46 (builds $1.56 t1 i1276 + $1.45 t2 i1362; look-at $0.45) |
| Tokens (output / new input / cache-read) | 47,169 / 180,565 (214 input + 180,351 cache-create) / 5,374,806 |
| Wall | 1439.5 s (run 4) + 261.5 s (4b) = **1701.0 s (28 min 21 s)** |
| Opening | 39.3 s (`work batch start`) + 0.9 s compile |
| Building | 248.1 s (both builds in parallel: 217.4 s and 247.1 s) |
| Finishing | t1 54.4 s (from 218.4 s), t2 215.5 s (from 248.3 s); submit at 463.9 s |
| Submit / look / review | submits 262.7 s + 260.3 s; look-at 712.2 s (which held 2 more whole-suite reviews); review time 0, none ran |
| Test runs | 2 `work batch done`, 4 whole-suite reviews (2 by the program, 2 by the look-at agent) each with a run alone that collected nothing, 5 runs alone of the test by the look-at, plus the builders' scoped runs |
| Reviews and findings | 0 / 0 |
| Shop command time in the runs | 795.9 s (534.7 + 261.2), plus about 515 s of reviews run inside the look-at |
| Manual steps | 1 re-entry (4b), refused again |

## Defects

### V1: a review's run alone of a failed test uses the id with xdist's group suffix, which pytest cannot collect, so no test is ever run alone and no failure is named

- **Path:** submit, batch-343, in run 4 and 4b (and run 3's batch-340, read again).
- **Evidence:**
  - The whole run's short summary reads `FAILED tests/scripts/test_check_scale.py::test_…_in_time@live_logic`.
    `pytest.ini` runs `--dist loadgroup`, and `conftest.py` puts every `live_logic` test in the xdist group
    `live_logic`, so the id carries `@live_logic`.
  - `python3 -m pytest --collect-only "tests/scripts/test_check_scale.py::test_…_in_time@live_logic"` exits 4 with
    `ERROR: not found`. Its output has no `FAILED` or `ERROR <id>` line: `SUMMARY` needs `ERROR ` with a space.
  - So `tried_alone` returns the not-found run as `again`, `breaking_alone` finds no failed test in it and returns no
    names, and `_tested` falls back to `scenario:<id>` from `batch_broken.failed`, with no `failure:`.
  - Run by its file path, the same test passed alone 4 times during the look (15.3-16.3 s CPU, 18-20 s wall).
- **Source:**
  - `plugin/scripts/batch_rerun.py`: `failed` (the `SUMMARY` regex keeps the `@group` suffix), `tried_alone` and
    `breaking_alone`;
  - `plugin/scripts/batch_tasks.py` `tests_pass`;
  - `plugin/scripts/batch_review.py` `_tested`.
- **Cost:**
  - Every whole-suite failure of a `live_logic` test refuses the submit where it should pass as "succeeded alone".
    Here that cost two refused submits (523 s), a look ($0.45, 712 s) and the run itself.
  - The refusal never names the failure (T3), and the look is sent `failure: []`.
  - The same not-found run alone also explains run 3's batch-340.
- **Proposed fix:**
  - A line that, when the whole run fails naming a test, the batches service runs the test alone by the id the test
    runner collects it by (without the group its distributed run adds to the name).
  - A line that a run alone that runs none of the failed tests is not counted as their failing alone; the refusal
    says the tests were not run alone, and names each failure from the whole run.

### V2: the look-at agent submits the batch itself, running the whole suite twice, and its refused submits count toward r373

- **Path:** `implementers.look at`, batch-343.
- **Evidence:**
  - The look's prompt says to settle the step "as the building-a-batch skill (steps 5-7 …) says", and the skill's
    loop re-submits.
  - The agent ran `python3 …/shop work batch review batch-343` twice (about 250 s and 265 s of its 712 s), though the
    same prompt says "never the whole suite".
  - Both refusals were kept as refused submits in a row. So the re-entry (4b) went straight to r373's end with no
    look, after one more 260 s submit.
- **Source:** `plugin/scripts/langgraph_prompts.py` `PROMPTS["look at"]`, which points at the skill's steps and does
  not forbid `work batch review` as `PROMPTS["settle"]` does. Agents' grants allow any `python3` command.
- **Proposed fix:** a line that the implementer looking at a failure never submits the batch. It replies done once it
  has changed the batch's branches, or failed with its reason, and the driver alone submits again (r371). The look's
  prompt says so.

### V3: r374 names the batch's workspace for the look, but the refused submit has already removed it

- **Path:** submit refused, then look at, batch-343.
- **Evidence:**
  - The look request's `workspace` is `.shop/worktrees/batch-343/shopfloor`. `git worktree list` at the look's start
    held only the two task worktrees.
  - The agent ran `git worktree add --detach …/batch-343 batch-343` (at the base, `fd0e3868b`) and octopus-merged
    both task branches into it by hand. Later it ran `git worktree remove --force` on it.
- **Source:**
  - `plugin/scripts/batch_route_review.py` `look_at_breaking` names `batch_git.tree_path(...)`;
  - `plugin/scripts/batch_review.py` `_review`'s `except` runs `remove_tree` on a tree the review made, and puts the
    batch branch back to its base.
- **Proposed fix:** a line that the look at a breaking scenario is given a workspace that holds the batch's merged
  change as the refused submit tested it. Either the refused submit keeps its workspace for the look, or the driver
  makes it before the look, and the look never adds or removes worktrees.

### V4: the grants forbid `cd`, but `shop tools check` takes its context only from the current folder

- **Path:** build t2, batch-343.
- **Evidence:** t2's reply: "I ran them through `python3 -c` rather than `shop tools check`, because that command
  takes its context from the current folder and I can't `cd` into the worktree." `shop tools check --help` offers no
  root option.
- **Source:** `plugin/scripts/tools_check.py` (its parser); the grants in `spec/adapters/graph.toml` and
  `PROMPT_TOOLS` in `langgraph_prompts.py`.
- **Proposed fix:** a line that every `shop` command an implementer's step names takes the context's root as an
  option. Or a line that the agent node's prompt names the worktree's `shop` invocation that needs no `cd`.

### Observations (not defects of the program)

- **T5 (run 3) still stands.** test_check_scale's CPU-time ratio fails under load: 13.5-14.2 of 16 when quiet. V1
  turns that flake into a refusal every time; with V1 fixed, the run alone would have passed the review.
- **t2's finish took 215.5 s.** Its change touches `batch_tasks.py`, which most of the suite reaches, under a load
  of over 36. It overlapped t1's finish.
- **No harness mistake.** The re-entry 4b is the one the brief allows. No further re-entry was made: while V1
  stands, a whole-suite flake of a `live_logic` test refuses every submit.

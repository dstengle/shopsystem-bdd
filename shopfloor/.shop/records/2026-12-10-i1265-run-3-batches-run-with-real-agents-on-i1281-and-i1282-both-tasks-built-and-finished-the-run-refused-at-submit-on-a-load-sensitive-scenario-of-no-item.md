---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-i1265-run-3-batches-run-with-real-agents-on-i1281-and-i1282-both-tasks-built-and-finished-the-run-refused-at-submit-on-a-load-sensitive-scenario-of-no-item
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# i1265 run 3: batches.run with real agents on i1281 and i1282: both tasks built and finished, the run refused at submit on a load-sensitive scenario of no item

# i1265 run 3, program side: the compiled `batches.run` program with real agents on i1281 and i1282

## Outcome in short

The program built both tasks in parallel with real `claude -p` agents and finished both. It then ended **refused** at
`batches.submit`, by r345's design:

- `work batch review` was refused with `breaking scenario`, naming
  `scenario:tests/scripts/test_check_scale.py::test_a_four_times_scaled_spec_grounds_near_linear_and_in_time@live_logic`.
- That scenario belongs to no item of the batch, so the route ended the run refused and named it (r345).
- The test failed in the whole-suite run and again when the review ran it alone. The machine was loaded at the time:
  the load average was 27.46 over 5 minutes on 32 CPUs, with the main session's batch running beside this one.
- Run again alone afterwards, in the clone's `main` and in t1's worktree, it passed both times (17.8 s and 18.7 s). It
  is a load-sensitive CPU-time ratio test, not a break caused by the batch's change.

So no review ran and no pull request was made (the gh stub saw only `auth status`). The batch stays `building` with
t1 and t2 `done`. There was no retry, because this was not a harness mistake. Re-entering the same batch would carry
it on to submit, and the harness command for that is below.

Wall time was 528.9 s and agent cost $1.99.

## Setup

**Base and repositories**
- Base: `main` at `7fa18a1120a78d77760c96228f0c1aae0d993855` (Release 0.66.0, with `spec/adapters/graph.toml` checked
  in). It was taken before the main session started its own batch on the same items.
- Bare remote: `shopfloor/.shop/scratch/i1265-run3-remote.git`, given `main` by `git push <remote> 7fa18a112:refs/heads/main`
  from the main checkout. That push changed nothing in the main checkout.
- Clone: `shopfloor/.shop/scratch/i1265-run3`, with the main checkout's git identity.

**Environment**
- `GH_TOKEN` was unset and `SHOPSYSTEM_WORK_GH` was the harness's `gh_stub.py`. Nothing reached GitHub.
- No scripted `claude` was on `PATH`: the agents were real `claude -p` runs with the plugin's own agents
  (claude-opus-5-5).

**Harness** (`shopfloor/.shop/scratch/i1265-run3-harness/`)
- `gh_stub.py` is the i1358 re-run's.
- `start.py` and `compile.py` point at the clone. The compile uses the checked-in contract, with nothing laid in or
  taken away.
- `run.py` is the re-run's runner with these changes:
  - It puts no scripted claude on `PATH`.
  - It swaps the program's own `subprocess` global for a proxy. Script commands are timed into
    `runs/run3.cmds.jsonl`. Each agent's `claude -p` JSON result (cost, usage, turns, session id, result text) is
    kept in `runs/run3.agents.jsonl` together with its prompt.
  - Nothing the program does changes.
- `summarize.py` prints the timeline, the time spent per command and the agents' figures.

**Test command:** the clone's default, the whole suite. The submit took 247.1 s, which is under the 5-minute bound,
so `batch.tests` was not set.

**Compile** (`shop spec compile --target langgraph --operation batches.run --json`, in the clone):
- Returned in 1.6 s with `errors: []`. `program.py` is 519 lines.
- Notices:
  - `operation outcome no member requirement handles: reviews.review: failed`
  - `replied reason no member requirement has: reviews.conclude: refused: reply outside the findings form,
    batches.submit: refused: task not done, batches.submit: refused: batch with no base merge`

**Batch:** `work batch start` (32.0 s, not part of the run) made batch-340 in the clone:
- t1: i1281 (r368), branch `batch-340-i1281`.
- t2: i1282 (model and vocabulary lines only, no requirement ids), branch `batch-340-i1282`.
- The run: `python3 run.py run3 batch-340`, which runs the program with `--inputs '{"batch": "batch-340"}'` and
  `--run-folder runs/run3`.

## The run, node by node

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.35 | route from `batches.run` | resume | 0.10 |
| 0.45 | `batches.resume` (`work batch resume`) | done | 0.17 |
| 0.62 | route | build t1, build t2 | 0.10 |
| 0.72 | `work directives --hook` ×2 (for the prompts) | done | 0.10 each |
| 0.82 | `implementers.build` t2 (batch-implementer) | done, no commit (the opening commit held all of i1282) | 49.9 |
| 0.82 | `implementers.build` t1 (batch-implementer) | done, 1 commit (`1194f1069`) | 228.5 |
| 50.70 | route from t2's build | finish t2 | 0.15 |
| 229.28 | route from t1's build | finish t1 | 0.10 |
| 229.38 | `batches.finish` t2 (`work batch done batch-340 t2`) | done | 23.0 |
| 229.38 | `batches.finish` t1 (`work batch done batch-340 t1`) | done | 52.0 |
| 252.41 | route from t2's finish | (waits for t1) | 0.22 |
| 281.40 | route from t1's finish | submit | 0.10 |
| 281.50 | `batches.submit` (`work batch review batch-340`) | **refused: breaking scenario** (test_check_scale, failed in the suite and alone) | 247.1 |
| 528.59 | route from submit | **ends refused** (r345), names the scenario | 0.29 |

The program's final state: `outcome: refused`, `reason: breaking scenario`, `cost: 1.9880`, and a trace of resume,
build ×2, finish ×2 and submit (refused).

**Shop commands' time in the run:**

| command | count | total time |
|---|---|---|
| review | 1 | 247.1 s |
| done | 2 | 75.1 s (run in parallel, 52.0 s of wall time) |
| route | 7 | 1.06 s |
| directives | 2 | 0.20 s |
| resume | 1 | 0.17 s |

Outside the run: `work batch start` took 32.0 s and the compile 1.6 s.

## Agents

| agent | task | wall (s) | cost | turns | input | cache-create | cache-read | output | permission denials |
|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | t2 i1282 | 49.9 | $0.4198 | 17 | 32 | 32,256 | 380,574 | 4,277 | 2 |
| batch-implementer | t1 i1281 | 228.5 | $1.5682 | 68 | 98 | 85,535 | 2,644,488 | 17,730 | 4 |
| **total** | | 278.3 agent-s | **$1.9880** | 85 | 130 | 117,791 | 3,025,062 | 22,007 | 6 |

## The change it produced (task branches against base `7fa18a112`; the batch branch was never built, since the submit was refused)

**`batch-340-i1281`**, 7 files, +69 −3:
- The lay's lines commit `5a8f53da5`: `features/batches.feature` +14, `grammar/corpus/spec/batches.md` +21,
  `spec/capabilities/batches.md`, `spec/adapters/cli.toml` +1.
- t1's commit `1194f1069`:
  - `plugin/scripts/batch_queries.py`, +17 −3: a new `lineless` check, and `built` counts a running lineless task as
    built.
  - Setup in `tests/scenarios/batches_handlers_advance.py`, +12.
  - r368 out of `unbuilt:`.
  - `plugin/changelog.d/batch-340-t1.md`.
- The agent reports that the r368 scenario was red first on its Then line and then passed, that the 185 tests of
  `test_batches.py` and 36 `batch_queries` script tests passed, and that `tools check` was clean.

**`batch-340-i1282`**, 2 files, +2 −2: only the lay's commit `fb07e698e` (`spec/modules/agents.md`,
`spec/vocabulary/agents.md`). The implementer checked it and made no commit. Spec check found 0 violations and
lexicon check 0 problems.

**Review:** none ran (0 reviews, 0 findings).

## Figures for the side-by-side (program, run 3)

| | program (batch-340 in the clone) |
|---|---|
| Got to | submit refused (`breaking scenario`, test_check_scale, a scenario of no item); run ended refused by r345; no review, no PR |
| Cost | $1.99 (builds: $1.57 for t1 i1281 + $0.42 for t2 i1282) |
| Tokens (output / new input / cache-create / cache-read) | 22,007 / 130 / 117,791 / 3,025,062 |
| Wall | 528.9 s (8 min 49 s) up to the refusal |
| Building | 229.3 s (both builds in parallel; t1 is the long one) |
| Finishing | 52.1 s (both `work batch done` in parallel: 23.0 s and 52.0 s) |
| Submit / review | 247.1 s submit (whole suite, then the failed test alone); review time 0, none ran |
| Test runs | 2 `work batch done` runs, 1 whole suite plus 1 alone run, plus the agents' own scoped runs |
| Reviews and findings | 0 / 0 |
| Shop command time in the run | 323.6 s (review 247.1, done 75.1, routes 1.06, others 0.4) |
| Outside the run | `work batch start` 32.0 s, compile 1.6 s |

To carry the batch on to a review, re-enter it:
`python3 shopfloor/.shop/scratch/i1265-run3-harness/run.py run3b batch-340`. By i1339 a resumed batch whose tasks
are done goes on to submit. This was not done here; the brief allows no retry except after a harness mistake.

## Defects

### T1: a task's next node waits for every node of the same LangGraph superstep, so t2's finish waited 178.6 s for t1's build

- **Path:** the build fan-out, batch-340.
- **Evidence:** t2's build returned at 50.7 s, and its route asked for `batches.finish` t2 at once. `work batch done
  batch-340 t2` only ran at 229.38 s, in the same superstep as t1's finish, after t1's build returned.
- **Cost:** here the parallel finishes hid most of it. On a path with a finish refusal and repair, one task's
  repair loop would stand still behind the other task's build.
- **Source:** `plugin/scripts/langgraph_runtime.py`. The router returns `Send(r["operation"], …)` for each request
  (about line 430 of the compiled program), and LangGraph runs Sends step by step (bulk-synchronous): no node of the
  next step starts until every node of the current step has returned.
- **Proposed fix:** a line that the program runs a task's next node as soon as the node it follows has returned,
  whatever node of another task is still running. For example, each task's path is its own subgraph or thread, joined
  only at submit.

### T2: a submit refused by a breaking scenario of no item ends the run, where work batch advance has the failure looked at

- **Path:** submit, batch-340.
- **Evidence:** submit was refused with `breaking scenario` on the test_check_scale scenario. The route ended the
  run `{"outcome": "refused", "reason": "breaking scenario", "names": [scenario:…]}` (r345).
  `work batch advance` returns `look at failure` for the same refusal, and the batch session looks at the failed tests
  and fixes them on the batch's branch or a task's. The program has no such node, so the run needs a person even for
  a flake.
- **Source:** `spec/capabilities/batches.md` r345 (the driver refuses the run); `plugin/scripts/batch_route_review.py`
  routing; no agent operation in `spec/modules/agents.md` takes the batch's broken scenario.
- **Proposed fix:** a line under which, when the batches service refuses the submit with the `breaking scenario` reason
  and no scenario of an item breaks, the driver has an implementer look at the failure in the workspace of the batch,
  with the scenario and its failure, before submitting again. r345's refusal of the run is then kept for a second
  refusal in a row.

### T3: the run's refusal for a breaking scenario names the scenario but not its failure, which nothing keeps

- **Path:** submit, batch-340.
- **Evidence:** the submit node's reply and the run's end hold only `names: [scenario:…]`. The failure text is in no
  file: `<git common dir>/shopsystem-bdd/rerun/batch-340` keeps only the id. A reader cannot tell a flake from a real
  break without running the test again; this report had to run it twice.
- **Source:** `plugin/scripts/batch_review.py` `_tested`, which puts the failed run's output only in the refusal text,
  not its errors' names. `batch_broken.failed` keeps the ids only.
- **Proposed fix:** r345's refusal names the failure of the scenario as well as the scenario, as r367 does for a
  finish, and whether it also failed when run alone.

### T4: the agent nodes' grants deny the commands the implementers habitually run, costing them turns

- **Path:** both builds.
- **Evidence:** 6 permission denials (t2: 2, t1: 4):
  - `cat …; cd … && git log …` (compound);
  - `.venv/bin/python -m pytest …` (not `python3`);
  - `cd … && git log …; python3 … shop work context paths`;
  - a `features test … | grep | tail; grep …` pipeline;
  - `cp … && git checkout … && …; cp …` (a red-first check by reverting the code);
  - `cp …`.
  Each denied call made the agent try again another way. t1 needed 68 turns.
- **Source:** `spec/adapters/graph.toml` grants only `Bash(python3:*)` and `Bash(git:*)` besides the file tools.
  The prompt (`plugin/scripts/langgraph_prompts.py`, `PROMPTS["build"]`) does not tell the agent which commands it
  may run.
- **Proposed fix:** a line that an agent node's prompt names the commands its grants allow (one plain `python3` or
  `git` command a call, no `cd`, no pipelines, no other interpreter path). Or the implementer node's grants allow the
  read-only shell commands its agent definition uses.

### T5: test_check_scale fails on a loaded machine, so a whole-suite submit is refused for a scenario the batch did not touch

- **Path:** submit, batch-340.
- **Evidence:** the test failed in the whole suite and again alone during the review, while the 5-minute load average
  was 27.46 on 32 CPUs (two batches at once). Run alone afterwards it passed twice, at 14.9 s and 15.9 s of CPU time
  (it is already over the suite's 10 s ceiling).
- **Source:** `tests/scripts/test_check_scale.py` `test_a_four_times_scaled_spec_grounds_near_linear_and_in_time`.
  It asserts on a ratio of `time.process_time()` between two solves. CPU time still grows under contention for shared
  cache and SMT.
- **Proposed fix:** the scale check's test asserts what holds whatever the machine's load (the grounded rules grow
  near-linearly, as its rule-count assert does). Solve time becomes a measured notice, not a pass or fail condition.

## Observations (not defects of the program)

- **t2 had nothing to build.** It was given a build all the same ($0.42, 49.9 s), as `work batch advance` at this
  base would also do. That is i1281's own subject. Once it merges, `batch_queries.built` counts the task as built,
  and both `work batch route` and `advance` go straight to finish.
- **t2's reply carried a hook's notice** ("12 directives are live … reviewing-directives") and advice to run
  `work batch done` itself. The route ignored both.
- **No harness mistake and no retry.** The run ended at a refusal the graph declares.

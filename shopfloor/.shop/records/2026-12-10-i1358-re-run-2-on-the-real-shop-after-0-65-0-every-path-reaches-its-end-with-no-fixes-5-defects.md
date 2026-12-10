---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-i1358-re-run-2-on-the-real-shop-after-0-65-0-every-path-reaches-its-end-with-no-fixes-5-defects
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# i1358 re-run 2 on the real shop after 0.65.0: every path reaches its end with no fixes, 5 defects

# i1358 re-run 2: batches.run's compiled graph over every path, real shop, scripted agents, after plugin 0.65.0

## Outcome in short

This run used the compiled program as it stands on `main` at `75f757fed` (Release 0.65.0), with no fixes and no
stand-ins. It repeats the first re-run's method and paths.

**Every path reaches its end:**
- Paths 1-5, 7b, extra 8 and the in-review re-entry end `done` at awaiting-merge.
- Path 6 ends `refused` with `batch abandoned`, which is its end.
- Re-entering an awaiting-merge batch ends `done` at once and names its pull request.

R1-R6 hold on the real shop:
- Path 7's finish is repaired, then finishes.
- Path 7b's side commit is reworded in both tasks.
- Extra 8's failing test is repaired, passes on the repair, and the batch reaches awaiting-merge.
- The awaiting-merge entry ends done.

R7 is gone. `work batch review` takes 9.5-10.7 s with a 4 s test run, against 41.7-71.2 s before. A conflict refusal
takes 7.1 s, against 66.4 s.

**Defects S1-S5.** None of them stops a path. The two that matter most for real agents:
- **S1:** path 7's second task is told to make another task's commit its own, so its item is parked.
- **S2:** an agent's `failed` reply ends the run refused, and its own reason is dropped.

**Compile gaps (S3).** The langgraph compile still reports no gap. The graph target does, three notices, one of them
a false positive.

## Setup

**Clone and remote**
- Clone: `shopfloor/.shop/scratch/i1358-rerun2`, from `main` at `75f757fed`.
- Origin: a fresh bare remote, `shopfloor/.shop/scratch/i1358-rerun2-remote.git`. It was given `main` by `git push
  <path> main` from the main checkout, with its HEAD set to `main`, and then cloned.
- The clone has a local git identity (the main checkout's).
- The main checkout is unchanged.

**gh and GitHub**
- `GH_TOKEN` is unset.
- `SHOPSYSTEM_WORK_GH` is `i1358-rerun2-harness/gh_stub.py` (the same stub).
- Nothing reached GitHub. The stub logged 49 calls: auth status 12, pr create 9, pr comment 11, pr ready 9, pr view 8.

**Tools:** LangGraph 1.3.0, Python 3.11.15.

**Harness:** `shopfloor/.shop/scratch/i1358-rerun2-harness/`, copied from `i1358-rerun-harness/`. The old harness and
its runs are untouched. Changes:
- Each script's context folder points at `i1358-rerun2` (fixture, seed7, seed7b, close, compile, `bin/claude`).
- **`bin/claude` amend:** a kept change the task holds only through a merge is now reworded as the settle prompt
  asks. The scripted agent resets to before the merge, picks the merged commits again with the commit citing the
  task's item, then picks the task's own later commits.
  - Before, it only amended a commit on the branch's own first-parent line, so path 7's new repair (R4's r350,
    reaching a task that holds the commit by a merge) failed in the harness.
  - Two tries were needed to get this right (batch-343, batch-344; see path 7).
- **New files:**
  - `start.py`: `work batch start`, timed, with the stub's environment.
  - `inreview.py`: brings a batch to in-review, or to all tasks done, by hand, for the in-review re-entry and the
    profile.
  - `compile_graph.py`: the same compile with `--target graph`, to see the gap notices (S3).
- No code, spec, test or feature file of the clone changed: `git diff 75f757fed HEAD -- shopfloor/plugin
  shopfloor/tests shopfloor/spec shopfloor/features` is empty.

**Fixture, close and run:** as in the first re-run, with the same `fixture.py`, `close.py`, `run.py` and `show.py`.
- Each awaiting-merge batch was closed by a local merge and `work batch merged`.
- Path 7's two harness-failed tries were closed by `work batch abandon --discard`. Their items went back to `ready`
  and were started again.

**Test command**
- Path 1 ran the whole suite (the clone's default).
- From path 2 on, the `batch.tests` setting was `python3 -m pytest -q -p no:cacheprovider
  tests/scripts/test_batches_run_compiles.py`.
- From extra 8 on, `fixture` was added to it.

## Compile

**langgraph target** (`compile.py`, `--target langgraph --operation batches.run --json`):
- Returned in 1.1 s, `errors: []`, `notices: []`.
- `program.py` is 502 lines.

**graph target** (`compile_graph.py`): returned in 0.9 s, `errors: []`, with these notices in full:

```
{"reason": "an operation outcome that no requirement handles",
 "names": ["batches.run: returned", "batches.run: done", "batches.run: refused",
           "reviews.conclude: refused: reply outside the findings form",
           "batches.submit: refused: task not done", "batches.submit: refused: batch with no base merge"]}
{"reason": "replied reason no member requirement has",
 "names": ["reviews.conclude", "refused", "reply outside the findings form",
           "batches.submit", "refused", "task not done",
           "batches.submit", "refused", "batch with no base merge"]}
{"reason": "an operation outcome of the graph's operation that no requirement reaches",
 "names": ["batches.run: returned"]}
```

The graph's `gaps` hold the same:
- `unhandled`: 6;
- `unreplied`: 3;
- `missing`: batches.run returned;
- `unreached`, `unrouted`, `unheld` and `unanswered`: empty.

There are 36 transitions. See S3 and S4.

## Paths

| # | Path | Batch | Got to | Wall time | Non-agent time, by command |
|---|---|---|---|---|---|
| 1 | build: two tasks built in parallel, finished, submitted, reviewed clean | batch-337 | **awaiting-merge**, outcome `done` | 157.9 s | review 138.9 s (whole suite: tests 132 s, one flaky test passed alone), done 2 × 9.2-9.4 s in parallel, brief 7.8 s, 10 routes 1.0 s |
| 2 | a finish refused three times | batch-338 | t1 `chore breaking` ×3, repaired ×2 (r320), **i1405 parked** with the r290 question naming the reason; t2 done; submitted, reviewed clean, **awaiting-merge**, `done`. The parked item's commits are not in `batch-338` | 31.7 s | done 4 × 3.4-3.8 s (14.2 s), review 10.4 s, brief 7.7 s, park 0.6 s, 15 routes 1.5 s |
| 3 | a submit conflict on two tasks (both write `shared.txt`) | batch-339 | submit refused `conflicting kept change` (item:i1408, file); only t2 repaired (r341, merge `batch-339-i1407`); t2 finished again; submitted; **awaiting-merge**, `done` | 35.1 s | 2 reviews 17.6 s (the refused one 7.1 s), done 3 × 3.5-3.9 s, brief 7.8 s, 13 routes 1.4 s |
| 4 | two fix-now review rounds, then clean | batch-340 | review 1 f1, correct f1, submit, review 2 f2 (f1 answered fixed), correct f2, submit, review 3 clean, **awaiting-merge**, `done`. Right on the first try | 56.9 s | 3 reviews 29.2 s (9.5-10.3 s each), 3 briefs 20.4 s, done 2 × 3.8 s, 20 routes 2.0 s, 3 reviewed 0.6 s |
| 5 | park on an implementer's question | batch-341 | t2's build refused with its question, **i1412 parked with the implementer's own question**; t1 finished, submitted, **awaiting-merge**, `done` | 23.5 s | review 10.5 s, brief 7.6 s, done 3.6 s, park 0.6 s, 10 routes 1.0 s |
| 6 | abandon (both implementers ask) | batch-342 | both parked with their questions, **abandoned**, run outcome `refused`, reason `batch abandoned` | 2.6 s | 2 parks 1.7 s (side by side), abandon 0.16 s, 7 routes 0.7 s |
| 7 | two tasks holding one merged uncited commit (seeded as the in-memory test seeds it) | batch-345 (tries 1-2: batch-343, batch-344) | t1's finish refused `kept change citing no item` (kept change:ad9f36567), **repaired** (r348, amend), finished; submit refused for the same commit, still in t2 through its merge; **t2 repaired** (r350) and told to cite i1416; t2's finish then refused `file outside the chore` (fixture/p7/a.txt) ×3, **i1416 parked** (r321, r290); submitted, **awaiting-merge**, `done` (S1). Tries 1 and 2 ended `refused: graph node outcome no graph transition takes: graph node:implementers.repair, operation outcome:failed` on the harness's failed amend (S2) | 30.1 s (tries: 9.1 s, 57.4 s) | 2 reviews 10.7 s (the refused one 0.13 s), done 6 (7.8 s; the refused ones 0.17 s), brief 7.8 s, park 0.6 s, 20 routes 2.1 s |
| 7b | the same, the commit merged into both from a side branch | batch-346 | both finished; submit refused `kept change citing no item` (kept change:f8ef019ec); **both tasks repaired** (r350), each rewording it in a rebase of its merge; both finished again; submitted; **awaiting-merge**, `done` | 28.6 s | done 4 × 3.7-3.9 s (15.1 s), 2 reviews 10.8 s (the refused one 0.12 s), brief 7.8 s, 15 routes 1.6 s |
| extra 8 | a finish refused by a failing test of the task | batch-347 | t1's finish refused `breaking scenario` (scenario:fixture/p8/test_a.py::test_a); **repaired** (r353) with the test's file; the scripted repair made the test pass; t1 finished; submitted, **awaiting-merge**, `done` | 30.2 s | done 3 (13.4 s: refused 3.6 s, the repaired one 6.1 s), review 10.5 s, brief 7.8 s, 12 routes 1.2 s |
| extra | re-entering an in-review batch (brought to in-review by hand) | batch-348 | brief, review, conclude, **awaiting-merge**, `done` | 8.9 s | brief 7.8 s, 4 routes 0.4 s |
| extra | re-entering an awaiting-merge batch | batch-347, then batch-348 | the entry route ends the run **`done`**, naming `proposed change:https://github.com/stub/stub/pull/1007` (R6 gone) | 0.6 s / 0.4 s | 1 route 0.13 s |

**Other commands**
- `work batch start` (not part of the run): 18.8-19.2 s each.
- `work batch merged`: 1.3-1.9 s.
- `work batch abandon --discard`: 1.0-1.1 s.

**`work batch review` against the first re-run (R7)**

| | Before (0.64) | Now (0.65.0) |
|---|---|---|
| A submit with a 4 s test run | 41.7-71.2 s | 9.5-10.7 s (seven submits) |
| A conflict refusal | 66.4 s | 7.1 s |
| An uncited-change refusal | 0.13 s | 0.12-0.14 s |
| With the whole suite (path 1) | 185.0 s | 138.9 s, of which the suite's run was 132 s |

A cProfile of `work batch review batch-350` (two one-file chore tasks, 14.5 s under the profiler) shows where the time
goes now:
- `batch_merge.is_owned` and `owned_paths`: 0.01 s.
- `batch_rebuild.rebuild`: 9.6 s. Of that, `spec_apply.apply` takes 8.0 s, which includes `adapter_annotate.governing`
  at 5.1 s, in 1,295 spec parses.
- The tests: 3.6 s.
- `batch_catalogues.write`: 2.5 s.

## S1: A submit refused for an uncited kept change that a task holds only through a merge of another task's branch tells that task to cite its own item, so its finish is refused as outside its chore and its item is parked

- **Path:** 7, batch-345.
  - The seed is `ad9f36567`, a bare commit on `batch-345-i1415` (t1), merged into `batch-345-i1416` (t2) as the
    in-memory test seeds it.
- **Evidence:**
  - t1's finish was refused `kept change citing no item` (`kept change:ad9f36567`) and repaired (r348). The repair
    amended the commit on t1's line to a new sha citing i1415, and t1 finished.
  - The submit was then refused `kept change citing no item`, `kept change:ad9f36567`: the old commit, still held by
    t2 through its earlier merge of t1's branch. r350 took it as a kept change no task has of its own and repaired t2.
  - The prompt said: "The commit ad9f36567 on batch-345-i1416 cites no item of the batch: amend it (or reword it in a
    rebase of the task's own commits) so its message ends with the trailer `Item: i1416`".
  - The scripted agent did exactly that. t2's finish was then refused three times in a row with `file outside the
    chore`, `file:fixture/p7/a.txt`: the reworded commit is now t2's own and touches t1's file. The repairs (r321)
    could not remove it, and r290 parked **i1416**.
  - The batch reached awaiting-merge without i1416. Its branch held nothing wrong but an old copy of t1's commit.
- **Source:**
  - `batch_route_review.repair_held_uncited` (r350) and `batch_queries.held_uncited` treat any uncited kept change
    that no task has on its own first-parent line as a side-branch commit, and ask each holder to cite its own item.
  - They do not see that the kept change came from another task's branch, which that task has since rewritten, so
    the right fix is to merge the other task's repaired branch again.
  - `langgraph_prompts.PROMPTS["kept"]` names only the holder's own item.
  - The two repairs, r348 on t1 then r350 on t2, are not one: nothing re-merges t1's amended branch into t2.
- **Proposed fix**, either of these:
  - A line: "While a kept change citing no item is held by a task's branch only through a merge of another task's
    branch, if the batches service refuses the request to submit the batch with the `kept change citing no item`
    reason, then the driver shall repair the task with the other task's branch", whose repair asks the task to merge
    that branch again in place of the earlier merge.
  - Or the finish repair (r348) also repairs every task whose branch merged the repaired task's branch, with that
    branch.

## S2: An agent's failed reply ends the run refused with the agent's reason dropped, and no operation declares `failed`, so the compile cannot name the gap

- **Path:** 7, tries 1 and 2 (batch-343, batch-344). The harness's amend failed in t2's worktree; with real agents, a
  `claude -p` that errors, runs out of turns or replies `failed` does the same.
- **Evidence:**
  - The agent replied `{"outcome": "failed", "reason": "git cherry-pick 96fb056e0...: The previous cherry-pick is now
    empty ..."}`.
  - The route was refused: `graph node outcome no graph transition takes`, with names `graph node:implementers.repair`
    and `operation outcome:failed`. There is no `replied reason:`.
  - The run ended `refused` with only those two names, so the agent's reason is in no part of the run's refusal.
  - The graph target's gap notices name no agent's `failed` outcome.
- **Source:**
  - `batch_route.reply` reads a reply's `question` and its `errors[].reason`, but not the top-level `reason` that an
    implementer's `{outcome, reason}` reply carries, so `_refusal` names no reason.
  - `spec/modules/agents.md` declares build, repair and correct with `done | refused: open question` only, and
    review with `done` only. The runtime's `failed` outcome is no declared outcome, so r71 and r72 cannot report it.
  - There is no transition for it (no retry, no park). That is parity with `workflows/batch.js`, where a failed
    agent throws, but the reason is lost here.
- **Proposed fix:**
  - `work batch route` reads an agent reply's top-level `reason` as a replied reason, so r338's refusal names it.
  - The agent operations declare a `failed` outcome, so the compile reports it as a gap until a line takes it. Such a
    line might repair the task once more, then park the item naming the failure, or end the run refused with the
    reason.

## S3: spec compile --target langgraph still reports no gap; only the graph target names them (R8 half delivered)

- **Path:** compile.
- **Evidence:**
  - `--target langgraph` returned `notices: []`.
  - `--target graph` returned the three notices above: `reviews.conclude refused: reply outside the findings form`,
    and `batches.submit refused: task not done` and `batch with no base merge`.
  - R8's evidence was the langgraph compile, the one that writes the program a run uses. Its author still sees no
    gap.
- **Source:**
  - i1393 (r71, r72) names gaps when compiling with the graph target.
  - The langgraph target's half went to i1401 (graphs#r73, r74: refuse such a graph), which is not delivered. Its
    notes say refusing would block batches.run's compile.
  - The langgraph target does not pass on the graph's `gaps` as notices either.
- **Proposed fix:** the langgraph target returns the program with the graph's gap notices, the same `operation outcome
  no member requirement handles` and `replied reason no member requirement has` names. It refuses only once i1401
  is decided, so the program's author sees each gap without being blocked.

## S4: The graph target names the entry's own outcomes as outcomes no requirement handles, and lists the second notice's names as a flat list

- **Path:** compile, graph target.
- **Evidence:**
  - The first notice names `batches.run: returned`, `batches.run: done` and `batches.run: refused`. Those are the
    graph operation's own outcomes, its exits (`content.exits` lists the same three), not outcomes a member line
    should handle.
  - The second notice's names are `["reviews.conclude", "refused", "reply outside the findings form",
    "batches.submit", "refused", "task not done", ...]`: triples flattened into one list, with no `kind:` prefix.
    That cannot be read back without knowing it is in threes.
- **Source:** the graph target's gap report for r71/r72 (the `unhandled` and `unreplied` gaps) counts the entry
  node's outcomes among the operations requested, and joins `unreplied` as bare names.
- **Proposed fix:**
  - The entry's outcomes are its exits (r37) and are never named as unhandled.
  - Each name of a gap notice is one `<operation>: <outcome>: <reason>` string, as the first notice already does.

## S5: The repair prompt gives less than batch.js's: no count, no batch brief, no failure output, and a chore file as a failed test

- **Path:** 2, 7, extra 8.
- **Evidence:**
  - Every finish repair says "`work batch done` refused it:" with an empty `{times}`. batch.js says "(2 times in a
    row for this reason; a third parks the item)".
  - The repair request carries no `batch brief`, so " The batch brief is ..." is never added. batch.js always names
    it.
  - Extra 8's prompt names `scenario:fixture/p8/test_a.py::test_a` but not the failure: `work batch done` printed
    the assertion and its traceback on stderr, while the JSON reply the route reads holds only the reason and the
    names.
  - Path 7's `file outside the chore` repair says `Failed tests: ["fixture/p7/a.txt"]`. `prompt_failed` falls back to
    the request's files.
- **Source:**
  - `langgraph_prompts.prompt_of` sets `"times": ""` and fills the brief only from the request.
  - The repair decisions of `batch_route_build` pass no count and no brief.
  - `batch_tasks.tests_pass` puts the test output in the message only.
  - `prompt_failed` names files as failed tests.
- **Proposed fix:**
  - The repair request carries the refused finishes' count and the batch brief, as batch.js's step does.
  - The breaking-scenario refusal names each failure's last lines (a `failure:` name, or the reply's content).
  - `Failed tests:` is said only for scenario and test names, never for a chore file.

## Met, not defects

- **R1-R8 on the real shop.**
  - R1: the uncited finish was repaired (r348).
  - R2: a breaking scenario was refused with its own reason and repaired (r352, r353).
  - R3: a node run no transition takes now ends with `graph node outcome no graph transition takes`, naming the node
    and the outcome (S2 is the reason it still loses).
  - R4: the side-branch commit was repaired in both tasks (r350).
  - R6: the awaiting-merge entry ends done (r354).
  - R7: the review is 4-7× faster.
  - R8: half delivered (S3).
- **R5** was not walked: it is a test stub. Path 7 now goes past t1's finish on the real shop, as the in-memory test
  expects.
- **The `work` entry.** The compiled program still runs `plugin/scripts/work`, which prints `work: now 'shop work';
  'work' goes in the next release` on every call (b633).
- **Directives read twice.** `work directives --hook` still runs twice per run, 0.09 s each.
- **No graph contract in the repository.** The compile still needs `spec/adapters/graph.toml` laid by hand.
- **A flaky test in the whole suite.** In path 1, the review's suite run reported `succeeded alone:
  tests/scenarios/test_handoffs.py::test_a_handoff_handed_off_keeps_the_summary_the_live_directives_number_and_both_plugins`.
  It failed in the suite and passed alone, and the submit went on.
- **Joined finishes.** In paths 3, 4 and 7b, both finishes' routes returned `batches.submit`, and one submit ran,
  since they finished in one superstep.
- **The correct node goes straight to submit.** A correction goes to submit with no `work batch done`. That is as
  before, and parity with batch.js.
- **Abandoned and parked items.** The abandoned batch-342's items are `needs-input` and were not picked again. Path
  7's harness-failed tries were abandoned, and their items went back to `ready`.
- **Path 7's tries 1-2** failed on the harness, not the shop. The scripted agent could not yet reword a commit that
  its branch holds through a merge.

## Where the non-agent time went (directive-11)

The program still costs almost nothing:
- `work batch route` runs once per node run at 0.08-0.14 s, 4-20 times a run, at most 2.1 s a run.
- Scripted agents take 0.01-0.22 s each.

The rest is shop's own:

| Command | Time each | What it spends it on |
|---|---|---|
| `work batch review` (submit) | 138.9 s with the whole suite (tests 132 s); 9.5-10.7 s with a 4 s test; refusals 0.12-7.1 s | The rebuild 9.6 s under the profiler: spec apply 8.0 s, of which `adapter_annotate.governing` 5.1 s makes 1,295 spec parses. Then tests 3.6 s and `batch_catalogues.write` 2.5 s. R7's `is_owned` is 0.01 s |
| `work batch start` (before the run) | 18.8-19.2 s for two chore items | Unchanged: `batch_applied._wave` (first re-run's profile) |
| `work batch brief` | 6.3-7.8 s | 6.7 of 7.9 s running the five `[review] checks` side by side (`batch_brief._all`), profiled again |
| `work batch done` | 3.4-3.9 s (9.2-9.4 s with the whole suite reachable; 6.1 s for extra 8's repaired finish, which ran its last failures first) | The task's tests, then the serial count |
| `work batch park` | 0.6 s (1.1 s when two run at once) | |
| `work batch reviewed` | 0.18-0.22 s | |
| `work batch resume` | 0.16-0.19 s | |
| `work batch abandon` | 0.16 s | |
| `work batch merged` | 1.3-1.9 s | |

Path 4, the longest at 56.9 s, now spends 29.2 s in three submits and 20.4 s in three briefs. Before, it was 171 s
of 199 s in submits. The next things to cut are:
- the brief's review checks, about 6.7 s a round;
- the rebuild's spec annotate in each submit, about 5 s.

Agent cost: $0 (scripted).

## Readiness for i1265's run 3

Every path reaches its end with no fixes.

Two things a run with real agents will meet:
- **S2:** any agent failure ends the run refused, and its reason is lost.
- **S1:** an implementer that merges another task's branch before that task's finish is repaired loses its item to
  a park.

Neither stops a run short of its end. S2 makes a failed run harder to read.

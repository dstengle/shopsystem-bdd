---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-i1358-re-run-on-the-real-shop-after-decision-0193-six-of-seven-paths-reach-their-end-with-no-fixes-8-defects
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# i1358 re-run on the real shop after decision 0193: six of seven paths reach their end with no fixes, 8 defects

# i1358 rerun: batches.run's compiled graph over the seven paths, real shop, scripted agents, after decision 0193

## Outcome in short

This run used the compiled program as it stands on `main` (`df640df0e`), with no fixes and no stand-ins. Paths 1-6 each
reach their end against real `shop` commands, real git and real worktrees. On the first run, none of them got past its
first transition without fixes.

Path 7 stops. Seeded as the in-memory test seeds it (an uncited commit on t1's own line, merged into t2), the real
`work batch done` refuses t1's finish first (i1377). That refusal has no reason code and no transition, so the run ends
with no exit (R1). Seeded so that it reaches submit (an uncited commit merged into both branches from a side branch),
the submit's refusal finds no task to repair, and the run again ends with no exit (R4).

Three extra walks found more:
- A finish refused because the task's tests fail, the most common refusal a real implementer will meet, also has no
  reason and no transition (R2).
- A run of an awaiting-merge batch ends with no exit (R6).
- Re-entering an in-review batch now works.

Eight defects in all (R1-R8). Most of the non-agent time is one quadratic loop in `work batch review` (R7).

## Setup

**Clone and remote**
- Clone: `shopfloor/.shop/scratch/i1358-rerun`, from `main` at `df640df0e`.
- Origin: a fresh bare remote, `shopfloor/.shop/scratch/i1358-rerun-remote.git`, given `main` by `git push <path> main`
  from the main checkout, with its HEAD set to `main`.
- The clone has a local git identity (the main checkout's).
- The main checkout is unchanged; its only untracked files are the batch-322..333 measurements that were there before.

**gh and GitHub**
- `GH_TOKEN` is unset. `SHOPSYSTEM_WORK_GH` is `i1358-rerun-harness/gh_stub.py`:
  - it logs every call;
  - `pr create` gives `https://github.com/stub/stub/pull/<n>`;
  - `pr view` gives MERGED with the oid `merged.json` holds, else OPEN.
- Nothing reached GitHub. The stub logged 31 calls: pr create 8, pr comment 10, pr ready 6, pr view 6, pr close 1.

**Tools:** LangGraph 1.3.0, Python 3.11.15.

**Fixture (`fixture.py <tag>`)**
- Each path gets a pair of throwaway ready chore items, made in the clone with `work idea` / `work chore` / `work shape
  --note` / `work ready`.
  - A's files are `fixture/<tag>/a.txt` and `shared.txt`; its check is `grep -q built-a fixture/<tag>/a.txt`.
  - B is the same with `b`.
  - The base holds `shared.txt`.
- `work batch start` makes the real tasks, worktrees and branches.
- Between paths:
  - an awaiting-merge batch is closed by a local `git merge --no-ff` of `batch-<n>`, with its oid given to the stub,
    then `work batch merged` (`close.py`);
  - any other batch by `work batch abandon --discard`;
  - the fixture items of a stopped path are withdrawn.

**Compile (`compile.py`)**
- `graph.toml`, the same node bindings as `batches_run_paths_testing.COMMANDS`/`AGENTS`, is laid in
  `spec/adapters/` only for `shop spec compile --target langgraph --operation batches.run --json`, then removed.
- The compile returned in 0.9 s, with no errors or notices. `program.py` is 502 lines.

**Run (`run.py <name> <batch> <plan>`)**
- It loads `program.py` and runs its own `main` with `--inputs {"batch": ...}`.
- Every script command and `work batch route` is real. Each is timed and logged by wrapping `subprocess.run`, which
  still calls the real one.
- Agents are a scripted `claude` executable first on the `PATH` (`bin/claude`), so `run_agent` runs unchanged. The
  script:
  - parses the prompt the program wrote (build, repair, settle-merge, settle-amend, correct, review);
  - commits in the task's real worktree (found by `git worktree list`) with `Item:` (and `Finding:`) trailers;
  - merges the other branch on a conflict;
  - amends a named kept change;
  - asks a question where the path's plan says so;
  - as the reviewer, writes a findings reply (`batch_findings._finding_text`) answering the brief's open earlier
    findings;
  - replies with the JSON the prompt asks for.
- `show.py` prints a path's timeline.

**Test command**
- Path 1 ran the whole suite, which is the clone's default.
- From path 2 on, `work settings set batch.tests "python3 -m pytest -q -p no:cacheprovider
  tests/scripts/test_batches_run_compiles.py"`, as the first run did from path 3, to cut submit's time. This is a
  setting, not code.
- Path 8 added `fixture` to that command.
- No code, spec, test or feature file of the clone changed: `git diff df640df0e HEAD -- shopfloor/plugin shopfloor/tests
  shopfloor/spec shopfloor/features` is empty.

**Scratch files**, in `shopfloor/.shop/scratch/i1358-rerun-harness/`:

| File | What it is |
|---|---|
| `fixture.py`, `seed7.py`, `seed7b.py`, `close.py` | the fixture, path 7's two seeds, closing a batch |
| `graph.toml`, `compile.py`, `compile.json`, `program.py` | the contract, the compile and the program |
| `run.py`, `bin/claude`, `gh_stub.py`, `show.py` | the harness |
| `runs/<path>.json` | each path's plan |
| `runs/<path>.cmds.jsonl` | every command's words, time, outcome, errors and content |
| `runs/<path>.agents.jsonl` | every prompt and reply |
| `runs/<path>.out`, `.err`, `.summary` | the final state and stderr |
| `runs/<path>/` | the node replies |

Profiles of `work batch start`, `done`, `review` and `brief` are in the session scratchpad, not kept.

## Paths

| # | Path | Batch | Got to | Wall time | Non-agent time, by command |
|---|---|---|---|---|---|
| 1 | build: two tasks built in parallel, finished, submitted, reviewed clean | batch-334 | **awaiting-merge**, outcome `done` (resume, build ×2, finish ×2, one submit, brief, review, conclude) | 206.9 s | review 185.0 s (whole suite: tests 121 s), done 2 × 9.5 s in parallel, brief 10.6 s, 10 routes 1.0 s |
| 2 | a finish refused three times | batch-335 | t1 `chore breaking` ×3, repaired ×2, **parked** with the r290 question naming the reason; t2 done; submitted, reviewed clean, **awaiting-merge**, outcome `done`. The parked item's commits are not in `batch-335` | 71.5 s | review 49.7 s, done 4 × 3.6 s, brief 7.8 s, park 0.6 s, 15 routes 1.6 s |
| 3 | a submit conflict on two tasks (both write `shared.txt`) | batch-336 | submit refused `conflicting kept change` (item:i1398, file); **only t2 repaired** (merge `batch-336-i1397`, prompt names the file and branch); t2 finished again; submitted; **awaiting-merge**, `done` | 153.6 s | 2 reviews 136.0 s (the refused one 66.4 s), done 3 × 3.8 s, brief 7.8 s, routes 1.3 s |
| 4 | two fix-now review rounds, then clean | batch-338 (try 1: batch-337) | review 1 f1, correct f1, submit, review 2 f2 (f1 answered fixed), correct f2, submit, review 3 clean, **awaiting-merge**, `done`. Try 1 stopped at the third conclude on a harness bug (the scripted reviewer answered f1 again) | 198.5 s | 3 reviews 170.8 s, 3 briefs 20.5 s, done 2 × 3.8 s, 20 routes 2.0 s |
| 5 | park on an implementer's question | batch-339 | t2's build refused with its question, **i1402 parked with the implementer's own question** (D26 gone); t1 finished, submitted, **awaiting-merge**, `done` | 64.1 s | review 50.9 s, brief 7.9 s, done 3.6 s, park 0.6 s |
| 6 | abandon (both implementers ask) | batch-340 | both parked with their questions, **abandoned**, run outcome `refused`, reason `batch abandoned` (D13 gone) | 2.5 s | 2 parks 1.7 s (side by side), abandon 0.2 s |
| 7 | two tasks holding one merged uncited commit (seeded as the test seeds it) | batch-341 | **stopped**: t1's finish refused for its own uncited commit, with no reason; routed nowhere; t2 done; run refused `run ending with no exit` (R1, R3) | 4.7 s | done 2 × 3.6 s |
| 7b | the same, the commit merged into both from a side branch | batch-343 | both finished; submit refused `kept change citing no item` (kept change:9fa52420a); routed nowhere; `run ending with no exit` (R4, R3) | 5.2 s | done 2 × 3.8 s, review 0.13 s |
| extra 8 | a finish refused by a failing test of the task | batch-344 | **stopped**: t1's `work batch done` refused `the tests ... failed`, with no reason; routed nowhere; `run ending with no exit` (R2, R3) | 5.1 s | done 2 × 3.7 s |
| extra | re-entering an in-review batch | batch-346 | brief, review, conclude, `done` (D12's in-review half gone) | 7.7 s | brief 6.5 s |
| extra | re-entering an awaiting-merge batch | batch-346 | the entry is routed nowhere, `run ending with no exit: batches.run` (R6) | 0.5 s | |

`work batch start` (not part of the run) took 19.3-19.7 s each. `work batch merged` took 1.2-1.7 s.

## R1: work batch done refuses a task's own commit that cites no item with no reason code, and no batches.run line repairs it, so the run ends with no exit

- **Path:** 7, seeded as `test_two_tasks_holding_one_merged_uncited_commit_repair_only_its_own` seeds it: `48fdf18f9`, a
  bare commit on `batch-341-i1405`, merged into `batch-341-i1406`.
- **Evidence:**
  - `work batch done batch-341 t1` was refused in 0.17 s.
  - Its one error has the whole message as its reason and no names: `{"reason": "work batch done: t1 i1405 ...: a commit
    on batch-341-i1405 cites no item (an `Item: i1405` line): 48fdf18f9 \"a bare commit citing no item\"", "names":
    []}`.
  - The route for `--from batches.finish --outcome refused` returned `requests: []`.
  - t2's finish was done, but its route also returned `[]`, since t1 is not done.
  - Final state: `{"outcome": "refused", "errors": [{"reason": "run ending with no exit", "names": ["batches.finish",
    "batches.finish"]}]}`.
- **Source:**
  - `batch_tasks.checked` raises `Refused(...)` for `unmergeable(...)` (r346's check) with no `reason=` and no `names=`.
    The `TOUCHING` refusal just below it has both.
  - batches has no refusal line for a finish whose own kept change cites no item.
  - `batch_route_build.REPAIRED` (r320-r324) has no entry for it.
  - r290 is registered for any reason, but its count is 1.
- **Also:** since i1377, path 7 as the in-memory test seeds it never reaches submit in the real shop: t1's own finish
  stops it. The test passes because `World.finish` does not refuse an uncited commit. The path r342 handles (only the
  task whose own kept change cites no item is repaired, at submit) is reachable only for a commit made on a task's own
  line after its finish.
- **Proposed fix:**
  - A refusal line: "While a task of an item in a batch is `running` and a kept change in the workspace of the task is
    the task's own and cites no item in the batch, if a session finishes the task, then the batches service shall
    refuse the request and name the kept change and the `kept change citing no item` reason". `checked` raises it
    with `reason=UNCITED, names=["kept change:<sha>"]`.
  - A repair line r32x like r320 for that reason, whose decision passes the kept change. The repair template's
    `kept` text already settles it.
  - `World.finish` in `batches_run_paths_testing` refuses as the real check does, or path 7 seeds the commit after
    t1's finish.

## R2: A finish refused because the task's tests fail has no reason code and no repair line, so a real implementer's failing scenario ends the run

- **Path:** extra 8, batch-344. i1409's build committed `fixture/p8/test_a.py` (`assert False`), which is in its chore
  files and is run by the test command.
- **Evidence:**
  - `work batch done batch-344 t1` was refused with the reason `work batch done: t1 i1409 ...: the tests `python3 -m
    pytest ... fixture` failed in .shop/worktrees/batch-344-t1/shopfloor (exit 1):\n...F ... FAILURES ...`, and no
    names.
  - The route returned `[]`, and the run ended `run ending with no exit: batches.finish, batches.finish`.
  - The repair the template would have sent ("Failed tests: ...") was never requested.
- **Source:**
  - `batch_tasks.tests_pass` raises `Refused` without `reason=` or the failed ids. `batch_rerun` keeps them under
    `<batch>-<task>`, but the refusal does not name them.
  - batches has repair lines only for `chore breaking`, `file outside the chore`, `kept change touching a feature`,
    `Python file adding a layout path` and `Python file exceeding the size limit` (r320-r324). None covers a breaking
    scenario of a running task.
  - The submit side has `breaking scenario` with r344/r345.
  - It is D10 again, one step earlier.
  - With real agents, this is the refusal a requirement-line item will meet most: every scenario that is not green
    yet.
- **Proposed fix:**
  - A refusal line "if a session finishes the task, then the batches service shall refuse the request and name each
    scenario that breaks and the `breaking scenario` reason". `tests_pass` raises `reason="breaking scenario"`,
    `names=["scenario:<id>", ...]`.
  - A repair line "While a task has at most two refused finishes, if the batches service refuses the request to
    finish the task with the `breaking scenario` reason, then the driver shall repair the task", whose decision passes
    the scenarios' files. `prompt_failed` already reads `scenario:` names.

## R3: A refused node run whose registered transitions all decline is routed to nothing, so the run ends "run ending with no exit" and loses the refusal's reason

- **Path:** 7, 7b, 8 (and R6's entry).
- **Evidence:**
  - Each of those runs ends with only `{"reason": "run ending with no exit", "names": ["batches.finish", ...]}`. The
    finish's or submit's reason and names are in no part of the run's refusal.
  - Contrast path 4's try 1. There, `reviews.conclude` refused has no registered transition, so the route refused:
    `graph node outcome no graph transition takes` naming `graph node:reviews.conclude`, `operation outcome:refused`
    and `replied reason:...`.
- **Source:**
  - `batch_route` returns `requests: []` when decisions exist for (node, outcome) but every one returns None. For
    `batches.finish refused`, r290 is registered with no reason, so every refusal "has" a transition.
  - It refuses only when no decision is registered.
  - `langgraph_runtime.ended` names only the nodes.
  - A `done` outcome that leads nowhere is legitimate (a finish waiting for another task). A refused one is not.
- **Proposed fix:** the route refuses a node run whose outcome is `refused` or `failed` when no next request and no
  exit holds (a reason like `graph node outcome no graph transition holds`), naming the node, the outcome and the
  reply's reasons and names, as it does when none is registered. Then graph-runner r8 refuses the run with them.

## R4: A submit refused for a kept change citing no item that no task has on its own line is routed to nothing (r342 and r339 read only a task's own kept change)

- **Path:** 7b, batch-343.
- **Evidence:**
  - `9fa52420a`, made on `side-batch-343` from the fork point and merged into both task branches, each merge citing
    its item.
  - Both finishes were done (r346: not the task's own).
  - `work batch review` was refused in 0.13 s: `kept change citing no item`, `kept change:9fa52420a`.
  - The route returned `[]`, and the run ended `run ending with no exit: batches.submit`.
- **Source:**
  - r342 ("only the task whose own kept change cites no item is repaired") and r339 (park its item at the third
    refusal) both read `batch_queries.uncited` (the tasks whose own first-parent line holds it).
  - The two checks read "cites no item" differently: `work batch review` refuses any kept change citing no item in
    the batch's branches, while `work batch done` and r342 read a task's own.
  - So the refusal can stand while no line holds. This is D24's class, from the other side.
  - A real agent makes this state by merging another branch that was itself built from an uncited base or a side
    branch (cherry-picking from an earlier branch, as the build prompt invites: "Notes on the item may name an earlier
    branch to cherry-pick from").
- **Proposed fix:** a line for the kept change no task owns: repair the task whose merge brought it in (the earliest
  in task order), with the kept change. At the third refusal, park its item. Or end the run refused, naming the kept
  change, as r345 does for a breaking scenario outside every item. One of the two, so that every `kept change citing
  no item` refusal holds a line.

## R5: test_batches_run_paths' stub of work batch done refuses nothing but the queued refusals, so its path 7 passes where the real shop stops

- **Path:** 7 (with R1).
- **Evidence:**
  - The in-memory test passes: `World.finish` pops only `refusals[tid]`.
  - The real `work batch done` refuses the seeded commit first, as above.
  - The same stub hides R2: no failing-test refusal is ever made.
- **Source:** `tests/scripts/batches_run_paths_testing.py`, `World.finish`.
- **Proposed fix:** `World.finish` runs the real checks it can (`batch_commits.unmergeable` on the task's branch)
  before the queued refusals. Add a path for a finish refused by a breaking scenario, once R2's line exists.

## R6: A run of an awaiting-merge batch is routed nowhere and ends "run ending with no exit"

- **Path:** extra, batch-346 once awaiting merge.
- **Evidence:** the route for `--from batches.run` returned `requests: []`, and the run ended `refused: run ending with
  no exit: batches.run`, in 0.5 s. The same holds for a merged or abandoned batch.
- **Source:** batches r325 (building, then resume) and r326 (in review, then brief) are the only entry lines. This is
  D12's other half.
- **Proposed fix:** an entry line for an awaiting-merge batch that ends the run done (nothing is left to drive). For a
  merged or abandoned one, an entry line that refuses the run naming the batch's status.

## R7: work batch review spends 40-65 s outside its tests: batch_merge.is_owned recomputes the owned paths, a git call each, for every path in the repository

- **Path:** every submit. Paths 2-5 took 41.7-71.2 s a submit with a 4 s test run. A conflict refusal (path 3) took
  66.4 s before refusing.
- **Evidence:** a cProfile of `work batch review batch-346` (two one-file chore tasks), 108 s under the profiler:

  | Function | Cumulative time | Calls |
  |---|---|---|
  | `batch_merge.is_owned` | 94.0 s | 37,235 |
  | `owned_paths` | 93.5 s | 37,235 |
  | `batch_git.git` | 44.2 s | 37,287 (git subprocesses) |
  | `batch_merge.placed` | 42.5 s (`rev-parse --show-prefix` each time) | |
  | `layout.located` / `plugin_home.in_tree` | 23.6 / 28.8 s | |

  - By caller, the time splits into `_merge_all` → `_ours` 62 s (686 paths × 2 merges) and `batch_rebuild.taken`
    32.5 s.
  - The tests took 3.7 s.
  - `spec_apply.apply` in the rebuild took 7.9 s.
- **Source:** `batch_merge.is_owned(tree, path, owned)` calls `owned_paths(tree)` (layout lookup plus `git rev-parse
  --show-prefix`) for every path of `ls-tree -r` / `ls-files`, in `_ours`, `batch_rebuild.taken` and `clashes`.
- **Proposed fix:** compute `owned_paths(tree)` once per `_ours` / `taken` / `clashes` call and pass it in. The check
  is then a set or prefix test, which should take a submit's non-test time from about 45-65 s to a few seconds
  (directive-11).

## R8: spec compile --target langgraph reports no gap for operation outcomes that have no transition, contrary to decision 0193

- **Path:** compile, path 4's try 1, and R1-R4, R6.
- **Evidence:**
  - The compile returned with `errors: []`, `notices: []`.
  - The registered decisions (`batch_route_build.DECISIONS`) have no transition for: `batches.resume refused`,
    `batches.brief refused`, `batches.submit` broken, `reviews.review` refused or failed, `reviews.conclude refused`
    (met in path 4's try 1), `batches.park refused`, `batches.abandon refused`, any agent's `failed`, or the reasons
    in R1, R2 and R4.
  - Decision 0193: "A graph's lines are complete as a graph: an outcome with no transition, a join with no line, is a
    gap the compile reports."
- **Source:** the compile checks wiring against the lines, not each node's declared outcomes and refusal reasons
  against the transitions leaving it. Refusals with no reason code (R1, R2) cannot be checked at all.
- **Proposed fix:** the compile lists each (node, outcome, reason) its operation declares that no transition line
  takes as a gap notice. Each refusal of a command a graph node binds then needs a reason code. A gap may be closed by
  a line that says the run is refused with it.

## Met, not defects

- **Prompt nits.**
  - The finish-repair prompt always says "refused it" with an empty `{times}`, and "Failed tests: []" for a chore
    refusal.
  - Its request carries `kept change` but no `batch brief`, so " The batch brief is ..." is never added.
  - The correct prompt says "item i1399's task branch", though its request holds `branch`.
- **The `work` entry.** The compiled `PROGRAMS` run `plugin/scripts/work`, which prints `work: now 'shop work'; 'work'
  goes in the next release` on every call. That is cli.toml's `[programs]`, which shaped b633 covers. The program
  breaks the release `work` goes.
- **Directives read twice.** `work directives --hook` runs twice per run (the two builds start at once, before the
  cache is set): 0.09 s.
- **No graph contract in the repository.** The compile needs `spec/adapters/graph.toml`, which the repository does not
  hold. A real run has no checked-in node binding or grants (`permission_mode`, `allowed_tools`), and it needs them
  for headless `claude -p`.
- **A refused conclude stops the run.** `reviews.conclude` refused (a findings file out of form) ends the run with no
  retry of the review. That is parity with `workflows/batch.js`, which throws too. It is listed in R8 as a gap.
- **Batch picking after an abandon.** An abandoned batch's items go back to `ready`, and the next `work batch start`
  picks them with the new ones (batch-342 had three tasks, all `pending`). The harness withdrew stopped paths' items.
- **No race seen.** No two submits ran at once. Joined finishes in one superstep make one plain edge, and finishes in
  different supersteps are routed against the batch each finish committed.
- **Fixed since the first run.** D1-D8, D11, D13, D16, D18-D21, D24-D26 and D28 did not recur.

## Where the non-agent time went (directive-11)

The program costs nearly nothing:
- `work batch route` runs once per node run at 0.09-0.14 s, 6-20 times a run, at most 2.0 s a run.
- Agents (scripted) take 0.01-0.11 s each.

Every second of wall time is shop's own:

| Command | Time each | What it spends it on |
|---|---|---|
| `work batch review` (submit) | 185 s with the whole suite (tests 121 s); 41.7-71.2 s with a 4 s test | Outside tests, about 90% is R7's per-path `is_owned` (37k git calls), then the rebuild's spec apply about 8 s. Path 4: 3 submits = 171 of 199 s. Path 3: 2 submits = 136 of 154 s |
| `work batch start` (before the run) | 19.3-19.7 s for two chore items | 36 of 38.6 s (profiled) in `batch_applied._wave`: each item's spec apply, check and scenario lay in a worker process, even for chore items with no lines |
| `work batch brief` | 6.3-10.6 s | 6.6 of 7.6 s running the five `[review] checks` side by side (`batch_brief._all`), then patches |
| `work batch done` | 3.5-4.0 s (9.5 s with the whole suite reachable) | The task's tests 2.5 s, plus a `batch_serial` count of them 0.8 s |
| `work batch park` | 0.6 s (1.1 s when two run at once, the lock) | |
| `work batch reviewed` | 0.2 s | |
| `work batch resume` | 0.17 s | |
| `work batch abandon` | 0.17 s | |
| `work batch merged` | 1.2-1.7 s | |

Agent cost: $0 (scripted).

---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-09-i1265-run-2-the-compiled-batches-run-program-built-both-tasks-and-stopped-at-submit-s-conflict
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-09
---

# i1265 run 2: the compiled batches.run program built both tasks and stopped at submit's conflict

## Side by side (run 2, i1275 and i1328, both from a0576a853)

| | Usual workflow (batch.js, batch-313) | Compiled batches.run program (clone) |
|---|---|---|
| Got to | merged, PR 335 | stopped at batches.submit (conflicting kept change), no review |
| Cost | $2.00 | $2.44 (builds $1.44 + $1.00) |
| Wall time | 11 min 39 s (building 6 min 59 s, review 4 min 24 s) | 318 s up to the refusal |
| Reviews | 2: f1 fix now (exec in the cmp2 test, ruff S102), fixed; f2 observation (i1331) | none |
| Change | both items, chore check and r139 passing, size limit kept | both tasks built and finished on their branches; i1328 left tests/scenarios/requested.py at 301 lines, which work batch done let through |
| The conflict on plugin/CHANGELOG.md | advance returned fix task t2, settled by its implementer | r273's repair transition took the outcome but its condition did not hold (KeyError on the conflicts with atom offline), so the run ended without an outcome |

Reading: the program now builds tasks in parallel at about the usual cost of a build, which is what run 1 could not do. It still cannot get past a refusal that needs a repair, because its reads, its forwarding and its condition evaluation do not reach the things the repair lines name. The comparison does not hold up yet, so i1271 (migration research) still waits. The program side's defects are filed as items under epic-2.

The program side's own report follows.

# i1265 run 2, program side: the compiled `batches.run` program building batch-313 (i1275, i1328)

## Outcome in short

The program built both tasks in parallel and finished both. It then stopped at `batches.submit`, where `work batch review` was refused with `conflicting kept change`: both tasks added a line to `plugin/CHANGELOG.md`.

- r273, the repair transition for that refusal, could not take the run on. With run A's reader its condition was false, and the program ended at `__end__` with no outcome of `batches.run`.
- With the reader fixed, r273's condition makes the program raise `KeyError: 'object'` (checked offline).
- The one rerun (run B) was refused at once: `fan-out with no read object: implementers.build, every task`, because a batch whose tasks are `done` has nothing to build.

So no review ran, no pull request was made (the gh stub saw only `auth status`), and the batch stays `building` with t1 and t2 `done`.

**Cost and time:**

| | Wall time | Cost |
|---|---|---|
| Run A | 318.4 s | $2.4396 |
| Run B | 2.2 s | $0 |
| `work batch start` (before the runs) | 27 s | — |

## Setup

- **Clone:** a fresh clone at `/home/vscode/shopsystem-bdd/shopfloor/.shop/scratch/i1265-run2`, context folder `.../i1265-run2/shopfloor`.
  - Its origin is a fresh bare repository, `/home/vscode/shopsystem-bdd/shopfloor/.shop/scratch/i1265-run2-remote.git`, given `a0576a853` as `main` by `git push` from the main checkout. That push changed nothing in the main checkout.
  - Its local git identity is the main checkout's (David Stenglein, dave@missingmass.io).
  - Every shop command ran from the clone's own `plugin/scripts`. Nothing was pushed to GitHub.
  - The run 1 clone (`.shop/scratch/i1265-program`) was left as it was.
- **Tools:** LangGraph 1.3.0, Claude Code 2.1.341, Python 3.11.
- **Environment:** `GH_TOKEN` unset. `SHOPSYSTEM_WORK_GH="python3 <clone>/shopfloor/.shop/scratch/i1265-run2/gh_stub.py"`, which logs to `gh_calls.jsonl` and answers `pr create` with `https://example.invalid/local/pull/1`.
- **Batch base:** the contract and model edits were applied only to compile, then removed. The program embeds everything it runs, so the batch's base is exactly `a0576a853`, as in the usual workflow's batch.
- **Batch:** `work batch start` (no item arguments: i1275 and i1328 were the only ready items) made batch-313 in 27 s:
  - t1: i1275 (a chore), branch `batch-313-i1275`.
  - t2: i1328 (drafting r139), branch `batch-313-i1328`.
  - Brief: `.shop/worktrees/batch-313-driver/brief.md`.
- **Scratch files:** all in the clone's `shopfloor/.shop/scratch/i1265-run2/` (git ignores it):

  | File | What it is |
  |---|---|
  | `graph-nodes.toml` | the node bindings alone |
  | `graph-S.toml` | contract S: reads on the shop's command |
  | `graph-R.toml` | contract R: run A's |
  | `graph-R2.toml` | contract R2: run B's |
  | `execution-run-task.patch` | the model workaround |
  | `compile-*.json` | each compile's output |
  | `program_S.py`, `program-run-a.py`, `program.py` | the compiled programs (`program.py` is R2's) |
  | `reads-run-a.py`, `reads.py` | the reader, as run A used it and as fixed |
  | `timed.py` | the timing harness |
  | `gh_stub.py` | the gh stand-in |
  | `run-a.*`, `run-b.*` | each run's log, final state and stderr |
  | `start.out` | `work batch start`'s output |

- **The harness:** `timed.py` is run 1's, updated for `run_agent(agent, prompt, timeout, grants, keep)`. It logs each script, read and agent call with its wall time, and each `claude -p` result in full. It changes nothing the program does.

## The graph.toml that compiled (R2; run A used R, the same without `[reads.file]`)

```toml
[nodes."batches.resume"]
command = "work batch resume"
[nodes."batches.finish"]
command = "work batch done batch-313"   # the batch spelled here: cli.toml declares finish(task) only
[nodes."batches.park"]
command = "work batch park batch-313 --question=parked-by-the-program"   # likewise, and park needs --question
[nodes."batches.submit"]
command = "work batch review"
[nodes."batches.brief"]
command = "work batch brief"
[nodes."batches.abandon"]
command = "work batch abandon"
[nodes."reviews.conclude"]
command = "work batch reviewed"

[nodes."implementers.build"]        # implementers.repair and implementers.correct: the same
agent = "shopfloor:batch-implementer"
permission_mode = "dontAsk"
allowed_tools = ["Read", "Edit", "Write", "Glob", "Grep", "Bash(python3:*)", "Bash(git:*)", "Bash(pytest:*)",
  "Bash(cd:*)", "Bash(ls:*)", "Bash(cat:*)", "Bash(grep:*)", "Bash(find:*)", "Bash(head:*)", "Bash(tail:*)",
  "Bash(wc:*)", "Bash(sed:*)", "Bash(diff:*)", "Bash(echo:*)", "Bash(pwd)"]
[nodes."reviews.review"]
agent = "shopfloor:pr-reviewer"
permission_mode = "dontAsk"
allowed_tools = ["Read", "Glob", "Grep"]

# Each read: operation = "batches.monitor", command = ".shop/scratch/i1265-run2/reads.py <kind>", no reply_path
[reads.batch]            supplies = ["batch.status"]
[reads.task]             supplies = ["task.of", "task.status"]
[reads.item]             supplies = ["item.in", "item.status"]
[reads.workspace]        supplies = ["workspace.of"]
[reads."kept change"]    supplies = ["kept change.cites", "kept change.in", "kept change.touches", "kept change.conflicts with"]
[reads."proposed change"] supplies = ["proposed change.of"]
[reads."review finding"] supplies = ["review finding.on", "review finding.status", "review finding.triage"]
[reads."refused finish"] supplies = ["refused finish.of"]
[reads.reason]           supplies = ["reason.of"]
[reads.file]             supplies = ["file.holds"]          # R2 only
```

(The reads are written in shorthand above. The file in scratch, `graph-R2.toml`, has each as a full table.)

**The reader, `reads.py`:**
- **How it is called:** `python3 reads.py <kind> --json <batch> <task>`. It prints a shop envelope whose content is a list of objects in model form.
- **Its sources:**
  - `work batch status --json` for the batch, tasks, items, workspaces and the proposed change.
  - `work batch next --json`'s `review findings` for review findings.
  - `git log`/`git show --relative` on each task branch for kept changes (`cites` from `Item:` trailers).
  - The count `work batch advance` keeps in `<git common dir>/shopsystem-bdd/refused/` for refused finishes and reasons.
- **Objects that carry extra attributes:**
  - A task: `of = [batch, item]`, plus `item` and `batch`.
  - A workspace: `of = [task, batch]` (R2).
  - A kept change: `conflicts with` from the shop's `batch_merge.clashes` (`git merge-tree`) (R2).
  - A file: one for each file a kept change touches (R2).
- **Run A's reader** (`reads-run-a.py`) always gave `conflicts with = []` and a workspace's `of = task`.

## Compile refusals and their fixes

1. **No contract:** `operation with no node binding: batches.park, batches.finish, implementers.build, batches.submit, reviews.conclude, batches.abandon, implementers.repair, batches.resume, batches.brief, reviews.review, implementers.correct`.
   - Fixed by the `[nodes]` above, with grants on the agent nodes.
2. **With nodes:** `shared referent the operation does not take: batches#r289, task, batches#r290`.
   - The graph target refuses the same on `main` (`spec compile --operation batches.run`).
   - r289 and r290 (i1330, batch-312) bind a `task` in their While box that their trigger names too, and `batches.run(batch)` takes no task.
   - There is no contract fix. **I changed the spec in scratch:** `spec/modules/execution.md` `operation run(batch) …` became `operation run(batch, task) …`, applied only to compile and never committed.
   - So the run has to name one task (`"task": "t1"` in run A, `"t2"` in run B), and r289/r290 always count that task's refused finishes, not the one whose finish was refused.
3. **With nodes and model change:** `model attribute with no read binding: batch.status, task.of, task.status, item.in, item.status, workspace.of, kept change.cites, kept change.in, kept change.touches, kept change.conflicts with, proposed change.of, review finding.on, review finding.status, review finding.triage, refused finish.of, reason.of`.
   - **Contract S** bound each read to the shop's own `work batch status`, with reply paths (`batch`, `batch.tasks`, `batch.items`; paths that do not exist for the rest). It compiled. Checked offline against batch-313 with no node run, it fails two ways:
     - **As the program runs it:** the read command is given every id the run names (`work batch status --json batch-313 t1`). `work batch status` refuses that as `bad usage`, and the program takes the refused reply as no objects. Every kind reads empty and nothing is reported broken.
     - **Given the batch alone:** broken, `read object without a model attribute the read binding supplies: reads.task, {"branch": …, "item": "i1275", "status": "pending", "task": "t1"}, task.of`. A task has no `id` and no `of`, an item no `in`. No shop command returns workspaces, kept changes, findings with `on`, or refused finishes at all.
   - **Contract R** bound the reads to the reader. It compiled and ran as run A.
   - **Contract R2** added `[reads.file]` after run A, because r273's box ranges over a `file` that no read returned. The compile does not ask for it, since no file attribute is read. R2 compiled and ran as run B.
4. **Not a refusal, but a contract workaround:** `batches.finish` and `batches.park` have the batch written into their command. The compiled node parameters come from cli.toml's `parameters`, which declare only `task` (positional 2) for finish and only `item` for park. Without the workaround a finish runs `work batch done --json t1`, which is bad usage.

## Run A, node by node (`timed.py run-a.jsonl`, inputs `{"batch": "batch-313", "task": "t1", "batch brief": <driver brief>}`)

`--arguments` were given only for nodes that take no read object: resume, submit, brief, conclude and abandon each get `[batch-313]`.

| # | Node | Takes | Outcome | Wall time | Cost | Tokens (in / out / cache read / cache write), turns |
|---|---|---|---|---|---|---|
| 0 | batches.run (entry, runs nothing) | — | — | — | 0 | — |
| 1 | batches.resume `work batch resume batch-313` | — | done (t1, t2 running) | 0.4 s | 0 | — |
| — | reads after resume (r263 fan-out) | 9 reads | returned | ≈2 s | 0 | — |
| 2a | implementers.build, batch-implementer (Opus 5.5) | t1 i1275 | done | 182.7 s | $1.4410 | 66 / 19,732 / 1,879,524 / 83,773; 59 turns |
| 2b | implementers.build, batch-implementer (Opus 5.5) | t2 i1328 | done | 136.4 s | $0.9986 | 76 / 12,058 / 1,369,969 / 60,392; 55 turns |
| 3a | batches.finish `work batch done batch-313 t1` (r264 forwards the task) | t1 | done | 25.2 s | 0 | — |
| 3b | batches.finish `work batch done batch-313 t2` | t2 | done | 42.4 s | 0 | — |
| — | reads after finish (r265, r289, r290) | — | returned; r265 holds | ≈3 s | 0 | — |
| 4 | batches.submit `work batch review batch-313` (once, not twice) | t2's task object (forwarded) | refused: conflicting kept change | 85.6 s | 0 | — |
| — | reads after submit (r272, r273) | — | r272 false; r273 false (`conflicts with` empty, no file read) | ≈1 s | 0 | — |
| — | router | — | no edge, so `__end__` | — | — | — |

- **Fan-out:** both builds started 3.5 s into the run, side by side, in one superstep, so the step took as long as the slower (182.7 s). The two finishes likewise ran side by side from +186.2 s.
- **Whole run:** 318.4 s and $2.4396 (agents only). 36 reads took 9.1 s in all.
- **Grants:** the agents worked within them. The permission denials were:
  - commands chained with `;` (`cat …brief.md; cd … && git log`);
  - any command with an inline variable (`PYTHONPATH=… python3 -m pytest -p work_items …`, `env PYTHONPATH=…`).

  The t2 agent says it ran the scenarios without the brief's `-p work_items` plugin, with `--runxfail`, instead.
- **Where it ended:** the program printed its final state with no `outcome`. Its last node was `batches.submit refused conflicting kept change`. The trace runs: run, resume, build ×2, finish ×2, submit. It was not refused: a transition (r273) took the outcome, but its condition did not hold, and the router then goes to `__end__` silently.
- **What `work batch next` would have done:** it names the step as `fix task t2`, with the file `plugin/CHANGELOG.md` and the merge branch `batch-313-i1275`: "batch-313-i1275 merged into batch-313-i1328 with plugin/CHANGELOG.md settled".

## After run A: the contract fix, the offline check, and run B

- **The fix (R2):** the reader now computes `conflicts with` and gives a workspace's `of` as `[task, batch]`, and `[reads.file]` was added.
- **Offline check with R2's program** (no node run, inputs batch-313 and t2):
  - r272: false.
  - r273: **raises `KeyError('object')`**. The runtime's `atom` reads a state atom's roles as `subject` and `object` only, and r273's `conflict(subject: x1, with: x5)` has `with`. The exception is not a `Refusal`, so a run reaching it crashes with a traceback.
  - r263's fan-out: no task, because both are `done`.
  - r265: true.
- **Run B** (`run-b.jsonl`, contract R2, inputs task `t2`, plus `batches.finish: ["t2"]`):
  - Nodes: batches.run, then batches.resume `done` (0.1 s).
  - Then refused: `fan-out with no read object: implementers.build, every task`, with the node runs and cost $0 in the refusal.
  - Whole run: 2.2 s, $0.
  - It was the one rerun. A run that got past it would crash at r273 as the offline check shows, so I did not reset the batch's task statuses by hand to go further.

## The change it produced

**The batch branch:** `batch-313` holds no task merge, since submit was refused before merging, so `git diff --stat a0576a853 batch-313` is empty. Local `main` (pushed to the bare remote) has the start, resume and two done commits.

**t1, i1275, branch `batch-313-i1275`:**
- **Commits:**
  - `9d49142cb` the requirement lines (lay).
  - `98f190e4b` "A program checks and evaluates a comparison of two things' values (cmp2) in a While condition".
- **`git diff --stat a0576a853 batch-313-i1275`:** 7 files, +195 −59.
  - `spec_program.py` (42), `spec_program_runtime.py` (44, shrunk), `spec_program_source.py` (6).
  - New `spec_program_runtime_compare.py` (59) and `tests/scripts/test_spec_program_cmp2.py` (94).
  - `code-map.md` (4), `CHANGELOG.md` (5).
- **Chore check** (`python3 -m pytest -q -p no:cacheprovider tests/scripts/test_spec_program_cmp2.py tests/scripts/test_spec_program.py tests/scripts/test_spec_program_runtime.py`, in the t1 worktree): **30 passed**. `tools size --limit 300`: passed.

**t2, i1328, branch `batch-313-i1328`:**
- **Commits:**
  - `9ad04bf0f` the requirement lines (lay).
  - `ffb71455f` "work chore replaces the chore of a ready item that holds one (drafting r139)".
- **`git diff --stat a0576a853 batch-313-i1328`:** 8 files, +40 −5.
  - `backlog_chore.py` (7), `tests/scenarios/readiness_handlers_work_chore.py` (2), `tests/scenarios/requested.py` (1).
  - `CHANGELOG.md` (3).
  - The lay's `features/drafting.feature`, `grammar/corpus/spec/drafting.md`, `spec/adapters/cli.toml` and `spec/capabilities/drafting.md`.
- **Checks:** the r139 scenario (`tests/scenarios/test_drafting.py -k 139`) passes. **But `tools size --limit 300` fails:** `tests/scenarios/requested.py` went from 300 to 301 lines. `work batch done` passed the task anyway. The review would have been the first check to catch it.

**Review:** none ran, so there are no findings.

**Left in the clone:** batch-313 `building`, t1 and t2 `done`, items `in-batch`, no pull request. `gh_calls.jsonl` holds only `auth status`.

## Defects met, each with a proposed fix (as backlog item titles)

1. **Model:** batches r289 and r290 bind a `task` that `batches.run(batch)` does not take, so `spec compile --operation batches.run` refuses on main, with the graph target as well as langgraph.
   - Proposed: "batches r289 and r290 reach the task through what the run's request names, or the program binds a shared referent to the object the forwarding node run took, so spec compile of batches.run is not refused".
   - Also: "a test compiles batches.run with the graph and langgraph targets, so a line that breaks the run's graph fails its batch". This is the second time a new batches line has broken it (run 1: r268/r275).
2. **Shop / contract:** no shop command returns the things batches.run's conditions read in their model form. Tasks have no `id`/`of`, items no `in`, and there is nothing at all for workspace, kept change, proposed change, a review finding's `on`, refused finish or reason. i1320's reply path cannot reach what is not there, so a reader of the experiment's own was still needed.
   - Proposed: "work batch status --json gives a batch's things in their model form (an id and each attribute and relation word batches' lines read), so graph.toml's read bindings name the shop's own command".
3. **Runtime (reads):** a read binding's command is given every id the run's request names, whatever its operation takes, so `work batch status batch-313 t1` is bad usage. A read whose command is refused is taken as no objects, never broken, and every condition silently reads false.
   - Proposed: "A read binding's command is given only the things its operation takes, and a read whose command is refused or broken fails the run as broken rather than reading no objects".
4. **cli.toml / program:** `batches.finish` (finish(task)) and `batches.park` (park(item)) are bound to commands that also need the batch, and park needs `--question`. The node's parameters come only from cli.toml's declared ones, so a finish run spells `work batch done --json t1`.
   - Proposed: "cli.toml binds batches.finish and batches.park with the batch their commands take, and park's question from the reply it parks on, so a program's node run spells a command the CLI accepts".
   - The workaround here was the batch written into the node's command.
5. **Runtime (forwarding):** a forwarding transition sends the object the node run it leaves took, whatever the forwarded referent's kind. r265 forwards the batch but sent t2's task object to submit, and r259 forwards the item but sends the task. Submit got `batch-313` only because the reader's task object had a `batch` attribute.
   - Proposed: "A forwarding transition passes the object of the forwarded referent's kind, related to the object its node run took, not that object itself".
6. **Runtime (conditions):** `atom` evaluates a state verb only with the roles `subject` and `object`. r273's `conflict(subject, with)` raises `KeyError: 'object'` and crashes the program.
   - Proposed: "A program evaluates a state atom by the roles its verb's frame names (conflicts with), so r273's condition is evaluated instead of raising KeyError".
7. **Compile:** a While referent whose kind no read binding returns (r273's `file`) is not refused, and its box can then never hold.
   - Proposed: "spec compile with the langgraph target refuses a condition's referent whose kind no read binding returns, naming it, as it refuses an unread model attribute".
8. **Runtime (routing):** a reply whose outcome a transition takes, but whose condition does not hold, ends the run at `__end__` with no outcome of `batches.run`. Run A ended so after `submit refused: conflicting kept change`.
   - Proposed: "A node reply no transition takes once its conditions are read refuses the run, naming the node and the outcome, as an outcome no transition takes does".
9. **Graph:** `batches.run` cannot carry on a batch whose tasks are already built. After resume, r263's fan-out over `running` tasks is the only way on, so a rerun is refused with `fan-out with no read object`.
   - Proposed: "batches.run carries a resumed batch on from where it stands (a batch whose tasks are done goes on to submit), so a rerun of a half-run batch is not refused at its fan-out".
10. **Shop:** refused finishes are counted only by `work batch advance` (`batch_refusals.count`), never by `work batch done`, so in a program r289 always reads zero refusals and r290 never holds. Repair after repair would loop until LangGraph's recursion limit.
    - Proposed: "work batch done keeps the count of a task's refused finishes, so r289 and r290 read it in any driver".
11. **Grants / brief:** in `dontAsk`, the implementer was denied `;`-chained commands and every command with an inline variable. The brief's test command (`PYTHONPATH=… python3 -m pytest -p work_items …`) is one of those, so it ran the scenarios another way.
    - Proposed: "The batch brief's test commands need no inline variable (a shop command runs the scenarios with the work_items plugin), so an agent granted Bash(python3:*) runs them as the brief says".
12. **Prompts, found by reading the compiled program (not reached):**
    - r272/r273 forward no task, so `implementers.repair` would be prompted with the run's named task and no file or branch.
    - r286 has no fan-out over the open findings, so `implementers.correct` would be prompted with no finding.
    - Proposed: "r272, r273 and r286 forward or fan out the task, file, branch and finding their agent is to act on, so repair and correct are prompted with them".
13. **Shop, about the change:** `work batch done` set t2 done although its commit pushed `tests/scenarios/requested.py` over the 300-line limit (301).
    - Proposed: "work batch done refuses a task whose change pushes a tracked Python file over the size limit, naming it".

Defects 1–9 and 12 are the program's or its spec's; 10, 11 and 13 are the shop's or the brief's, and they matter to any driver.

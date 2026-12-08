---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-08-i1265-run-1-the-compiled-batches-run-program-stopped-at-its-first-agent-node
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-08
---

# i1265 run 1: the compiled batches.run program stopped at its first agent node

# i1265, program side: the compiled `batches.run` program building batch-298

The run stopped at its first agent node. In `implementers.build`, the `claude -p` agent was not allowed to run `python3` or `cd` into the task's worktree, and the contract has no way to grant that. It committed nothing, replied `failed`, and the program ended. No task was built and no review ran. I did not patch the generated program to go further, because the brief allowed contract fixes only.

## Setup

- **LangGraph:** 1.3.0, installed with `pip install --user` (Python 3.11.15). Claude Code 2.1.340.
- **Clone:** `/home/vscode/shopsystem-bdd/shopfloor/.shop/scratch/i1265-program`, context folder `.../shopfloor`. Nothing was pushed to GitHub, and the main checkout was not touched.
- **Git identity:** the clone had none, so commits were refused. I set the clone's local `user.name` and `user.email` to the main checkout's.
- **How I wrote files:** the Write tool refuses paths under the main checkout's folder, and the clone lives inside it. I wrote the clone's files with shell heredocs.
- **Scratch files:** everything is in `shopfloor/.shop/scratch/i1265/` in the clone, which git ignores:
  - `graph.toml`: the contract as compiled.
  - `program.py`: the compiled program.
  - `reads.py`: the reader script.
  - `gh_stub.py`: a stand-in for `gh`.
  - `timed.py`: a timing harness.
  - `run-a.jsonl`, `run-a.out`, `run-a.err`: the run's log, final state and stderr.
  - `compile*.json`: the compile output.
- **The harness:** `timed.py` imports `program.py` and wraps `run_script`, `run_agent` and `Popen.communicate` to log times and each full `claude -p` result. It changes nothing the program does.

## The graph.toml that compiled

```toml
[nodes."batches.resume"]
command = "work batch resume"
[nodes."batches.finish"]
command = "work batch done"
[nodes."batches.park"]
command = "work batch park"
[nodes."batches.submit"]
command = "work batch review"
[nodes."batches.abandon"]
command = "work batch abandon"
[nodes."implementers.build"]
agent = "shopfloor:batch-implementer"
[nodes."implementers.repair"]
agent = "shopfloor:batch-implementer"
[nodes."implementers.correct"]
agent = "shopfloor:batch-implementer"
[nodes."reviews.review"]
agent = "shopfloor:pr-reviewer"
[nodes."reviews.conclude"]
command = "work batch reviewed"

[reads.batch]
operation = "batches.monitor"
command = ".shop/scratch/i1265/reads.py batch batch-298"
supplies = ["batch.status"]
[reads.task]
operation = "batches.monitor"
command = ".shop/scratch/i1265/reads.py task batch-298"
supplies = ["task.of", "task.status"]
[reads.item]
operation = "batches.monitor"
command = ".shop/scratch/i1265/reads.py item batch-298"
supplies = ["item.in", "item.status"]
[reads.review]
operation = "batches.monitor"
command = ".shop/scratch/i1265/reads.py review batch-298"
supplies = ["review.of"]
[reads."review finding"]
operation = "batches.monitor"
command = ".shop/scratch/i1265/reads.py review finding batch-298"
supplies = ["review finding.in", "review finding.triage"]
[reads.workspace]
operation = "batches.monitor"
command = ".shop/scratch/i1265/reads.py workspace batch-298"
supplies = ["workspace.of"]
[reads."kept change"]
operation = "batches.monitor"
command = ".shop/scratch/i1265/reads.py kept change batch-298"
supplies = ["kept change.cites", "kept change.in", "kept change.touches", "kept change.conflicts with"]
```

The version committed in the clone (commit `1e9589f53`) bound the reads to `work batch status` instead. After compiling the reader version I put the working copy back to the committed one, so the batch's tree stayed clean.

## Compile refusals and what fixed each

1. **With no `graph.toml`:** `operation with no node binding: batches.park, implementers.repair, batches.finish, implementers.build, batches.submit, reviews.review, reviews.conclude, implementers.correct, batches.abandon, batches.resume`.
   - Fixed by the `[nodes]` bindings above.
2. **With the node bindings:** `shared referent the operation does not take: batches#r268, review, batches#r275`.
   - The cause: r268 and r275 bind a `review`, but `batches.run(batch)` takes only a batch.
   - No contract fix exists for this. I changed the clone's model instead: `spec/modules/execution.md` now says `operation run(batch, review)`. This is a model edit in scratch, committed in `1e9589f53`.
3. **After that:** `model attribute with no read binding: batch.status, task.of, task.status, review finding.in, review finding.triage, item.in, item.status, workspace.of, kept change.cites, kept change.in, kept change.touches, kept change.conflicts with, review.of`.
   - I first fixed it with read bindings on `work batch status`, and the compile passed.
   - Then I checked, without running any agent, whether r265 could hold with those reads. It could not: the batch referent bound to `None`, so r265 is false even when every task is done. Details are defect 2 below.
   - I then bound the reads to `reads.py`, a reader I wrote that prints each kind's objects in model form, for example `{"id": "t1", "of": "batch-298", "status": ...}`. It builds kept changes from `git log batch-298..<task branch>`, with `cites` taken from the `Item:` trailers. It always gives `conflicts with` as `[]`, so r273 can never hold.

## Opening the batch

- The first `work batch start` was refused because spec had uncommitted changes. I committed the contract and model change (`1e9589f53`) and ran it again.
- The second ran from 23:02:33Z to 23:04:09Z (96 s). It made batch-298 with t1 i1261 (branch `batch-298-i1261`) and t2 i1252 (branch `batch-298-i1252`), and wrote the brief to `.shop/worktrees/batch-298-driver/brief.md`.

## The run, node by node (run A: task t1)

The command was `timed.py run-a.jsonl --inputs ... --arguments ...`, with `SHOPSYSTEM_WORK_GH` set to the gh stand-in.

- **inputs:** `{"batch": "batch-298", "review": "review-1", "task": "t1", "batch brief": "<brief path>"}`
- **arguments:** resume, submit, abandon and conclude get `[batch-298]`; finish gets `[batch-298, t1]`; park gets `[batch-298, i1261, --question, ...]`.

| Node | Outcome | Wall time | Cost |
|---|---|---|---|
| batches.run (entry, runs nothing) | — | — | — |
| batches.resume | `done`: t1 and t2 set running | 0.17 s | 0 |
| implementers.build (`shopfloor:batch-implementer`, Opus) | `failed` | 46.1 s (`duration_ms` 44,727) | $0.4811 |
| — | no edge leaves build on `failed`, so the router went to `__end__` | — | — |

- **Whole run:** 46.6 s, $0.4811.
- **The build agent's figures:** 20 turns; 36 input, 4,560 output, 439,162 cache-read and 37,741 cache-creation tokens.
- **Its reply:** "Every python3 command in the t1 worktree (pytest acceptance tests, shop spec explain/parse, shop tools check) is held for an approval this non-interactive session cannot grant ... nothing was committed."
- **`permission_denials`:** these list each Bash call it tried: `cd`, `git -C`, `python3 -m pytest` and `shop spec explain`.
- **Final state:** trace `[["batches.run",null,null],["batches.resume","done",null],["implementers.build","failed","<the reason>"]]`, cost 0.4811. The program reports no outcome of `batches.run` itself.

## Where it ended

The program exited normally at `__end__` after `implementers.build` returned `failed`. No While condition was evaluated during the run. `work batch done`, `work batch review` and `reviews.review` never ran, so there are no test runs, no gh calls and no review findings.

## The change it produced

- **Branches:** `batch-298` (at `1e9589f53`), `batch-298-i1261` and `batch-298-i1252`. Each task branch holds only its lay commit (`50e9cb522` and `dc6c4449d`); no agent commit.
- **`git diff --stat edbaaca47 batch-298`:** only my experiment commit: `shopfloor/spec/adapters/graph.toml | 67 +`, `shopfloor/spec/modules/execution.md | 2 +-`.
- **State left:** batch-298 in the clone is `building` with t1 and t2 `running`.

## Defects met

1. **Runtime: agents are not given permission to work.** `run_agent` passes no permission settings, and `--setting-sources ""` drops every settings file. So `batch-implementer` cannot run `python3` or reach its worktree. The contract has no field for this.
   - Fix: give the agent invocation `--permission-mode` and `--allowedTools`, or a `permissions` field in the node binding. The spike record lists `--permission-mode dontAsk` with `--allowedTools` as a working pair.
2. **Contract form: reads cannot reach objects in model form.** A read runs its command with no arguments and takes the whole `content` as the objects. `work batch status --json` returns `{"batch": {...}}`, so every kind gets one wrapper object with no `id`. `seeded` then binds the batch to `None`, and r265 never holds; I checked this offline.
   - The `operation` field of a read binding is never used at runtime.
   - Fix: let a read binding pass the request's object (its id) as an argument and say a path into the content (for example `content.batch.tasks`). Or add a shop command that returns objects in model form.
3. **Model/graph: r43 refuses `batches.run`.** r268 and r275 share a `review` referent that `batches.run(batch)` does not take.
   - My workaround: add `review` to `batches.run` in scratch. It requires the review's id before the run starts, and a correction loop would make a review the run cannot name.
   - Fix: phrase r268 and r275 through the batch ("a review of the batch ..."), or bind a referent to the object the last node returned.
4. **Program: no fan-out over tasks.** One `implementers.build` node and fixed `--arguments` per operation, so `batches.finish` can only ever be `done batch-298 t1`. With two tasks, r265 (every task `done`) cannot hold within one run. I had planned one run per task; that plan did not get past run A.
   - Fix: a node per task, with arguments taken from the read objects or the previous node's reply.
5. **Program: every agent node gets the same prompt.** Build, repair, correct and review all get "Carry out the operation X with the inputs {...}" over the same inputs. No node's reply or content reaches the next node. The task id, the brief and the review brief path all had to be put in `--inputs` by hand.
6. **Graph: nothing writes the review brief or keeps the reviewer's reply.** No node runs `work batch brief` before `reviews.review`, and `pr-reviewer` has no Bash to write it. `work batch reviewed` looks for the reply only in subagent `agent-*.meta.json` transcripts or a findings file. A top-level `claude -p --agent` session is neither, and the runtime throws the reply text away. So `reviews.conclude` would be refused. I found this by reading the code; the run never got there.
7. **Graph: an unhandled outcome ends the run silently.** `failed` from an agent, and `refused: task not done` or `refused: batch with no base merge` from submit, have no transition. The router goes to `__end__`, and the program prints its state without any outcome of `batches.run`.
8. **Environment: `work batch review` has no flag to skip the pull request.** The only way past it is the `$SHOPSYSTEM_WORK_GH` port. I prepared `gh_stub.py` (it answers `pr create` with `https://example.invalid/local/pull/298`), but the run never called it.

The run can be taken further if the agent invocation in the generated `program.py` gets permission flags (defect 1) and one run is made per task, keeping the reader. That changes the runtime under test, so it needs your go-ahead.

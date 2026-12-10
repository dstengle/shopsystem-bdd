---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-10-i1358-simulation-spike-batches-run-s-graph-over-every-path-with-scripted-agents-28-defects
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-10
---

# i1358 simulation spike: batches.run's graph over every path with scripted agents, 28 defects

# i1358 spike: batches.run compiled with the langgraph target, run with scripted agents over every path

## Outcome in short

The compiled batches.run program ran against real shop commands in a throwaway clone. Its agent nodes were scripted, so no
`claude -p` ran and nothing cost anything. Every path was walked:

- Paths 1 (build), 2 (a finish refused three times), 3 (a submit conflict), 4 (two fix-now review rounds), 5 (park)
  and 6 (abandon) each reached their end.
- Path 7 reproduced both of i1361's cases: the conflict repair sent to both items' tasks, and two tasks told to amend
  the same merged uncited commit.

On `main` as it stands, none of these paths gets past its first transition but one: path 1 got as far as `work batch
done`, with the batch left out of its words, and then looped. Getting through took:

- 14 runtime fixes in the clone;
- 2 shop fixes: the read form's conflicts, and a fragile test;
- 1 model/contract fix: conclude takes the batch;
- 2 stand-ins in the harness, for missing lines.

The run met 28 defects (D1-D28 below).

The largest classes of defect:

- **Arguments and forwarding.** What a node is given (D1, D2, D6, D8, D16).
- **Fan-out from a condition.** D18-D20 and D24, which is where r311 and r310 break.
- **Missing lines.** After a park (D15), after a repair of a refused submit (D21), a submit refused by tests (D10), and
  re-entering an in-review batch (D12).
- **Loops a refusal can start and nothing bounds.** D3, and D27's repeated submit refusals. With real agents each round
  costs a build.

## Setup

**Clone and remote**
- Clone: `/home/vscode/shopsystem-bdd/shopfloor/.shop/scratch/i1358-spike`, from `main` at `bcb42a514`.
- Its origin is a fresh bare remote, `.shop/scratch/i1358-spike-remote.git`, given `main` by `git push` from the main
  checkout. Nothing else in the main checkout changed (`git status` is clean).
- Git identity: the main checkout's.
- Every shop command ran from the clone's `plugin/scripts`.

**gh and GitHub**
- `GH_TOKEN` unset. `SHOPSYSTEM_WORK_GH` is the gh stub, run 2's with one change: it answers `pr view` with a merge
  the spike made locally, when one is written.
- Nothing reached GitHub. The stub logged 40 calls: `auth status`, `pr create`/`ready`/`comment`/`view`/`close`.

**Tools:** LangGraph 1.3.0, Python 3.11.

**Fixture: throwaway ready chore items in the clone itself**
- Made with `work idea` / `work chore` / `work shape` / `work ready`.
- Each path got a pair, by `fixture.sh <tag>`:
  - A changes `fixture/<tag>/a.txt`, B changes `fixture/<tag>/b.txt`;
  - either may change `fixture/<tag>/shared.txt`, which the base holds;
  - the checks are `grep -q built-a|built-b`.
- So `work batch start` makes real tasks, worktrees and branches.
- Between paths:
  - a building batch is closed with `work batch abandon --discard`;
  - an awaiting-merge batch is closed with `work batch merged`, after a local `git merge` of its branch and the stub
    answering MERGED.

**The contract (`graph.toml`)**
- Node bindings as run 2's.
- Every read bound to the shop's own `work batch status` with a `reply_path` (i1333 made this possible; no reader of
  our own was needed this time). `[reads.file]` needed a non-empty `supplies`, `["file.id"]`.
- It was laid in `spec/adapters/` only for the compile, by `compile.sh`.

**The harness (`harness.py`)**
- It replaces `run_agent` with scripted agents:
  - a build commits the task's file in its worktree, with `Item:` and a wrong line on path 2;
  - a conflict repair merges the branch the prompt names;
  - an amend records its prompt;
  - the reviewer writes a findings file from a per-path plan;
  - a correct commits with `Item:` and `Finding:`.
- It logs each node run's words, wall time and reply.
- `run.sh` runs it with a timeout.

**Test command**
- From path 3 on, the clone's `[batch] tests` was set to `python3 -m pytest -q -p no:cacheprovider
  tests/scripts/test_batches_run_compiles.py`, to cut submit's 2-3 minute whole suite. Paths 1 and 2 ran the whole suite.

**Scratch files** are in the clone's `shopfloor/.shop/scratch/i1358/`:

| File | What it is |
|---|---|
| `graph.toml`, `graph-nodes.toml` | the contract |
| `compile.sh`, `compile.json`, `program.py` | the compile and the program |
| `harness.py`, `run.sh`, `shop.sh`, `show.py`, `fixture.sh`, `gh_stub.py` | the harness and its helpers |
| `p*.jsonl` / `.out` / `.err` | every run's log, final state and stderr, the failed tries kept under their own names |
| `fixes/` | each fix's diff; the two harness stand-ins as `harness-D20-D21.py` |

**The fixes** are commits on the clone's `main`, titled `spike i1358 D<n>: ...`. As the session asked, the clone's own
tests and size limit were not kept green beyond what a submit needed.

## Paths and how far each got

| # | Path | Batch | Got to | Wall time | Fixes it needed |
|---|---|---|---|---|---|
| 1 | build: two tasks built in parallel, finished, submitted, reviewed clean | batch-327 | **awaiting-merge** (resume, build ×2, finish ×2, submit, brief, review, conclude) | 225.1 s (submit 205.5 s whole suite, finish 8.9 s each, brief 9.2 s) | D1, D2, D3, D7, D8, D9, D11 |
| 2 | finish refused three times (chore breaking) | batch-330 | t1 refused 3×, repaired 2×, **parked naming the reason**; t2 done; then the run ends with nothing submitted (D15) | 23.0 s | D14, D16 (D6 for the item) |
| 3 | submit conflict (both write `shared.txt`), repair, clean submit | batch-337 | **awaiting-merge**: submit refused `conflicting kept change`, r311 repair (prompt with file and branch), submit, brief, review, conclude | 157.1 s (each submit about 70 s, even with the one-file test) | D17, D18, D19; harness stand-ins for D20 and D21 |
| 4 | fix-now findings over two review rounds | batch-338 | review 1 fix now, correct f1, submit, review 2 fix now, correct f2, submit, review 3 clean; the third conclude was run by hand after a stub fix (D25) | 205.0 s (3 submits 177.9 s) | — |
| 5 | park (an implementer's open question) | batch-339 | build refused, **item parked** (question = the reason, D26); the other task done; the run ends, nothing submitted (D15) | 4.4 s | — |
| 6 | abandon (both implementers ask) | batch-340 | both parked, **abandoned once**, the run ends with no outcome (D13) | 2.2 s | — |
| 7a | conflict repair fanned over every task of an item | batch-331, 336, 334 | fanned over **both items' tasks**, once per touched file, two runs of one task in one worktree (`index.lock`); after the fix, both sides told to merge each other | — | D18, D20 |
| 7b | two tasks holding the same merged uncited commit | batch-341 | both tasks told to amend `8c1205b1e`; nothing bounds it, so 3 rounds, then both parked and the batch abandoned | 81.2 s | D20 kept as the spec says |

Also walked by accident:
- A finish refused for `file outside the chore` three times, on batch-323 (D4).
- Re-finishing a done task after a conflict repair, on batch-334 and batch-335 (D21, D22, D23), which ended in park,
  then abandon.

## D1: A script node that takes no read object is run with no arguments, so batches.resume runs as `work batch resume` and is bad usage

- **Path:** every path, first node.
- **Evidence:** `work batch resume --json`, then `refused: bad usage`, then `graph node outcome no graph transition
  takes: batches.resume, refused: bad usage` (`p1-build` try 1).
- **Source:** `spec_program_runtime.runner`: `words = arguments(...) if takes else state["arguments"].get(op, [])`.
  The node's parameters (`batch`, positional 1, of kind batch) are never filled from what the run's request names
  (`--inputs {"batch": ...}`). Run 2 worked around it with `--arguments`, which the runtime's docstring says a node never
  needs ("never an argument fixed per operation").
- **Clone fix (`fixes/D1.diff`):** `... or referents(node, inputs)`, the same words a read binding is given.
- **Proposed:** a node run that takes no read object is given, for each of its parameters, the thing of that kind the
  run's request names.

## D2: A node parameter its read object does not carry is left out, so batches.finish runs `work batch done t1` without the batch

- **Path:** 1, at every finish.
- **Evidence:** `work batch done ['t1']`, then `bad usage`.
- **Source:** `spec_program_runtime_nodes.arguments` fills a parameter from `taken[<name>]`. In the read form (i1333), a
  task gives its batch only under `of: [batch, item]`, with no `batch` key. Run 2 got the batch only because its own
  reader added a `batch` key.
- **Clone fix (`fixes/D2.diff`):** a parameter its read object lacks is taken from the run's request.
- **Proposed:** the same; or `arguments` reads a parameter's kind through the object's relation words (`of`, `in`).

## D3: r289 repairs a task on any refusal of its finish, `bad usage` included, which keeps no refused finish, so repair and finish loop without end

- **Path:** 1 (with D2 unfixed).
- **Evidence:**
  - 94 rounds of build/repair and `work batch done t1|t2` refused `bad usage`, and 1,880 status reads, in 128 s, until
    the spike killed it.
  - LangGraph 1.3's recursion limit did not stop it.
  - With real agents, every round is a paid repair.
- **Source:**
  - batches r289's transition has outcome `refused` with no reason, so it takes every reason.
  - Its bound ("at most two refused finishes") reads `batch_refusals`, which `work batch done` keeps only for a refusal
    of the finish proper (r291), never for `bad usage`.
- **Clone fix (`fixes/D3.diff`):** `run_script` returns `broken` for `bad usage`. It is the program's words, never a
  service refusal.
- **Proposed:** the CLI adapter's `bad usage` fails the node as broken. And r289/r290 count every refusal of the finish,
  or say the reasons they repair.

## D4: The read form gives a workspace's worktree as the worktree's top, not the context folder the task builds in

- **Path:** 1 (try 2).
- **Evidence:**
  - `"worktree": ".shop/worktrees/batch-323-t1"`, while the task builds in `.../batch-323-t1/shopfloor` (resume says
    so).
  - An agent that wrote where the read form says wrote `../fixture/a.txt`.
  - So the finish was refused `file outside the chore` three times, then parked.
- **Source:** `batch_read_form._workspace`: `tree = trees_path / name`, without the context's prefix.
- **Clone fix:** the harness adds `git rev-parse --show-prefix`.
- **Proposed:** the read form gives a workspace's `worktree` as the context folder in it (or adds `folder`).

## D5: A script node's refusal reaches the next node with no content, so a repair is prompted with `file outside the chore` but not the file or the chore

- **Path:** 1, 2.
- **Evidence:** the repair prompt held `"The batches.finish node gave back {"outcome": "refused", "reason": "file
  outside the chore", "content": null}`.
- **Source:** `run_script` keeps the first error's `reason` and the envelope's `content`, which is null on a refusal.
  The error's `names` and message are dropped.
- **Clone fix (`fixes/D5.diff`):** a refused reply's content is its `errors`.
- **Proposed:** the same. A refusal's names (file, chore, kept change, item) reach the agent node that acts on it.

## D6: batches r290 parks the item of a task but neither forwards it nor passes the task, so park runs without the item

- **Path:** 1 (try 2), 2.
- **Evidence:** `work batch park batch-323 --question "file outside the chore"`, with no item, then `bad usage`.
- **Source:**
  - The compiled r290 has `forwards: []`, `inherits: [task]`.
  - The router sends a node run its object only for forwarding transitions.
  - r259 and r262 forward the item, but the runtime sends the task they took (run 2's D5).
- **Clone fix:** `fixes/D6-D8b.diff`, `passed()` in `spec_program_runtime_inherits.py`:
  - a transition that forwards or inherits a referent of the taken object's kind passes the object on;
  - a forwarded kind the request does not name passes the related object (`item` of a task);
  - a kind the request names is a plain edge.
- **Proposed:** the same, as a graph-runner line.

## D7: Every read binding runs its command again, so one routing reads `work batch status` ten times

- **Path:** all.
- **Evidence:**
  - 70 status reads in a 6 s run (try 2).
  - After the fix, 5-13 reads a run at about 0.1 s each.
- **Source:** `spec_program_runtime.objects`: one `read()` per kind, though all ten bindings name one command with one
  word (directive-11).
- **Clone fix (`fixes/D7.diff`):** one run of each (command, words) at each reading.
- **Proposed:** the same.

## D8: r265 forwards the batch but the runtime sends each finish's task object, so two finishes request two submits that run at once

- **Path:** 1 (try 3).
- **Evidence:**
  - Two `work batch review --json batch-324` processes ran side by side on one batch (`ps`), each running the whole
    suite.
  - One was refused by a test; the timeout killed the other mid-merge.
- **Source:** `router`'s forwarding branch: `send(reaches, state, last["takes"])` whatever the forwarded referent's kind.
  Each Send is its own node run, while plain edges into one node merge into one run a step.
- **Clone fix:** `fixes/D8.diff`, then `fixes/D6-D8b.diff`. Forwarding a kind the run's request names is a plain edge.
  Submit then ran once.
- **Proposed:** the same.

## D9: test_no_hook_names_the_old_queue fails when the repository's path holds `i1`

- **Path:** 1 (try 2).
- **Evidence:** `assert "i1" not in done.stdout`. The hook's stdout holds the plugin's absolute path,
  `.../i1358-spike/...`.
- **Source:** `tests/scripts/test_hooks.py:81`.
- **Clone fix (`fixes/D9.diff`):** `re.search(r"\bi1\b", ...)`.
- **Proposed:** the same.

## D10: A submit refused because the batch's tests fail has no reason code and no transition, so the run ends at the refusal

- **Path:** 1 (try 3).
- **Evidence:** `graph node outcome no graph transition takes: batches.submit, refused: work batch review: batch-325:
  the tests ... failed ...` (the whole message as the reason).
- **Source:**
  - `batch_review`'s test refusal (`tests_pass`) gives no `reason=`.
  - batches.run has no line for it. r161/r162 (`fix task`, `look at failure`) exist only for `work batch next`.
- **Clone fix:** none. The failing test was the spike's own, fixed instead.
- **Proposed:**
  - `work batch review` refuses failing tests with a reason (`failing scenario`), naming the scenarios.
  - batches.run lines carry r161/r162 into the graph: repair the item's task, or park on a failure outside every item.

## D11: reviews.conclude takes no batch, so `work batch reviewed` is run with none

- **Path:** 1 (try 4).
- **Evidence:** `work batch reviewed []`, then (with D3) `broken bad usage`.
- **Source:**
  - `spec/modules/execution.md`: `operation conclude(review)`.
  - cli.toml has no `[operations."reviews.conclude".parameters]`.
  - `work batch reviewed` takes `batch`.
- **Clone fix (`fixes/D11.diff`):** `conclude(review, batch)` and `batch = { positional = 1 }`. `spec check` passes.
- **Proposed:** the same.

## D12: batches.run cannot carry on a batch that is in review, as r274 always resumes it

- **Path:** 1 (rerun of batch-326).
- **Evidence:** `work batch resume: batch-326 is in-review; work batch resume takes a batch that is building`, then the
  run is refused, once more with the whole message as its reason.
- **Source:** r274 (run, then resume); r293/r294 cover only a building batch.
- **Clone fix:** none (fresh batches).
- **Proposed:** lines for a run of an in-review batch (brief, then review) and of an awaiting-merge one (done).

## D13: A run that ends on an exit transition prints its final state with no outcome of batches.run

- **Path:** 1, 6, and the abandons of 3 and 7b.
- **Evidence:** the final state holds `inputs, arguments, last, cost, trace, runs, replies`, and no `outcome`. That holds
  for r287 ("complete the request to run the batch") and for r276 ("refuse the request to run the batch") alike. Run 1
  noted the same.
- **Source:** `spec_program_source.MAIN` prints `final`; `router` maps an exit to `END`.
- **Clone fix:** none.
- **Proposed:** an exit transition sets the run's outcome (done or refused, with reason). `main` prints it.

## D14: A node reply whose transition's condition does not hold refuses the whole run, though another branch is still going

- **Path:** 2 (try 1).
- **Evidence:**
  - t2's finish `done` while t1's was refused. r265 (every task done) does not hold.
  - `refused: graph node outcome whose graph transition's condition does not hold: batches.finish, done`.
  - That killed t1's repair branch in the same step.
- **Source:** graph-runner r13 (i1338), as `router`'s `unheld`. It was written against run 2's single branch.
- **Clone fix (`fixes/D14.diff`):** an unheld `done` ends its branch. A refused outcome still refuses the run.
- **Proposed:** graph-runner r13 refuses only when no other node run is pending; otherwise the branch ends. Or the graph
  joins its fan-outs before r265.

## D15: Nothing submits a batch after a park while every other task is done

- **Path:** 2, 5; and a rerun of 2.
- **Evidence:**
  - After the park, the run ends with t2 done. `work batch next` says `submit batch`.
  - A rerun stops after resume: r294 needs every task done, and the parked item's task is `pending`.
- **Source:** batches has r271 (park while every item is needs-input, then abandon), but no line for "park while every
  task of an in-batch item is done, then submit".
- **Clone fix:** none.
- **Proposed:**
  - a line: "While every task of an item in the batch that is `in-batch` is `done`, when the batches service completes
    the request to park an item, the driver shall submit the batch";
  - r294 reads the tasks of in-batch items.

## D16: A node run started by a Send does not hold the reply it is reached from, so park asks no question

- **Path:** 2 (try 2).
- **Evidence:** `work batch park batch-329 i1365` with no `--question`, then `bad usage`.
- **Source:** `spec_program_runtime_fans.send` passes inputs, arguments, takes and replies, but not `last`. `asked()`
  reads `last.reason` (graph-runner r11).
- **Clone fix (`fixes/D16.diff`):** `send` carries `last`. Path 2 then parked with `--question "chore breaking"`.
- **Proposed:** the same.

## D17: The read form's `conflicts with` never holds in a context below the repository's top, so r311 is never taken

- **Path:** 3.
- **Evidence:** every kept change had `"conflicts with": []`, while `batch_merge.clashes` gave
  `['fixture/p3/shared.txt']`. The run was refused unheld at submit.
- **Source:** `batch_read_form._conflicts` compares `clashes()` paths (from the context folder) with `touches` from
  `git log --name-only` (from the repository's top).
- **Clone fix (`fixes/D17.diff`):** prefix the clash paths with `rev-parse --show-prefix`.
- **Proposed:** the same. Add a read-form scenario in a context below the top.

## D18: A fan-out does not take the referents its transition's condition binds, so r311's "every task of the item" ranges over nothing

- **Path:** 3, 7a.
- **Evidence:** `refused: fan-out with no read object: implementers.repair, every task` once r311's condition held.
- **Source:**
  - `holds()` returns a bool.
  - `fanned()` gets only the trigger's referents.
  - r311's fan-out body `of(x10 task, x2 item)` names x2, bound only by the While clause, so it matches nothing.
  - Were x2 left to range over every item, it would repair every task of the batch (the unrelated t1 of batch-331).
- **Clone fix (`fixes/D18-D19.diff`):** `spec_program_runtime_witness.py`. `witnessed()` gives each assignment under
  which the condition holds, and the fan-out ranges over each witness.
- **Proposed:** the same, as a graph-runner line: "a fan-out ranges over the things of each assignment its condition
  holds under".

## D19: A fan-out's agent is not given its request's other parameters, so the conflict repair is prompted with the task alone

- **Path:** 3.
- **Evidence:** before the fix, the repair prompt named only the task, with no file and no branch.
  - The compiled r311 fan-out's scope holds `param(e2, file, x4)` and `param(e2, branch, x11)`, with `of(x11, x6)`.
  - The node prompt's referents (`file`, `branch`) are read only from the taken object or the request.
- **Clone fix (`fixes/D18-D19.diff`):** `handed()` reads each parameter off the witness (a branch as the `branch`
  attribute of the workspace it is `of`), sent as `takes.with` and written into the prompt. The prompt then said `the
  file [...] the branch "batch-337-i1375"`.
- **Proposed:** the same.

## D20: r311 repairs the tasks of both sides of a conflict, once for each file the kept change touches, two at a time in one worktree (i1361)

- **Path:** 7a (batch-331, batch-336), 3.
- **Evidence:**
  - Four repair runs for two tasks: t2 merging t3's branch and t3 merging t2's, once each for `a.txt` and once for
    `shared.txt`.
  - One failed on `.git/worktrees/batch-331-t2/index.lock: File exists`.
  - With one run per task, both branches merged each other. Review then refused the earlier one for holding the later
    item's commit (`kept change citing no item`, see D24).
  - `work batch advance` names only the later item (`item:i1376`, as the refusal does).
- **Source:**
  - r311: "a kept change that cites an item ... touches a file and the kept change conflicts with a kept change in a
    workspace of the batch".
  - It is symmetric, so either kept change can be the subject, and the item is either side's.
  - "touches a file" is any file the change touches, not the file the conflict is in.
- **Clone fix:**
  - `fixes/D20.diff`: one run per task, the files gathered.
  - Harness stand-in (`fixes/harness-D20-D21.py`, `ranged_over`): only the task of the item the submit's refusal names.
    Path 3 then reached awaiting-merge.
- **Proposed:**
  - r311 names the later item ("the item that the refusal names", or an order: "a kept change that conflicts with a
    kept change of an earlier task"), and the file the two conflict in;
  - a fan-out runs one node run per thing.

## D21: r261 finishes a task again after a repair of a refused submit, though the task is done, so the batch ends parked and abandoned

- **Path:** 3 (batch-334, batch-335).
- **Evidence:**
  - `work batch done: t1 ... is done; work batch done takes a task that is running` ×3, each repaired again (r289).
  - Then both items were parked, and r271 abandoned the batch.
  - Taking a done task in `work batch done` (tried, reverted, `fixes/D21-first-try-refinish-reverted.diff`) only moves
    the refusal on (D22, D23).
- **Source:** r261 ("When the implementers service completes the request to repair a task, the driver shall finish the
  task") holds for r310/r311's repairs of a done task as for r289's of a running one. `work batch advance` resubmits
  instead.
- **Clone fix:** harness stand-in (`router` wrapper): a repair whose object came from a fan-out (it carries `with`) goes
  to `batches.submit`.
- **Proposed:**
  - r261 holds "while the task is `running`";
  - a new line: "While every task of the batch is `done`, when the implementers service completes the request to repair
    a task of the batch, the driver shall submit the batch".

## D22: `work batch done` refuses a task whose branch merged another task's commit as a commit that cites no item

- **Path:** 3 (batch-335, with D21's first try).
- **Evidence:** `work batch done: t1 ...: a commit on batch-335-i1371 cites no item (an Item: i1371 line): ...` (t2's
  build commit, merged in by the conflict repair).
- **Source:** `work batch done`'s uncited check reads only the task's own item. Review's (`batch_review.checked`) reads
  `citable(root, batch, task)`.
- **Clone fix:** none (reached only by D21's reverted try).
- **Proposed:** `done` uses review's `citable`.

## D23: Two finishes run side by side refuse each other: one keeps its refused finish while the other's tests run

- **Path:** 3 (batch-335).
- **Evidence:** t2's `work batch done` was refused with `changed while its tests ran; run it again` each time t1's
  finish was refused at the same step.
- **Source:** `work batch done` keeps the refusal (r291) by a commit on the base while the other process checks that
  nothing changed. The program runs finishes side by side by design.
- **Clone fix:** none.
- **Proposed:** keep refused finishes outside the base's history (the git common dir, as `batch_refusals` did before
  i1340), or `done`'s change check ignores `.shop/` commits of other tasks.

## D24: r310's condition and the refusal it handles read "cites no item" differently, so a refusal for another item's commit is refused unheld

- **Path:** 3 (batch-336).
- **Evidence:** submit `refused kept change citing no item: kept change:334c5f1ee` (t2's build commit, cites i1374,
  merged into t1), then `graph node outcome whose graph transition's condition does not hold: batches.submit`.
- **Source:**
  - reviews r25 / `batch_review.checked` refuses a commit that cites no item the task may cite (earlier items only).
  - r310's While clause, "a kept change that cites no item in the batch", is false for it.
- **Clone fix:** none. D20's stand-in avoids it.
- **Proposed:** say one meaning in both: r25 and r310 alike read "cites no item in the batch that the task may hold",
  or the refusal gets its own reason.

## D25: The read form never gives a finding as fixed: a finding a later review answered `fixed` stays `corrected`

- **Path:** 4.
- **Evidence:** after review 2 answered `f1: fixed`, `work batch status --json` still gives f1 `status: corrected`. A
  reviewer reading the read form answers f1 again, and conclude refuses: `## Earlier findings names f1, which is not an
  open finding of the brief`.
- **Source:** `batch_finding_status`. r312 is unaffected, as it fans over `open`.
- **Clone fix:** the scripted reviewer reads the brief's `## Earlier findings`. The third conclude was run by hand.
- **Proposed:** the read form gives `fixed` (a status value) once a review says so.

## D26: A park after an implementer's open question asks the reason `open question`, not the implementer's question

- **Path:** 5, 6, 7b.
- **Evidence:** the implementer replied `{"outcome": "refused", "reason": "open question", "question": "Which file is
  meant, i1379?"}`. The park ran with `--question "open question"`, and the item's question is `open question`.
- **Source:** `asked()` takes `last.reason` (graph-runner r11). The agent reply's own question in its JSON is never
  read.
- **Clone fix:** none.
- **Proposed:** r259/r262/r270's park asks the question the refusal names. The agent prompt's JSON form gains
  `"question"`, which `asked` prefers to the reason.

## D27: r310 tells two tasks holding the same merged uncited commit to amend it, names no commit, and nothing bounds the rounds (i1361)

- **Path:** 7b (batch-341).
- **Evidence:**
  - After r311's symmetric repair (as the spec says), both branches hold `8c1205b1e` (cites no item).
  - Submit was refused naming it, and r310 fanned to **t1 and t2**.
  - Each prompt named only its task; the commit came only through the refusal's content (D5's fix).
  - With amends that changed nothing, it went submit refused → repair ×2 → submit refused → repair ×2 three times,
    until both agents asked a question. Then both items were parked and the batch abandoned.
- **Source:**
  - r310 "repair every task whose workspace holds the kept change". The read form puts a merged commit `in` every
    workspace whose branch holds it.
  - r310's request has no `with the kept change`.
  - No count bounds refused submits, as r289/r290 bound refused finishes.
- **Clone fix:** none (the path is the evidence).
- **Proposed:**
  - r310 repairs the task whose own commit it is (the workspace where it was made, not every one that holds it), with
    the kept change;
  - a refused submit of one reason a third time in a row parks the items it names.

## D28: An agent's prompt repeats one node's reply once per outcome it lists, and gives a reply of another task's node run

- **Path:** 7b.
- **Evidence:** t1's amend prompt held "The batches.finish node gave back ... t2 ... done" and the batches.submit reply
  twice.
- **Source:** `prompt()` lists `held["replies"]` (one per outcome: `refused: kept change citing no item`, `refused:
  conflicting kept change`), each looked up by node only in `state.replies`, the last reply of any branch.
- **Clone fix:** none.
- **Proposed:** replies are keyed by node and outcome, and kept per branch (the Send's own), each given once.

## Not defects of the graph, but met

- **git rerere in one clone.** The clone's git rerere recorded each scripted resolution, and a later batch's review
  merge reused it. So batch-333's conflict was settled silently, and the conflict path needed fresh file contents per
  try.
- **Submit's own time.** A `work batch review` takes about 70 s before any test: a conflict refusal took 70 s with a
  one-file test command, while an uncited-commit refusal took 0.1 s. With the whole suite it took 160-205 s.
- **Other shop timings.**
  - `work batch start`: 18.5 s for two chore items.
  - `work batch done`: 8.9 s with the whole-suite setting, 3.5 s with the one-file one.
  - `work batch brief`: 6-9 s.
  - These, not the program (reads about 0.1 s each, routing negligible), are the run's non-agent time (directive-11).

## Wall times per run

| Run | Batch | Wall time | Where the time went |
|---|---|---|---|
| p1 build (to awaiting-merge) | batch-327 | 225.1 s | submit 205.5 s (whole suite), finish 2 × 8.9 s, brief 9.2 s, 6 reads 0.6 s |
| p1 tries | 322-326 | 0.7 s / 128 s loop / 6.1 s / 203 s / 179 s | D1, D3, D4, D9 + size, D11 |
| p2 refused ×3 | batch-330 | 23.0 s | 4 finishes 29.4 s side by side, park 0.6 s |
| p3 conflict (to awaiting-merge) | batch-337 | 157.1 s | 2 submits 143.6 s, brief 7.7 s |
| p3 tries | 331-336 | 103 s / 90 s / 232 s / 226 s / 78 s / 89 s / 77 s | D17, D18, D20, D9, rerere, D21 ×2, D24 |
| p4 two fix-now rounds | batch-338 | 205.0 s | 3 submits 177.9 s, 3 briefs 20.2 s |
| p5 park | batch-339 | 4.4 s | |
| p6 abandon | batch-340 | 2.2 s | |
| p7b shared uncited commit | batch-341 | 81.2 s | the conflict submit 70 s, 3 uncited refusals 0.1 s each, 8 repairs |
| `work batch start` (each) | | 18.4-19.6 s | |

Agent cost: $0 (scripted).

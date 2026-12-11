---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1265-run-6-batches-run-with-real-agents-on-i1430-and-b918-after-0-69-0-both-built-the-run-refused-at-submit-because-the-spec-rebuild-relays-a-new-operation-s-default-cli-table-over-the-look-at-s-fix
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1265 run 6: batches.run with real agents on i1430 and b918 after 0.69.0: both built, the run refused at submit because the spec rebuild relays a new operation's default CLI table over the look-at's fix

# i1265 run 6, program side: the compiled `batches.run` with real agents on i1430 and b918, after release 0.69.0

## Outcome in short

The program built both tasks in parallel with real `claude -p` agents. Both builds were done and both finishes passed.
The first whole-suite submit was refused as `breaking scenario`. The test that broke was
`tests/scripts/test_adapter_cli_check.py::test_the_contract_of_this_repository_is_held`, a test of no item. It failed
because `spec/adapters/cli.toml` had `drafting.remove graph line` (the operation i1430's model lines add) bound to a
command `work remove graph line` with options `--graph-line` and `--item`. No such command exists.

That table is not anyone's choice. i1430 holds no `### cli adapter` block, so the lay gave the new operation the
default table that `work line --expose` writes (b489). t1's implementer built the operation as
`work line <item> --remove-graph`. It saw the mismatch, said so in its reply, left `cli.toml` alone ("the item file is
not mine to edit") and replied done.

The route then sent an implementer to look at the failure (r376). The look-at fixed `cli.toml` in the batch's workspace
(commit `b0ab917d3`) and the contract test passed there. The second submit rebuilt the specification from the base
with the items (commit `de0d8c4a1`), which laid the default table again over the fix. The failed test, run alone first,
failed in 2.55 s. Two refused submits in a row end the run refused (r373).

The one re-entry the brief allows (run 6b) went straight to submit and was refused the same way in 17.3 s. It ended
refused with no look-at, since r373 already held.

So the run reached no review and no `awaiting-merge`. batch-349 stays `building`, with both tasks done and the
workspace at `b0ab917d3`. No pull request was made: the gh stub saw only `auth status`. Wall time was 627.6 s + 18.7 s.
Agent cost was $2.48. This is X1.

## Setup (run 3/4/5's method)

**Base and repositories**
- Base: `main` at `8df8c16a3` exactly.
- Bare remote: `shopfloor/.shop/scratch/i1265-run6-remote.git`, given `main` by `git push <remote>
  8df8c16a3…:refs/heads/main` from the main checkout, with its HEAD set to `refs/heads/main`.
- Clone: `shopfloor/.shop/scratch/i1265-run6`, with the main checkout's git identity. Its only `ready` items were i1430
  and b918.

**Environment**
- `GH_TOKEN` was unset and `SHOPSYSTEM_WORK_GH` was the harness's `gh_stub.py`.
- The agents were real (claude-opus-5-5). `python3` was the system interpreter (3.11.15).

**Harness:** `shopfloor/.shop/scratch/i1265-run6-harness/` is run 5's `start.py`, `compile.py`, `run.py`, `gh_stub.py`,
`summarize.py`, `loadlog.py` and `bashcalls.py`. They were copied (copy only) and their clone paths pointed at run 6.
The program and the shop were not changed.

**Batch:** `work batch start` (42.2 s) made batch-349:
- t1: i1430 (drafting r141, r142, r143), branch `batch-349-i1430`.
- t2: b918 (a chore: `batch_close.py`, `test_batch_parked.py`), branch `batch-349-b918`.

**Compile** (`shop spec compile --target langgraph --operation batches.run --json`, straight from the clone):
- Returned in 0.9 s with `errors: []`. `program.py` is 605 lines.
- Notices: `reviews.review: failed` has no member requirement that handles it. `batches.submit: refused: task not done`
  and `batches.submit: refused: batch with no base merge` have no replied reason. Run 5's notice `reviews.conclude:
  refused: reply outside the findings form` is gone: i1428 gave it its transition.

**Test command:** the clone's default, the whole suite.

**Load average** (1-minute, the main session idle):
- Builds: 1.4 to 9.6.
- t1's finish: 8.6 down to 1.9.
- Submit 1 (whole suite, 150 s): 1.6, rising to 29.5 at 537 s, then 18.0 at its end. The 5-minute average peaked at 13.2.
- Submit 2 (17 s): 11.2 to 9.1.

## The run, node by node (run 6: `python3 run.py run6 batch-349`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.48 | route from `batches.run` | resume | 0.14 |
| 0.62 | `batches.resume` | done | 0.19 |
| 0.81 | route | build t1, build t2 | 0.10 |
| 0.91 | `work directives --hook` ×2 | done | 0.10, 0.11 |
| 1.01 | `implementers.build` t2 b918 | done, commit `201e405d5` | 60.87 |
| 1.02 | `implementers.build` t1 i1430 | done, commit `6f9b89f10` (its reply names the `cli.toml` mismatch) | 233.44 |
| 61.89 | route from t2's build | finish t2 | 0.11 |
| **62.00** | `batches.finish` t2 | done | 23.98 |
| 85.98 | route from t2's finish | (nothing: t1 not done) | 0.11 |
| 234.46 | route from t1's build | finish t1 | 0.14 |
| 234.60 | `batches.finish` t1 | done | **199.70** |
| 434.30 | route | submit | 0.09 |
| 434.39 | `batches.submit` (whole suite: 1 failed, 5156 passed in 123 s) | **refused: breaking scenario** (`test_the_contract_of_this_repository_is_held`) | 149.94 |
| 584.34 | route | `implementers.look at` (r376) | 0.47 |
| 584.81 | `implementers.look at` | done: `cli.toml` fixed in the workspace, commit `b0ab917d3` | 24.99 |
| 609.79 | route | submit (r371) | 0.14 |
| 609.94 | `batches.submit` | **refused: breaking scenario**: the spec rebuilt (`de0d8c4a1`) laid the default table again; the failed test run alone failed in 2.55 s | 17.24 |
| 627.18 | route | **ends refused** (r373: two refused submits in a row) | 0.45 |

Wall time was 627.6 s.

### Run 6b: the re-entry (`python3 run.py run6b batch-349`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.50 | route from `batches.run` | resume | 0.13 |
| 0.64 | `batches.resume` | done | 0.12 |
| 0.76 | route | submit | 0.13 |
| 0.89 | `batches.submit` | **refused: breaking scenario** (the same) | 17.27 |
| 18.16 | route | **ends refused** (r373) | 0.49 |

Wall time was 18.7 s.

### Shop commands' time

| command | run 6 | run 6b |
|---|---|---|
| review (submit) | 2, 167.18 s (149.94 + 17.24) | 1, 17.27 s |
| done (finish) | 2, 223.68 s (23.98, 199.70) | - |
| route | 9, 1.75 s | 3, 0.75 s |
| directives | 2, 0.21 s | - |
| resume | 1, 0.19 s | 1, 0.12 s |
| **total** | **393.0 s** | **18.1 s** |

Outside the runs, `work batch start` took 42.2 s and the compile 0.9 s.

## Agents

| agent | node | wall (s) | cost | turns | input | cache-create | cache-read | output | denials |
|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t2 b918 | 60.9 | $0.3989 | 20 | 26 | 29,051 | 275,476 | 5,567 | 0 |
| batch-implementer | build t1 i1430 | 233.4 | $1.8330 | 70 | 84 | 101,049 | 2,799,227 | 23,220 | 0 |
| batch-implementer | look at (submit 1's failure) | 25.0 | $0.2510 | 10 | 14 | 21,782 | 143,367 | 2,401 | 0 |
| **total** | | 319.3 agent-s | **$2.4829** | 100 | 124 | 151,882 | 3,218,070 | 31,188 | **0** |

No pr-reviewer ran.

## The change (against base `8df8c16a3`)

- **`batch-349`** (the workspace, at `b0ab917d3`: both tasks merged, the changelog entries, the look-at's `cli.toml`
  fix): 14 files, +301 −10.
- **`batch-349-i1430`** (t1): 12 files, +279 −8. It holds `backlog_graph.py` (+54), `backlog_reword.py`, the new
  `tests/scenarios/drafting_handlers_graph_remove.py` (106 lines), the code map, `commands.md`, and the lay's
  spec/feature/corpus lines.
- **`batch-349-b918`** (t2): 3 files, +21 −2: `batch_close.py`, `test_batch_parked.py` and its changelog entry.

There was no review and so no findings: the run never reached brief, review or conclude.

## Did the 0.69.0 fixes and the earlier checks hold?

| fix | item | held? | evidence |
|---|---|---|---|
| W1: a settling merge of another task's branch is not refused at finish | i1427 | **not exercised** | The tasks touched disjoint files, so there was no conflicting kept change and no settle |
| W2: `- item: <id> "title"` read by its id; a reply outside the findings form is reviewed again once (r380) | i1428 | **not exercised; holds in the graph** | No review ran. The compile no longer gives run 5's notice that `reviews.conclude: refused: reply outside the findings form` has no transition |
| W3: `tools check --base` covers uncommitted files | i1429 | **held (exercised)** | t1 ran `tools check --root <t1 worktree> --base main` before `git add`, with the new `drafting_handlers_graph_remove.py` untracked. It passed. Run again on the committed branch it passes too, so the two agree |
| i1426: work ready refuses a group missing its graph | i1426 | **not exercised** | Both items were ready on main. No graph-less group came up |
| i1263 | i1263 | **not exercised** | |
| V1: a failed test is run alone by its collected id | i1421 | **held** | Submit 2 and submit 6b ran `pytest … test_adapter_cli_check.py::test_the_contract_of_this_repository_is_held` alone first (2.55 s), and refused on it without the whole suite |
| V2: the look-at never submits | i1422 | **held** | The look-at's Bash calls are two pytest runs, `git status` and one commit. There was no `work batch review` |
| V3: after a refused breaking-scenario submit, the workspace is kept for the look-at | i1423 | **held** | The look-at worked in `.shop/worktrees/batch-349` on the merged change and committed `b0ab917d3` there. The reflog shows the second submit's rebuild commit reset back to `b0ab917d3` afterwards |
| V4: `shop tools check` takes `--root` | i1424 | **held for t1; not used by t2** | t1 used `--root <its worktree>`. t2 ran `shop tools check --base main` in the base checkout ("I can't change directory"), so its check covered none of its change. Run on t2's branch afterwards, the check passes. See X2 |
| T1: no superstep wait | i1416 | **held** | t2's finish started at 62.00 s, 0.11 s after its build returned. t1's build ran on to 234.46 s |
| T3: the refusal names the failure | i1418 | **held** | Submit 1's refusal named the scenario and the failure text. The look-at's prompt carried both |
| T4: no denied commands | i1419 | **held** | 0 denials over 100 turns of 3 agents |

## Figures for the side-by-side (program, run 6 + 6b)

| | program (batch-349 in the clone) |
|---|---|
| Got to | Both tasks built and finished. Submit refused for a breaking scenario of no item. One look-at, whose fix the next submit's spec rebuild undid. The run ended refused (r373), and the re-entry ended the same way. Batch `building`, no PR, no review |
| Cost | $2.48 (builds $0.40 t2 + $1.83 t1; look-at $0.25) |
| Tokens (output / new input / cache-read) | 31,188 / 152,006 (124 input + 151,882 cache-create) / 3,218,070 |
| Wall | 627.6 s (run 6) + 18.7 s (6b) = **646.3 s (10 min 46 s)** |
| Opening | 42.2 s (`work batch start`) + 0.9 s compile |
| Building | 233.4 s (both builds in parallel: 60.9 s and 233.4 s) |
| Finishing | t2 24.0 s (from 62.0 s), t1 199.7 s (from 234.6 s) |
| Submit / look-at | submits 149.9 s (refused) + 17.2 s (refused) + 17.3 s (6b, refused); look-at 25.0 s |
| Review | none (0 s) |
| Test runs | 2 `work batch done`; 1 whole-suite review (1 failed, 5156 passed); 2 runs of the failed test alone; plus the builders' and the look-at's scoped runs |
| Reviews and findings | 0 reviews, 0 findings |
| Shop command time in the runs | 411.1 s (393.0 + 18.1) |
| Manual steps | 1 re-entry (6b), refused the same way |

**Parity with the usual workflow: not reached.** The run did not get to `awaiting-merge` and no review was concluded.
The usual workflow's session would have changed i1430's adapter table (a `work line --expose` or a fix the lay keeps).
The program has no node that can do that.

## Defects

### X1: an operation that an item's model lines add gets the lay's default CLI table on every spec rebuild, so a look-at's fix of `cli.toml` in the workspace is undone by the next submit, and the run ends refused

- **Path:** build t1, then finish t1, then submit (refused: breaking scenario of no item), then look at, then submit
  (refused again), then the run ends refused (r373). The re-entry is refused the same way.
- **Evidence:**
  - i1430's model lines add `operation remove graph line(graph line, item)`, and the item holds no `### cli adapter`
    block. The lay wrote `[operations."drafting.remove graph line"]` with `command = "work remove graph line"`,
    `"graph line" = { option = "--graph-line" }` and `item = { option = "--item" }`.
  - t1's implementer built `work line <item> --remove-graph`. Its reply says: "the lay's entry in
    `spec/adapters/cli.toml` … names the command `work remove graph line` … which don't exist … I left `cli.toml`
    alone because review rebuilds `spec/` from the item, and the item file is not mine to edit". It still replied
    `done`.
  - `work batch done` passed for t1. The contract test ran only in the whole-suite review, which failed it with
    `('v_a3', 'drafting.remove graph line', "plugin/scripts/work has no command 'work remove graph line'")` and two
    more problems.
  - The look-at changed the table to `command = "work line"`, `item = { positional = 1 }`, `"graph line" = { option =
    "--remove-graph" }` (`b0ab917d3`). All 14 tests of `test_adapter_cli_check.py` passed in the workspace.
  - The second submit's commit `de0d8c4a1` ("the specification rebuilt from its base with i1430 …, b918 …") turned
    exactly those lines back (`git diff b0ab917d3 de0d8c4a1 -- spec/adapters/cli.toml`). The failed test failed again.
- **Source:**
  - `plugin/scripts/backlog_adapter_ops.py` (b489, batches r92): it gives an added operation with no table the
    default table from `adapter_tables.of`.
  - `plugin/scripts/backlog_adapter.py` `lay`: the item's table, or that default, is put in place of the contract's
    own on every rebuild.
  - The submit's spec rebuild in the batch's workspace (`work batch review`), which keeps no change a task or a
    look-at made to a laid table.
  - `plugin/scripts/batch_route_review.py` r376/r373: a look-at may only fix the workspace, so its fix of a laid file
    cannot hold.
- **Cost:** a whole-suite review (150 s), one look-at ($0.25), two refused re-submits (34.5 s), and the run itself
  (no review, no `awaiting-merge`).
- **Proposed fix (requirement terms), any of:**
  - A line that `work ready` refuses an item whose model lines add an operation of a service the CLI adapter's
    contract exposes unless the item holds the operation's table or withholds it, naming the operation, so the shaper
    states the command.
  - A line that the batch's spec rebuild keeps a task's (or the batch workspace's) change of an operation table that
    an item of the batch lays, in place of the item's or the default table.
  - A line that an implementer of a task may change its own item's operation table (`work line <item> --expose`) in
    the batch, and that a build whose reply names the contract mismatch is not done.

### X2: a chore builder ran `shop tools check` in the base checkout, not its worktree, so its check covered nothing of its change

- **Path:** build t2 b918.
- **Evidence:**
  - t2 ran `python3 <base>/plugin/scripts/shop tools check --base main` with no `--root`. Its reply says: "it ran in
    the base checkout because I can't change directory … I expect the same result in the worktree".
  - The base was at `main`, so the check compared `main` with itself.
  - Run on `batch-349-t2` afterwards, the check passes, so there was no harm this time. The same slip on a lint error
    would reach the review, as run 5's f1 did.
- **Source:**
  - `plugin/scripts/langgraph_prompts.py`'s build prompt says "Work from the base checkout … unless told a worktree";
  - the batch brief's step 4 does not name the check command with `--root <task worktree>`;
  - `plugin/agents/batch-implementer.md`.
- **Proposed fix:** a line that a task's brief names its check as `shop tools check --root <the task's worktree>
  --base <the batch's base>`, so a builder's check is of its own change.

### Observations (not defects of the program)

- **t1's finish took 199.7 s** (t2's took 24.0 s; run 5's finishes took 31-41 s), at a 1-minute load of 1.9 to 8.6.
  It passed although t1's branch already held the default table, so its reached tests cannot have included
  `test_adapter_cli_check.py`, which would have caught X1 before the whole suite.
- **The look-at was right and cheap** ($0.25, 25 s). It fixed the real fault. It failed only because the workspace is
  not where that fault is kept.
- **r373 behaved as written.** The re-entry costs 18.7 s and ends refused without another look-at. A further
  re-entry would do the same.
- **No harness mistake.** 6b is the one re-entry the brief allows.

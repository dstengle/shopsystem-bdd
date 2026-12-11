---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1265-run-9-batches-run-with-real-agents-on-b259-and-b262-after-0-72-0-parity-reached-through-a-correct-and-a-second-review-the-brief-s-audit-command-crashes-on-worktrees-agents-pay-more-per-turn
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1265 run 9: batches.run with real agents on b259 and b262 after 0.72.0: parity reached through a correct and a second review; the brief's audit command crashes on worktrees; agents pay more per turn

# i1265 run 9, program side: the compiled `batches.run` with real agents on b259 and b262, after release 0.72.0

## Outcome in short

**Parity reached again, this time through a fix-now finding.** The program ran batch-355 from `batches.run` to
`awaiting-merge` with no manual step and no re-entry. Its own outcome was `done` and the route's `ends` was `{outcome:
done}`. `work batch status` says `batch-355 awaiting-merge … reviews: 2, last clean`. Wall time was 1032.9 s and agent
cost $4.32 (6 agents). Review 1 found one Important fix-now finding (f1) and two minor observations. The route sent f1
to `implementers.correct`, then submitted again, wrote the brief again and reviewed again. Review 2 was clean (one minor
observation, f4) and its conclude made the pull request ready. That is 4 findings over 2 reviews.

The two builds ran in parallel:
- t2 (b262, a chore) built in 108.7 s. Its finish was refused at once (0.26 s) because a Python file was over the size
  limit: `tests/scenarios/migration_tools_handlers_thens.py` was 305 lines, and 300 at the base. The route sent it to
  repair (r361). The repair merged two branches of `then_does` to bring the file to 299 lines ($0.32, 51.0 s), and the
  second finish passed (33.8 s).
- t1 (b259, parsing r57) built in 528.7 s. Of that, 251 s was spent in three runs of the step-binding audit (D1). Its
  finish passed the first time (31.8 s).

The rest of the run, in order:
1. Submit (whole suite, passed): 155.5 s.
2. Brief (13.5 s), then pr-reviewer 1 (93.1 s, $0.90). It found f1: `DETS` left out "another" and "a different".
3. Conclude (0.2 s), which routed to the correct.
4. The correct (36.3 s, $0.24): commit `f5e2239e9`, red first, with trailers `Item: b259` and `Finding: f1`.
5. Submit (142.2 s), brief (11.8 s), pr-reviewer 2 (17.2 s, $0.25) and conclude (0.2 s).

The gh stub saw `pr create --draft`, two `pr comment` calls and `pr ready`. Nothing was merged.

0.72.0's i1437 was exercised, and the audit command as the brief gives it crashes in this repository (D1). The builder
got a result only by running the worktree's own script. i1438 held: the repair and the correct both ran the lint command
with `--base` set to the batch's base.

**Cost.** The program's agents cost more than the usual batch's agents of the same scope. There are three causes:
- every `claude -p` cache write is billed at the 1-hour rate;
- the scenario builder's prompt holds about 1.5 to 2 times as many tokens per request;
- it writes about 1.7 times as much output, most of it thinking.

The extra cost does not come from more turns or more test runs. See the Cost section.

## Setup (run 8's method)

**Base and repositories**
- Base: `main` at `a691f2a74` exactly (`a691f2a74733791da4fc346e86ec913037efc801`). Release 0.72.0 is in it.
- Bare remote: `shopfloor/.shop/scratch/i1265-run9-remote.git`. It was given `main` by `git push <remote>
  a691f2a74…:refs/heads/main` from the main checkout, and its HEAD was set to `refs/heads/main`.
- Clone: `shopfloor/.shop/scratch/i1265-run9`, with the main checkout's git identity. Its only `ready` items were b262
  (a chore) and b259 (parsing r57 plus model lines; it adds no operation).

**Environment**
- `GH_TOKEN` was unset and `SHOPSYSTEM_WORK_GH` was the harness's `gh_stub.py`.
- The agents were real (claude-opus-5-5). `python3` was the system interpreter.

**Harness:** `shopfloor/.shop/scratch/i1265-run9-harness/` holds run 8's `start.py`, `compile.py`, `run.py`,
`gh_stub.py`, `summarize.py`, `loadlog.py` and `bashcalls.py`. They were copied (copy only) and their clone paths
pointed at run 9. The program and the shop were not changed. For the cost section, three read-only analysis scripts
were written in the session's scratchpad. `tcost.py` gives each transcript's requests, prompt sizes, cache writes by
TTL, cost at `measure_cost`'s prices, and tool calls by kind. `ttime.py` gives tool time by kind. `reads.py` gives the
Read calls.

**Batch:** `work batch start` (42.4 s) made batch-355:
- t1: b259 (parsing r57), branch `batch-355-b259`.
- t2: b262 (a chore; its files are `migration_tools_handlers_thens.py` and `migration_tools_handlers.py`), branch
  `batch-355-b262`.

The batch brief names, for each task:
- its lint command, `shop tools check --root <the task's worktree> --base a691f2a74…` (i1432);
- new in 0.72.0, its **audit command**, `python3 <base checkout>/plugin/scripts/shop features vocab --check --root <the
  task's worktree>` (i1437).

**Compile** (`shop spec compile --target langgraph --operation batches.run --json`, straight from the clone):
- Returned in 0.9 s with `errors: []`. `program.py` is 614 lines (run 8: 613).
- It gave the same notices as runs 7 and 8:
  - `reviews.review: failed` has no member requirement that handles it.
  - `batches.submit: refused: task not done` and `batches.submit: refused: batch with no base merge` have no replied
    reason.

**Test command:** the clone's default, the whole suite.

**Load average** (1-minute, sampled every 15 s; the main session ran only the read-only transcript scripts during the
run):

| phase | 1-minute load |
|---|---|
| builds | 1.4 to 9.3 (t2's finishes and repair at 110-195 s, with t1 building, at 7 to 9) |
| t1's slow audit (278-510 s) | 4.8 falling to 1.8 |
| submit 1 (562-717 s) | 6.7 rising to 38.0 |
| review 1 | 23 to 7 |
| submit 2 (861-1003 s) | 6 rising to 33.4 |
| brief 2, review 2 and conclude | 25 to 19 |

## The run, node by node (run 9: `python3 run.py run9 batch-355`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.51 | route from `batches.run` | resume | 0.12 |
| 0.62 | `batches.resume` | done | 0.18 |
| 0.80 | route | build t1, build t2 | 0.10 |
| 0.91 | `work directives --hook` ×2 | done | 0.10, 0.10 |
| 1.01 | `implementers.build` t2 b262 (chore) | done, commit `3bd46c9c4` | 108.70 |
| 1.01 | `implementers.build` t1 b259 | done, commit `da280c3b2` | 528.69 |
| 109.70 | route from t2's build | finish t2 | 0.14 |
| 109.84 | `batches.finish` t2 | **refused: Python file exceeding the size limit** (`migration_tools_handlers_thens.py` 305) | 0.26 |
| 110.10 | route | `implementers.repair` t2 (r361; `file`, `kept change 3bd46c9c4`) | 0.12 |
| 110.22 | `implementers.repair` t2 | done, commit `6eec4d34f` (299 lines) | 50.98 |
| 161.20 | route | finish t2 | 0.14 |
| 161.35 | `batches.finish` t2 | done | 33.78 |
| 195.12 | route | (nothing: t1 not done) | 0.11 |
| 529.70 | route from t1's build | finish t1 | 0.13 |
| 529.83 | `batches.finish` t1 | done | 31.84 |
| 561.68 | route | submit | 0.10 |
| 561.78 | `batches.submit` (whole suite) | done; draft PR `…/pull/1000` (stub) | 155.53 |
| 717.31 | route | brief | 0.10 |
| 717.41 | `batches.brief` | done | 13.53 |
| 730.94 | route | `reviews.review` | 0.11 |
| 731.05 | `reviews.review` (pr-reviewer 1) | done, 3 findings (f1 fix now) | 93.11 |
| 824.16 | route | `reviews.conclude` | 0.14 |
| 824.31 | `reviews.conclude` | done | 0.21 |
| 824.52 | route | **`implementers.correct` f1 on b259** | 0.10 |
| 824.62 | `implementers.correct` | done, commit `f5e2239e9` | 36.28 |
| 860.91 | route | submit | 0.11 |
| 861.02 | `batches.submit` (whole suite) | done | 142.16 |
| 1003.18 | route | brief | 0.11 |
| 1003.29 | `batches.brief` | done | 11.83 |
| 1015.11 | route | `reviews.review` | 0.13 |
| 1015.25 | `reviews.review` (pr-reviewer 2) | done, 1 finding (minor), f1 fixed | 17.24 |
| 1032.49 | route | `reviews.conclude` | 0.12 |
| 1032.61 | `reviews.conclude` | done: "review 2: 1 finding -> awaiting-merge; … ready for the person's merge" | 0.20 |
| 1032.81 | route | **ends `{outcome: done}`** | 0.10 |

Wall time was 1032.9 s. There was no re-entry.

### Shop commands' time

| command | run 9 | run 8 |
|---|---|---|
| review (submit) | 2, 297.69 s (155.53, 142.16) | 1, 142.00 s |
| done (finish) | 3, 65.88 s (0.26 refused, 33.78, 31.84) | 3, 272.08 s |
| brief | 2, 25.36 s | 1, 15.44 s |
| route | 17, 1.98 s | 12, 1.44 s |
| reviewed (conclude) | 2, 0.41 s | 1, 0.26 s |
| directives | 2, 0.20 s | 2, 0.19 s |
| resume | 1, 0.18 s | 1, 0.17 s |
| **total** | **391.7 s** | 431.6 s |

Outside the run, `work batch start` took 42.4 s and the compile 0.9 s.

## Agents

| agent | node | wall (s) | cost | turns | input | cache-create | cache-read | output | denials |
|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t2 b262 (chore) | 108.7 | $0.6874 | 32 | 42 | 43,581 | 757,770 | 9,353 | 0 |
| batch-implementer | repair t2 (size) | 51.0 | $0.3192 | 19 | 28 | 20,538 | 288,276 | 4,858 | 0 |
| batch-implementer | build t1 b259 | 528.7 | $1.9266 | 75 | 104 | 87,612 | 3,218,118 | 29,082 | **1** |
| pr-reviewer | review 1 | 93.1 | $0.9004 | 21 | 32 | 68,946 | 767,604 | 9,759 | 0 |
| batch-implementer | correct f1 | 36.3 | $0.2392 | 14 | 20 | 17,090 | 188,627 | 3,233 | 0 |
| pr-reviewer | review 2 | 17.2 | $0.2452 | 7 | 8 | 24,796 | 63,136 | 1,707 | 0 |
| **total** | | 835.0 agent-s | **$4.3180** | 168 | 234 | 262,563 | 5,283,531 | 57,992 | 1 |

## The change (against base `a691f2a74`)

- **`batch-355`** (the workspace, at `97fc20461`): 15 files, +251 −24. It holds:
  - the spec rebuilt twice;
  - both tasks merged;
  - the changelog gathered once (`3bc1eee34`);
  - t1 merged again after the correct.
- **`batch-355-b259`** (t1): 13 files, +238 −13. It holds:
  - the fix in `plugin/scripts/spec_value_kinds.py` (+43 −11), whose `short_forms` now also returns the determiner;
  - its one other caller, `upgrades/migrate_upgrade_values.py`;
  - a new handler file, `tests/scenarios/parsing_handlers_determiner.py` (+124), with its code-map row;
  - unit tests in `tests/scripts/test_spec_value_kinds.py`;
  - r57 taken out of parsing's `unbuilt:`;
  - the changelog entry `changelog.d/batch-355-t1.md`;
  - the correct's `f5e2239e9`, which adds `DetAnother` and `DetDifferent` and a test case for "another".
- **`batch-355-b262`** (t2): 2 files, +12 −11, the chore's two files only. The given now stores each term's rule by its
  name, and the Then reads the rule of the term it prints. The `v_t11` fallback is gone. The repair merged the "has" and
  "give" branches of `then_does` to keep the file at 299 lines. There is no changelog entry (a test-only change).

### Review findings (review 1: 3; review 2: 1)

1. **f1 Important, fix now** (b259, `spec_value_kinds.py:17`): `DETS` did not cover `DetAnother` or `DetDifferent`, so
   "another stage is `review`" was still rebuilt as "a stage …". The correct fixed it, and review 2 lists it under
   "Earlier findings - f1: fixed".
2. **f2 Minor observation** (b259, `parsing_handlers_determiner.py:425`): the g57 scenario checks only "no". "this",
   "the", "one" and "the same" are exercised nowhere.
3. **f3 Minor observation** (b262, `migration_tools_handlers_thens.py:218`): each term's rule is now checked per term.
   That is narrower than before, but no assertion is lost. The reviewer also checked that the repair's has/give merge is
   equivalent to the old code.
4. **f4 Minor observation** (review 2, b259, `test_spec_value_kinds.py:82`): "a different" has no test case.

Both conclusions took the reviewer's reply at once (`- item:` lines; no re-review under r380).

## Did the 0.72.0 and 0.71.0 fixes and the earlier checks hold?

| fix | item | held? | evidence |
|---|---|---|---|
| Builders run `shop features --root <worktree> vocab --check` before finishing; the brief names the audit command | i1437 | **brief: held. The command as given: broken in this repository (D1)** | The brief gives each task `python3 <base checkout>/plugin/scripts/shop features vocab --check --root <worktree>`. t1, the task with a new scenario, ran it exactly so. It crashed `outcome: broken` with `KeyError: 'shop_handlers_820c16788232'` in `tests/scenarios/conversation_handlers_display.py:28`. The crash reproduces on t2's untouched worktree, and in the form with `--root` before the subcommand (that form now parses, the half of i1437 that held). t1 then ran the base checkout's audit (passed, but it says nothing about the change) and then the worktree's own script with `--root <worktree>`, which passed. t2 (the chore) did not run the audit. Neither the build prompt nor the agent definition names it; only the brief does |
| The repair, fix and correct prompts name the lint command with the batch's base | i1438 | **held (exercised twice)** | The repair prompt and the correct prompt both carry "run your task's lint command as the brief gives it (`shop tools check --root <your worktree> --base <the batch's base>`), so it checks your own change against the batch's base, not the task's lay commit". The repair ran `tools check --root <t2 worktree> --base a691f2a74…`. The correct ran it with `--base a691f2a74…` twice: first with `--root` set to the worktree's git root (`…/batch-355-t1`), then with the context folder (`…/batch-355-t1/shopfloor`). Both passed |
| i1439 | i1439 | not program-relevant | |
| A submit discards an uncommitted workspace change; the look-at prompt says so | i1434 | **not exercised** | No submit was refused and no look-at ran. Both submits rebuilt cleanly |
| A task's change to its changelog entry after the gather is kept | i1435 | **not exercised as such** | This was the first run with a second submit after a gather (`3bc1eee34`). The correct changed t1's branch after the gather but not its entry (2 files). The second submit merged t1 again (`97fc20461`) with no conflicting kept change |
| `work batch done` refuses a changelog entry naming a retired command | i1436 | **not exercised as a refusal** | t1's entry names `spec parse`, which is not retired. t1's finish and both whole-suite runs passed |
| X2: each task's build prompt and brief name its lint command with `--root <worktree> --base <batch base>` | i1432 | **held (both builders)** | Both build prompts and the brief carry it. t1 ran it twice and t2 once, each with `--base a691f2a74…` |
| i1433: a look-at commits its fix on the task's branch | i1433 | **not exercised** | No look-at ran. The repair and the correct committed on their tasks' branches, in the tasks' worktrees |
| X1 / i1431: an added operation's CLI table | i1431 | **not exercised** | b259 adds no operation. `spec/adapters/cli.toml` +1 is the item's lay |
| W1: a settling merge of another task's branch is not refused at finish | i1427 | **not exercised** | The tasks touched disjoint files |
| W2: `- item: <id>` read by its id; a reply outside the form is reviewed again once (r380) | i1428 | **held for the plain form (twice); the re-review not exercised** | Both reviewers wrote `- item: b259` and `- item: b262` lines, and both concludes took them the first time |
| W3: `tools check --base` covers uncommitted files | i1429 | **not exercised** | Every builder ran the lint command after its commit |
| V1: a failed test is run alone by its collected id | i1421 | **not exercised** | No test failed in any finish or submit |
| V2: the look-at never submits | i1422 | **not exercised** | No look-at ran. The correct ran no `work batch review` |
| V3: after a refused submit, the workspace is kept for the look-at | i1423 | **not exercised** | No submit was refused |
| V4: `shop tools check` takes `--root` | i1424 | **held** | All four implementers used `--root` |
| T1: no superstep wait | i1416 | **held** | t2's finish started at 109.84 s, 0.14 s after its build returned, while t1 built on to 529.7 s. t2's repair and second finish also ran during t1's build |
| T3: the refusal names the failure | i1418 | **held** | The refusal named the file (`migration_tools_handlers_thens.py`, "a kept change … leaves a Python file over 300 lines … 305"). The repair prompt carried the reason and the file (not the count), and the repair found the cause in 19 turns |
| T4: no denied commands | i1419 | **not held: 1 denial (D3)** | The t1 builder's `shop spec --root <wt> parse "While no design-decision is \`check\`, …"` was denied. Its retry with single quotes ran |

## Figures for the side-by-side (program, run 9)

| | program (batch-355 in the clone) |
|---|---|
| Got to | **`awaiting-merge`, review 2 concluded clean, PR made ready (stub)**. Two rework loops: t2's finish refused for size, then repaired; review 1's fix-now f1 corrected and reviewed again |
| Cost | $4.32: builds $0.69 (t2) + $1.93 (t1); repair $0.32; correct $0.24; reviews $0.90 + $0.25 |
| Tokens (output / new input / cache-read) | 57,992 / 262,797 (234 input + 262,563 cache-create) / 5,283,531 |
| Wall | **1032.9 s (17 min 13 s)** |
| Opening | 42.4 s (`work batch start`) + 0.9 s compile |
| Building | 528.7 s (both builds in parallel: 108.7 s and 528.7 s; t2's repair and finishes inside it) |
| Finishing | t2 0.3 s (refused) + repair 51.0 s + 33.8 s; t1 31.8 s |
| Submit | 155.5 s + 142.2 s (whole suite, both passed) |
| Review | brief 13.5 s + reviewer 93.1 s + conclude 0.2 s; correct 36.3 s; brief 11.8 s + reviewer 17.2 s + conclude 0.2 s |
| Test runs | 3 `work batch done` (1 refused before its tests ran); 2 whole-suite reviews (passed); plus the builders' scoped runs |
| Reviews and findings | 2 reviews, 4 findings (1 Important fix-now, fixed; 3 minor observations) |
| Shop command time in the run | 391.7 s |
| Manual steps | **0** |

Against run 8 (794.3 s, $3.76, one review), run 9 took 238.6 s longer and cost $0.56 more. The extra time and cost came
from the fix-now loop (correct, second submit, second brief and second review: 207.5 s, $0.48) and from t1's slow
audit (251 s inside its build). The usual workflow's driver would have taken the same path: a repair on the refused
finish, then submit, review, a fix of f1, a second review and conclude.

**Parity with the usual workflow: reached.** The run ended at `awaiting-merge` with review 2 concluded and no manual
step. It was the first run of i1265 to go through `implementers.correct` and a second review.

## Defects

### D1: the brief's audit command crashes (`outcome: broken`) on any task worktree of this repository, so i1437's check runs only when a builder finds the worktree's own script

- **Path:** build t1. The audit command was run as the brief gives it, then on the base checkout, then with the
  worktree's own script.
- **Evidence:**
  - Running `python3 <base>/plugin/scripts/shop features vocab --check --root <t1 worktree>` gave a traceback ending in
    `tests/scenarios/conversation_handlers_display.py` line 28, `C = sys.modules["shop_handlers_%s" %
    hashlib.sha256(str(HERE / "conversation_handlers.py")…)]`, `KeyError: 'shop_handlers_820c16788232'`, `outcome:
    broken`.
  - After the run it crashed the same way on t2's worktree, which has no new handler. It also crashed in the form
    `shop features --root <wt> vocab --check`.
  - The worktree's own script, `<wt>/plugin/scripts/shop features vocab --check --root <wt>`, passed ("every step has
    one handler").
  - The builder replied: "run exactly as the brief gives it … it crashes with a `KeyError` … The same audit passes …
    with the worktree's own script".
  - This is run 8's Z1 crash. 0.72.0 fixed the parser half (`--root` before the subcommand) but not this half.
- **Source:**
  - `tests/scenarios/vocab.py:84` keys each loaded handler module by `path.resolve()` of the file it loads, which is the
    worktree's.
  - `conversation_handlers_display.py:27` (and the other handler files that take `HERE` from
    `_own("plugin_home").PLACE`, four files) computes the scenarios folder from the plugin of the running script, which
    is the base checkout's. The key it looks up therefore names a file that was never loaded.
  - The brief writes the audit command with the base checkout's script.
- **Cost:** three audit runs in t1's build, 251 s of tool time. The last one, the worktree's own script, took 231.5 s.
  It took 20.6 s on the same worktree after the run, at a load of 2 to 5. That slowness is not explained by these logs.
  There was little token cost, but the build was 528.7 s against t2's 108.7 s.
- **Proposed fix (requirement terms), any of:**
  - A line that the batch brief's audit command of a task runs the task's worktree's own `plugin/scripts/shop`.
  - Or a line that a scenario handler file finds its sibling handler modules from its own file's folder, never from
    the running plugin's home, so `features vocab --check --root <folder>` loads the folder's handlers whatever script
    runs it.
  - And a line that `features vocab --check` whose handlers cannot be loaded is refused, naming the file, never broken.

### D2: the lint command a builder runs does not check the size limit, so a change that pushes a file over 300 lines is found only by the finish

- **Path:** build t2 (chore), then finish t2 (refused: Python file exceeding the size limit), then repair, then finish.
- **Evidence:**
  - At the base, `tests/scenarios/migration_tools_handlers_thens.py` was 300 lines, exactly the limit, and it is one of
    the chore's two named files.
  - The builder's change made it 305 lines. The builder ran the brief's lint command, `tools check --root <wt> --base
    a691f2a74…`, which "passed" ("clean on layout, ruff, vulture and import-linter").
  - The finish refused it in 0.26 s. The repair ran `shop tools size --limit 300`: it failed at first, and passed after
    the repair's change.
  - The chore's files allow no new file, so the repair could not split the file. It compressed two branches of
    `then_does` instead (to 299 lines). Review 1's f3 confirmed the merge is equivalent.
- **Source:**
  - `shop tools check` does not include `tools size`, while `work batch done` refuses on it.
  - Neither the brief nor the build prompt names the size check.
  - The chore's shaping did not note that its file stood at the limit.
- **Cost:** a refused finish (0.3 s), a repair ($0.32, 51.0 s) and a second finish (33.8 s). The rework took about
  85 s, inside t1's longer build, so it did not add to wall time.
- **Proposed fix (requirement terms):**
  - A line that `shop tools check --root <folder> --base <commit>` reports each Python file the change leaves over the
    size limit, as `work batch done` refuses it.
  - Or a line that the brief names the size check beside the lint command.
  - Optionally, a line that a chore whose named file is at the size limit names a file it may add.

### D3: one command denied by the narrow grants: a double-quoted argument holding backticks

- **Path:** build t1.
- **Evidence:** the builder's `permission_denials` holds `python3 <base>/plugin/scripts/shop spec --root <wt> parse
  "While no design-decision is \`check\`, when the person shows the roadmap, the epics service shall return every
  epic."`. The same command with the line in single quotes ran.
- **Source:** the `Bash(python3:*)` grant refuses a command with backticks inside double quotes (a shell command
  substitution, so a compound command). The tool rules in `langgraph_prompts.PROMPT_TOOLS` do not say how to quote such
  an argument. Specification lines are full of backticks.
- **Cost:** one turn.
- **Proposed fix (requirement terms):** a line that an implementer's tool rules say that an argument holding backticks
  is given in single quotes.

### Observations (not defects of the program)

- **t2's chore build took 32 turns and $0.69.** That is more than b193's chore ($0.29 in run 8, $0.17 in the usual
  batch-353), but b262 is a code change to test handlers with a red check, not a one-line row. The builder broke the
  Then once on purpose to see it fail, which is good practice.
- **The correct's first lint ran with `--root` set to the git worktree root**, not the context folder, and "passed".
  Its second run, with the context folder, passed too. A `--root` that is not a context folder could be refused rather
  than passing.
- **Both whole-suite submits pushed the load to 33-38** with nothing else running. Run 8's peak was 30.7. No test
  failed under load.
- **No harness mistake.** No re-entry was needed. The clone's batch was not merged and no real PR was made.

## Cost

Run 8's program cost $3.76 against the usual batch-353's $1.90 on comparable items. Run 9 cost $4.32 with an extra
review loop. Run 8's t2 built **the same item, b295,** that the usual batch-353's implementer built. That pair is the
cleanest comparison, and it is decomposed below. Run 9's t1 is compared with it as a similar-scope scenario build.

Method:
- The usual batch's figures are `shop measure batch`'s (`.shop/records/measurements/2026-12-11-batch-353.md`), with
  each subagent's transcript read under `~/.claude/projects/-home-vscode-shopsystem-bdd-shopfloor/5af4b8d8-…/subagents/`.
- The program's figures are the agents log (`runs/run8.agents.jsonl`, `runs/run9.agents.jsonl`) and each `claude -p`
  session's transcript.
- Prices are `measure_cost.py`'s for claude-opus-5-5: $4 input, $20 output, $0.20 cache read; cache write ×1.25 for
  5 minutes, ×2 for 1 hour. At these prices the scripts' sums equal both `claude -p`'s `total_cost_usd` and
  `shop measure batch`'s cost to the cent.
- Both sides ran claude-opus-5-5 with the same `batch-implementer` and `pr-reviewer` agent definitions.

### Per role

| role | usual batch-353 | program run 8 (batch-353's items) | program run 9 |
|---|---|---|---|
| scenario build | b295: $1.04, 49 requests | b295: **$2.53**, 56 requests | b259: **$1.93**, 52 requests |
| chore build | b193: $0.17, 7 requests | b193: $0.29, 9 requests | b262: $0.69, 21 requests |
| repair / fix | $0.21, 13 requests | $0.45, 14 requests | repair $0.32, 14 requests; correct $0.24, 10 requests |
| review | $0.38, 9 requests | $0.49, 7 requests | $0.90, 16 requests; $0.25, 4 requests |
| driver / planning | $0.10 (5 sessions) | none (script routes) | none |
| total | $1.90 | $3.76 | $4.32 |

### Where the same item's build spends more (b295: run 8 $2.53 against the usual $1.04, +$1.49)

| | usual b295 implementer | program run 8 t2 b295 | difference |
|---|---|---|---|
| requests | 49 | 56 | +7 |
| first prompt (tokens) | 10,424 | 13,787 | +3,363 |
| last prompt (tokens) | 62,202 | 132,954 | ×2.1 |
| mean prompt per request (cache-read / requests) | 43 k | 87 k | ×2.0 |
| cache writes | 55,796 at 5 min ($0.28) | 125,547 at **1 h** ($1.00) | +$0.72: **$0.38 rate**, $0.35 volume |
| cache reads | 2.11 M ($0.42) | 4.88 M ($0.98) | **+$0.55** |
| output | 17,160 ($0.34) | 27,541 ($0.55) | **+$0.21** |
| thinking (signature chars) | 30 k in 20 blocks | 56 k in 32 blocks | ×1.85 |
| file content read into context | ~60 k chars, through `sed -n`/`grep` slices in Bash (1 Read) | **~263 k chars**: 23 Reads (213 k chars, 6 of them with offset/limit) + 21 Greps (50 k) | ×4.4 |
| test runs | 11, 51 s tool time, 7.5 k chars of output | 8, 46 s, 48 k chars | fewer runs, more output |

Of the extra $1.49:
- **$0.38 (25%)** is the 1-hour cache-write rate alone.
- **$0.90 (60%)** is a context twice as large per request (cache reads +$0.55, write volume +$0.35). That context is
  whole files read with the Read tool where the usual implementer read slices with `sed -n`, `grep` and `cat` in Bash.
- **$0.21 (14%)** is more output, mostly thinking.

More turns (+7) and test runs do not account for it.

The cause of the reading pattern is in the program's prompt. `PROMPT_TOOLS` (i1419) tells the implementer that files
are "read with the Read, Grep and Glob tools … never ls, cat, cp or another shell command", and the grants allow only
`Bash(python3:*)` and `Bash(git:*)`. The usual implementer, whose Bash is not narrowed, read 20 slices through Bash. The
program's builder read 23 files with Read, 17 of them whole. Six of the files were scenario worlds and handlers of 8 to
22 k chars each (`codified2_world.py`, `design_model_check_worlds.py`, `design_model_check_handlers*.py`).

### Run 9's scenario build (b259 $1.93 against the usual b295 $1.04, +$0.89)

- **Cache writes: 87,612 at 1 h, $0.70.** At the 5-minute rate they would cost $0.44, so the rate adds **$0.26**. The
  volume is 1.6 times the usual's.
- **Cache reads: 3.22 M, $0.64, +$0.22.** The mean prompt is 62 k tokens against 43 k, and the last is 95 k against
  62 k.
- **Output: 29,082 tokens, $0.58, +$0.24.** Thinking was 57 k signature chars in 32 blocks against 30 k in 20.
- **Reading:** 14 Reads, 7 of them sliced, 53 k chars, plus 18 Greps (31 k chars) and one Glob that returned 12.6 k
  chars. That is narrower than run 8's builder, but still more than the usual's 60 k chars in all.
- **Test output:** 25 k chars against 7.5 k.
- **Not tokens but time:** 251 s of its 529 s went to the audit runs (D1).

### The other roles

- **Cache-write rate across all agents.** Every program agent's writes are at the 1-hour rate (`cache_creation.
  ephemeral_1h_input_tokens`). Every usual subagent's writes are at the 5-minute rate. Over the whole run that is
  262,563 tokens × $3/M = **$0.79 of run 9's $4.32 (18%)**, and $0.68 of run 8's $3.76 (18%).
- **Cold start.** Each `claude -p` agent also starts cold. About 6.3 k tokens of its first prompt are written fresh
  (7.4 k read from a shared cache), against the usual subagent's 4.0 k written (6.4 k read). That costs about $0.05 an
  agent, or $0.30 over run 9's six agents.
- **Prompt size.** The program's prompts are 3.9-4.9 k chars against the usual's 2.2 k. They carry each directive's
  full text, the tool rules and the reply form, about +3.4 k tokens a request. Over a 52-request build that is about
  180 k cache-read tokens, $0.04, so it is negligible.
- **Brief and context.** Missing context is not a cause. Both sides read the same batch brief (9.8-10.5 k chars), and
  the program's builders also read the worktree's CLAUDE.md (5.3 k chars) as the brief's rules say.
- **Reviewers.** Their tool use is the same on both sides (Read and Grep only, for example 104 k chars in the usual
  batch and 91 k in run 8). Run 8's reviewer cost $0.49 against $0.38: its writes were 43.6 k at 1 h ($0.35) against
  50.7 k at 5 min ($0.25), and its output was 5.2 k tokens against 3.4 k. Run 9's first reviewer ($0.90, 16 requests,
  146 k chars of Read) read a larger change: the diff and brief alone were 63 k chars.
- **Repair against the usual fix.** Run 8's repair cost $0.45 against $0.21. Both had 13-14 requests. Its writes were
  33.7 k at 1 h ($0.27) against 17.6 k at 5 min ($0.09), from 52 k chars of Read and Grep against 9 k chars of Bash
  slices.

### Conclusion

1. The program's agents do not take more turns or run more tests than the usual workflow's. They pay more per turn.
   Every `claude -p` cache write is billed at the 1-hour rate (about 18% of the program's cost), and the scenario
   builder's context is about twice the usual's.
2. That context grows because the program's tool rules (`PROMPT_TOOLS` with the `python3`/`git` grants) send all
   reading through the Read tool, which mostly reads whole files, where the usual implementer reads `sed`/`grep`
   slices. On the same item (b295) this was 60% of the extra $1.49. More thinking was another 14%.
3. Worth trying, in requirement terms:
   - the build prompt tells an implementer to read with offset and limit, or with Grep's context lines, not whole
     files, or the grants allow a read-only slice command;
   - the program's agent runs write their prompt cache at the 5-minute rate if `claude -p` allows it;
   - the brief's audit command runs the worktree's own script (D1), saving t1's minutes of retries.

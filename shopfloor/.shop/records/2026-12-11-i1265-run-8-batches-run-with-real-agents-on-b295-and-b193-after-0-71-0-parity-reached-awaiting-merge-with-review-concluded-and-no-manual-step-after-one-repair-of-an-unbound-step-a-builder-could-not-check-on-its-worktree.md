---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1265-run-8-batches-run-with-real-agents-on-b295-and-b193-after-0-71-0-parity-reached-awaiting-merge-with-review-concluded-and-no-manual-step-after-one-repair-of-an-unbound-step-a-builder-could-not-check-on-its-worktree
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1265 run 8: batches.run with real agents on b295 and b193 after 0.71.0: parity reached, awaiting-merge with review concluded and no manual step after one repair of an unbound step a builder could not check on its worktree

# i1265 run 8, program side: the compiled `batches.run` with real agents on b193 and b295, after release 0.71.0

## Outcome in short

**Parity reached.** The program ran batch-353 from `batches.run` to `awaiting-merge`, review concluded, with no manual
step and no re-entry. Its own outcome was `done` and the route's `ends` was `{outcome: done}`. `work batch status` says
`batch-353 awaiting-merge … reviews: 1, last clean`. Wall time was 794.3 s and agent cost $3.76 (4 agents). The review
found 3 findings, all minor observations, none to fix in the batch.

The two builds ran in parallel. t1 (b193, a chore) was done and finished in 48.6 s. t2 (b295, parsing r55) built in
274.0 s. Its finish (207.0 s) was refused as `breaking scenario`:
`tests/scripts/test_bound.py::…::test_every_step_of_a_generated_feature_has_one_handler` found `no handler for
ThenDoes agree` on the new g55 scenario's last Then. The new handler was registered only in the feature's own
handler file, not in the shared registry that `features vocab --check` reads. The route sent the implementer to repair
(r361). The repair registered the handler ($0.45, 52.5 s) and the second finish passed (51.5 s). The submit's whole
suite passed (142.0 s). Then came the brief (15.4 s), the pr-reviewer (49.7 s, $0.49, 3 findings) and the conclude
(0.26 s). The gh stub saw `pr create --draft`, `pr comment` with the review and `pr ready`. Nothing was merged.

The one rework loop was Z1: the t2 builder tried to run `features vocab --check` on its worktree and failed both ways it
tried. `shop features --root <wt> vocab` is refused, because `features` takes `--root` only after its subcommand. `shop
features --dir <wt>/features vocab --check` crashed (`outcome: broken`, a `KeyError`) loading the base checkout's
handler modules. The builder replied that the check "did not run" and "has no option to point at the worktree". The
finish caught the unbound step at the cost of a 207 s finish, a repair and a second finish.

None of 0.71.0's three fixes (i1434, i1435, i1436) was exercised: no submit was refused, so no look-at ran, and t2's
changelog entry named no retired command.

## Setup (run 7's method)

**Base and repositories**
- Base: `main` at `bfa44eead` exactly (`bfa44eeadfde293ef02c66533bc6331bd93f04af`). Release 0.71.0 is in it.
- Bare remote: `shopfloor/.shop/scratch/i1265-run8-remote.git`, given `main` by `git push <remote>
  bfa44eead…:refs/heads/main` from the main checkout, with its HEAD set to `refs/heads/main`.
- Clone: `shopfloor/.shop/scratch/i1265-run8`, with the main checkout's git identity. Its only `ready` items were b193
  (a chore) and b295 (parsing r55 plus model lines; it adds no operation).

**Environment**
- `GH_TOKEN` was unset and `SHOPSYSTEM_WORK_GH` was the harness's `gh_stub.py`.
- The agents were real (claude-opus-5-5). `python3` was the system interpreter (3.11.15).

**Harness:** `shopfloor/.shop/scratch/i1265-run8-harness/` holds run 7's `start.py`, `compile.py`, `run.py`,
`gh_stub.py`, `summarize.py`, `loadlog.py` and `bashcalls.py`. They were copied (copy only) and their clone paths
pointed at run 8. The program and the shop were not changed.

**Batch:** `work batch start` (47.5 s) made batch-353:
- t1: b193 (a chore: the `code-map.md` row of `codified2_world.py`), branch `batch-353-b193`.
- t2: b295 (parsing r55), branch `batch-353-b295`.

The batch brief names each task's lint command as `shop tools check --root <the task's worktree> --base
bfa44eeadfde293ef02c66533bc6331bd93f04af` (i1432).

**Compile** (`shop spec compile --target langgraph --operation batches.run --json`, straight from the clone):
- Returned in 1.0 s with `errors: []`. `program.py` is 613 lines (run 7: 612).
- Notices, the same as run 7's:
  - `reviews.review: failed` has no member requirement that handles it.
  - `batches.submit: refused: task not done` and `batches.submit: refused: batch with no base merge` have no replied
    reason.

**Test command:** the clone's default, the whole suite.

**Load average** (1-minute, the main session idle; sampled every 15 s, aligned to the run within about 15 s):
- Builds: 1.0 to 4.2.
- t2's first finish (275-482 s): 4.2 rising to 8.2, then falling to 2.0. For most of it the load was below 5.
- Repair and second finish: 2.0 down to 1.0.
- Submit (whole suite, 586-728 s): rising from 1.9 to 30.7, the peak just after the suite ended.
- Brief, review and conclude: 30 falling to about 19.

## The run, node by node (run 8: `python3 run.py run8 batch-353`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.42 | route from `batches.run` | resume | 0.11 |
| 0.53 | `batches.resume` | done | 0.17 |
| 0.70 | route | build t1, build t2 | 0.10 |
| 0.80 | `work directives --hook` ×2 | done | 0.09, 0.10 |
| 0.89 | `implementers.build` t1 b193 (chore) | done, commit `ea226e9cb` | 33.91 |
| 0.90 | `implementers.build` t2 b295 | done, commit `927c90883` | 273.96 |
| 34.80 | route from t1's build | finish t1 | 0.14 |
| **34.94** | `batches.finish` t1 | done | 13.62 |
| 48.56 | route from t1's finish | (nothing: t2 not done) | 0.10 |
| 274.86 | route from t2's build | finish t2 | 0.15 |
| 275.01 | `batches.finish` t2 (1 failed, 848 passed in 206 s) | **refused: breaking scenario** (`test_bound.py::…::test_every_step_of_a_generated_feature_has_one_handler`: `parsing.feature:582 … no handler for ThenDoes agree`; the test alone took 200.3 s) | **207.00** |
| 482.01 | route | `implementers.repair` t2 (r361) | 0.11 |
| 482.12 | `implementers.repair` t2 | done, commit `6e37ce833` (the handler registered in the shared registry) | 52.53 |
| 534.65 | route | finish t2 | 0.14 |
| 534.79 | `batches.finish` t2 | done | 51.46 |
| 586.24 | route | submit | 0.10 |
| 586.34 | `batches.submit` (whole suite) | done; draft PR `…/pull/1000` (stub) | 142.00 |
| 728.34 | route | brief | 0.10 |
| 728.44 | `batches.brief` | done (`.shop/worktrees/batch-353-review-1/brief.md`) | 15.44 |
| 743.88 | route | `reviews.review` | 0.11 |
| 743.99 | `reviews.review` (pr-reviewer) | done, 3 findings | 49.74 |
| 793.73 | route | `reviews.conclude` | 0.14 |
| 793.87 | `reviews.conclude` (`work batch reviewed`) | done: "3 findings -> awaiting-merge" | 0.26 |
| 794.13 | route | **ends `{outcome: done}`** | 0.14 |

Wall time was 794.3 s. There was no re-entry.

### Shop commands' time

| command | run 8 |
|---|---|
| done (finish) | 3, 272.08 s (13.62, 207.00 refused, 51.46) |
| review (submit) | 1, 142.00 s |
| brief | 1, 15.44 s |
| route | 12, 1.44 s |
| reviewed (conclude) | 1, 0.26 s |
| directives | 2, 0.19 s |
| resume | 1, 0.17 s |
| **total** | **431.6 s** |

Outside the run, `work batch start` took 47.5 s and the compile 1.0 s.

## Agents

| agent | node | wall (s) | cost | turns | input | cache-create | cache-read | output | denials |
|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t1 b193 (chore) | 33.9 | $0.2930 | 13 | 18 | 24,040 | 214,554 | 2,883 | 0 |
| batch-implementer | build t2 b295 | 274.0 | $2.5320 | 83 | 112 | 125,547 | 4,881,672 | 27,541 | 0 |
| batch-implementer | repair t2 (finish refused) | 52.5 | $0.4461 | 17 | 28 | 33,744 | 373,190 | 5,069 | 0 |
| pr-reviewer | review 1 | 49.7 | $0.4907 | 9 | 14 | 43,595 | 189,171 | 5,201 | 0 |
| **total** | | 410.1 agent-s | **$3.7617** | 122 | 172 | 226,926 | 5,658,587 | 40,694 | **0** |

## The change (against base `bfa44eead`)

- **`batch-353`** (the workspace, at `0106417f5`): the spec rebuild, both tasks merged and the changelog gathered. 12
  files, +213 −9.
- **`batch-353-b295`** (t2): 12 files, +211 −8 (with its lay commit `e5428abbc`). It holds the fix in
  `spec_lf_compare.py` and `spec_lf_ordered.py` (they now use `spec_rgl_ops.article`), a new handler file
  `tests/scenarios/parsing_handlers_article.py` (+142, the g55 scenario's handlers, with the repair's registry entry),
  its code-map row, r55 removed from parsing's `unbuilt:` and its changelog entry `changelog.d/batch-353-t2.md`.
- **`batch-353-b193`** (t1): 1 file, +1 −1: the `code-map.md` row of `codified2_world.py`, which now names
  `TIME_FIXTURE`, `TIMED` and `context(..., fixture=)`. There is no changelog entry (an internal reference).

### Review findings (review 1: 3, all minor observations, none to fix in the batch)

1. **Another value-order refusal still says "of a <kind>"** (b295, `plugin/scripts/spec_lf_order.py:81`): `"%s is no
   value of the %s of a %s, which is %s"` still says "the status of a item" for a value the entry does not list. This
   is outside r55, but it is the defect named in the item's title.
2. **The order refusal and the two-senses note changed without a scenario** (b295, `spec_lf_ordered.py:49`,
   `spec_lf_compare.py:41`): only the `CmpT` path of `spec_lf_compare.py:33` is exercised by g55.
3. **The scenario's agreement check uses a different vowel rule from the product** (b295,
   `tests/scenarios/parsing_handlers_article.py:347`): the handler uses `word[:1] in "aeiou"`, where
   `spec_rgl_ops.article` also treats "uni", "use" and "user" as taking "a". It is right for "item".

The conclude took the reply at once (no re-review under r380).

## Did the 0.71.0 fixes and the earlier checks hold?

| fix | item | held? | evidence |
|---|---|---|---|
| A submit discards an uncommitted workspace change; the look-at prompt says the submit rebuilds over the workspace and discards such an edit | i1434 | **not exercised** | No submit was refused, so no look-at ran and the kept workspace was never resubmitted. The one submit rebuilt cleanly (`a98ace2d6`) |
| A task's change to its changelog entry after the gather is kept, not a conflicting kept change | i1435 | **not exercised** | Only one submit, so there was no gather before t2's last change. The repair's commit `6e37ce833` came before the submit and did not touch the entry |
| `work batch done` refuses a changelog entry naming a retired command, and the graph repairs it | i1436 | **not exercised as a refusal** | t2's entry names no retired command. Both of t2's finishes ran with the check in place and did not refuse for that reason. The whole suite then passed, including `test_retirement.py` on the gathered `CHANGELOG.md` (run 7's Y3 did not recur) |
| X2: each task's brief and build prompt name its check as `shop tools check --root <task worktree> --base <batch base>` | i1432 | **held (both builders)** | The brief's lint commands and both build prompts carry it. t1 ran it after its commit and t2 before its. The repair prompt does not carry it (Z3). The repair ran `tools check --root <t2 worktree> --base e5428abbc`, t2's lay commit, which still covers its own change |
| i1433: a look-at commits its fix on the task's branch | i1433 | **not exercised** | No look-at ran. The repair (a different node) committed on `batch-353-b295` in t2's worktree, ending `Item: b295` |
| X1 / i1431: an added operation's CLI table | i1431 | **not exercised** | b295 adds no operation and b193 is a chore |
| W1: a settling merge of another task's branch is not refused at finish | i1427 | **not exercised** | The tasks touched disjoint files |
| W2: `- item: <id> "title"` read by its id; a reply outside the findings form is reviewed again once (r380) | i1428 | **held for the plain form; the re-review not exercised** | The reviewer wrote `- item: b295` lines and `work batch reviewed` took them first time: "3 findings -> awaiting-merge" |
| W3: `tools check --base` covers uncommitted files | i1429 | **held (exercised)** | t2 ran the brief's lint command before `git add`, and it `failed` on the import order in the uncommitted `spec_lf_compare.py`. t2 fixed it, the rerun `passed`, and then it committed |
| V1: a failed test is run alone by its collected id | i1421 | **held** | t2's first finish kept `tests/scripts/test_bound.py::BoundTest::test_every_step_of_a_generated_feature_has_one_handler` (no `@gw` suffix) and named its failure. It failed alone too, so it was refused. No failure came up at the submit |
| V2: the look-at never submits | i1422 | **not exercised** | No look-at ran. The repair ran no `work batch review` either |
| V3: after a refused breaking-scenario submit, the workspace is kept for the look-at | i1423 | **not exercised** | No submit was refused |
| V4: `shop tools check` takes `--root` | i1424 | **held** | All three implementers used `--root <their worktree>`. `shop features` has no such reach (Z1) |
| T1: no superstep wait | i1416 | **held** | t1's finish started at 34.94 s, 0.14 s after its build returned. t2's build ran on to 274.9 s |
| T3: the refusal names the failure | i1418 | **held** | The finish refusal named the test and its failure text (`parsing.feature:582: … no handler for ThenDoes agree`). The repair prompt carried both, and the repair found the cause from them in 17 turns |
| T4: no denied commands | i1419 | **held** | 0 denials over 122 turns of 4 agents |

## Figures for the side-by-side (program, run 8)

| | program (batch-353 in the clone) |
|---|---|
| Got to | **`awaiting-merge`, review 1 concluded (3 minor findings), PR made ready (stub)**. One rework loop: t2's finish was refused for an unbound step, followed by one repair and a second finish |
| Cost | $3.76 (builds $0.29 t1 + $2.53 t2; repair $0.45; review $0.49) |
| Tokens (output / new input / cache-read) | 40,694 / 227,098 (172 input + 226,926 cache-create) / 5,658,587 |
| Wall | **794.3 s (13 min 14 s)** |
| Opening | 47.5 s (`work batch start`) + 1.0 s compile |
| Building | 274.0 s (both builds in parallel: 33.9 s and 274.0 s) |
| Finishing | t1 13.6 s (from 34.9 s); t2 207.0 s (refused) + repair 52.5 s + 51.5 s |
| Submit | 142.0 s (whole suite, passed) |
| Review | brief 15.4 s + pr-reviewer 49.7 s + conclude 0.3 s = 65.4 s |
| Test runs | 3 `work batch done` (1 refused: 1 failed, 848 passed); 1 whole-suite review (passed); plus the builders' and the repair's scoped runs |
| Reviews and findings | 1 review, 3 findings (minor observations), concluded at once |
| Shop command time in the run | 431.6 s |
| Manual steps | **0** |

Against run 7 (593.6 s, $2.28, refused at submit with no review), run 8 is the first run to reach `awaiting-merge`. It
took 200.7 s longer and cost $1.48 more, mostly from t2's larger build ($2.53 against $1.71) and from going on through
review. The rework (the refused finish, the repair and the second finish) cost about 311 s and $0.45.

**Parity with the usual workflow: reached.** The program ended at `awaiting-merge` with its review concluded and no
manual step. The usual workflow's driver would have taken the same path: a repair on a refused finish, then submit,
brief, review and conclude.

## Defects

### Z1: a builder finds no working way to run `features vocab --check` on its worktree, so an unbound step is caught only by the finish's `test_bound`, at the cost of a 200 s test, a repair and a second finish

- **Path:** build t2, then finish t2 (refused: breaking scenario `test_bound`), then repair, then finish t2 (done).
- **Evidence:**
  - The t2 builder ran `shop features --root <t2 worktree> vocab --check`, which was refused: `argument command:
    invalid choice: '<worktree>'`. `features` takes `--root` only after its subcommand (`shop features vocab --check
    --root <root>`), where `tools` takes it before or after since i1424.
  - It then ran `shop features --dir <t2 worktree>/features vocab --check`, which crashed (`outcome: broken`,
    `KeyError: 'shop_handlers_9f9242f43ca6'` in the base checkout's
    `tests/scenarios/conversation_handlers_display.py`). The features came from the worktree but the handlers came from
    the base checkout.
  - The builder replied: "One check did not run: `shop features vocab --check` has no option to point at the
    worktree, and it broke while loading the base checkout's own handlers". The repair ran `shop features vocab --check
    --tests tests/scenarios --root <t2 worktree> features/parsing.feature`, which said "every step has one handler"
    once its fix was in.
  - The first finish's failure was that check, run by `test_bound`, which took 200.3 s of the 207.0 s finish.
- **Source:**
  - `plugin/scripts/features`' argument parser: `--root` is defined on each subcommand and not on `features` itself.
    `--dir` sets only the feature folder.
  - The handler loading behind `vocab --check` (the `shop_handlers_<hash>` modules keyed by file path) takes the
    tests folder from the context that `--root` (or the current directory) resolves, not from `--dir`. It then crashes
    instead of refusing.
  - The build prompt and the brief name the lint command but not the step-binding check. A builder that adds a
    scenario handler has no named command to show its steps are bound.
- **Cost:** a refused finish (207.0 s), a repair ($0.45, 52.5 s) and a second finish (51.5 s): about 311 s and $0.45.
- **Proposed fix (requirement terms), any of:**
  - A line that `shop features` takes `--root <context folder>` before its command as well as after, as `shop tools`
    does (i1424).
  - A line that `shop features --dir <folder>` whose context's handlers cannot be loaded is refused, naming the
    folder, never broken.
  - A line that a task's brief, where the task adds a generated scenario, names the task's binding check as `shop
    features vocab --check --tests tests/scenarios --root <the task's worktree>`, and the build prompt runs it before
    the task replies done.

### Z2: `test_bound` takes 200 s in a finish, twenty times the suite's 10 s ceiling

- **Path:** finish t2 (first).
- **Evidence:** the finish printed `tests over the 10 s ceiling: 200.32 tests/scripts/test_bound.py::…` at a 1-minute
  load of 4 to 8. The finish ran 1 failed, 848 passed in 206 s, so `test_bound` alone was almost all of it. The second
  finish, with the test passing, took 51.5 s in all.
- **Source:** `tests/scripts/test_bound.py` runs `features vocab --check --tests tests/scenarios` over every
  generated feature, and a change to `features/parsing.feature` reaches it.
- **Cost:** at most about 150 s of the first finish, against the second finish's whole time.
- **Proposed fix (requirement terms):** a line that the step-binding check of a finish checks only the features the
  task's change touches, or that `test_bound` stays under the suite's ceiling.

### Z3: the repair prompt does not carry the task's lint command

- **Path:** repair t2.
- **Evidence:** the build prompts say "run your task's lint command as the brief gives it (`shop tools check --root
  <your worktree> --base <the batch's base>`)". The repair prompt has no `tools check` at all. The repair ran `tools
  check --root <t2 worktree> --base e5428abbc` of its own accord. That commit is t2's lay commit, not the batch's base.
  It covered the repair's own change, so nothing was missed this time.
- **Source:** the repair prompt in `plugin/scripts/langgraph_prompts.py` (the build prompt carries i1432's sentence,
  the repair prompt does not).
- **Cost:** none in this run. In another run, a repair whose base was not the batch's would lint a different range.
- **Proposed fix (requirement terms):** a line that the repair prompt, like the build prompt, tells the implementer to
  run the task's lint command as the brief gives it.

### Observations (not defects of the program)

- **The review's first finding is a real residue of b295's defect** (`spec_lf_order.py:81` still says "of a
  <kind>"). It lies outside r55 and is left to the session to shape.
- **t2's build was the costliest agent run so far in i1265** ($2.53, 83 turns, 4.9 M cache-read). Much of it went into
  building the smallest context the g55 given block needs and into checks: the builder made a scratch context under
  `/tmp/b295w` to try `spec parse` there.
- **The submit's load peaked at 30.7**, from the whole suite alone (the main session idle), with no failure under load
  this time. Run 7's flaky directive test did not recur.
- **No harness mistake.** No re-entry was needed. The clone's batch was not merged and no real PR was made: the gh
  stub saw `auth status`, `pr create --draft`, `pr comment` and `pr ready`.

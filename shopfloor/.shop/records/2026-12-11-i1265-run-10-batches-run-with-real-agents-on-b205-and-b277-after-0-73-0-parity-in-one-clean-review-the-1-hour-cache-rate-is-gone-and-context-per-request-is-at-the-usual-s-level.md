---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1265-run-10-batches-run-with-real-agents-on-b205-and-b277-after-0-73-0-parity-in-one-clean-review-the-1-hour-cache-rate-is-gone-and-context-per-request-is-at-the-usual-s-level
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1265 run 10: batches.run with real agents on b205 and b277 after 0.73.0: parity in one clean review; the 1-hour cache rate is gone and context per request is at the usual's level

# i1265 run 10, program side: the compiled `batches.run` with real agents on b205 and b277, after release 0.73.0

## Outcome in short

**Parity reached in one clean review, the shortest program run so far.** The program ran batch-357 from `batches.run`
to `awaiting-merge` with no manual step and no re-entry. Its own outcome was `done` and the route's `ends` was
`{outcome: done}`. `work batch status` says `batch-357 awaiting-merge … reviews: 1, last clean`. Wall time was 665.8 s
and agent cost $3.24 (3 agents). Review 1 was clean with two minor observations, both on b277; its conclude made the
pull request ready.

The two builds ran in parallel:
- t1 (b205, a chore of two test files) built in 54.6 s ($0.29). Its finish passed the first time (11.2 s).
- t2 (b277, scenarios r54) built in 400.7 s ($2.44, 81 requests). Its finish passed the first time (29.9 s).

Then: submit (whole suite, passed) 149.8 s; brief 13.6 s; pr-reviewer 69.9 s ($0.51); conclude 0.2 s. The gh stub saw
`auth status`, `pr create --draft`, one `pr comment` and `pr ready`. Nothing was merged.

**The 0.73.0 fixes held.** The brief's audit command ran on the task's worktree with the base checkout's script and
passed (i1440). The lint command now has a size section (i1441). No call was denied, and spec lines holding backticks
were given in single quotes (i1442). Every agent's cache writes were at the 5-minute rate and the builder read 17 of its
18 Reads in slices (i1444).

**Cost.** The per-turn gap is closed. The 1-hour cache-write rate is gone: 0 of 199,705 written tokens. The context
grows per request about as the usual implementer's does: 1,326 tokens a request against the usual's 1,078 and 1,301,
down from run 8's 2,166 and run 9's 1,593. Per request, the chore and the reviewer cost the same as the usual batch's,
and the scenario builder costs $0.030 against the usual's $0.021-$0.026 (run 8: $0.045, run 9: $0.037). What still
makes run 10's total higher than the usual batch-353 or batch-355 is the b277 build's 81 requests, a matter of the item
or of the agent's path through it. The usual batch on the same items, run next by the main session, will settle which.

## Setup (run 9's method)

**Base and repositories**
- Base: `main` at `089c32761` exactly (`089c32761928d0537e6a5ecc9fde72e664f8deb8`). Release 0.73.0 (batch-356: i1440 to
  i1444) is in it.
- Bare remote: `shopfloor/.shop/scratch/i1265-run10-remote.git`. It was given `main` by `git push <remote>
  089c32761…:refs/heads/main` from the main checkout, and its HEAD was set to `refs/heads/main`.
- Clone: `shopfloor/.shop/scratch/i1265-run10`, with the main checkout's git identity. Its only `ready` items were b205
  (a chore: two weak assertions of the CNL 4 foundation tests) and b277 (scenarios r54: generating a feature refuses an
  upper bound whose scope holds two or more acts, naming the group and the bound).

**Environment**
- `GH_TOKEN` was unset and `SHOPSYSTEM_WORK_GH` was the harness's `gh_stub.py`.
- The agents were real (claude-opus-5-5). `python3` was the system interpreter. No caching variable was set in the
  environment: the program's own `env.setdefault("FORCE_PROMPT_CACHING_5M", "1")` (i1444) set it for each agent.

**Harness:** `shopfloor/.shop/scratch/i1265-run10-harness/` holds run 9's `start.py`, `compile.py`, `run.py`,
`gh_stub.py`, `summarize.py`, `loadlog.py` and `bashcalls.py`. They were copied (copy only) and their clone paths pointed
at run 10. The program and the shop were not changed. Read-only analysis scripts in the session's scratchpad: run 9's
`tcost.py`, `ttime.py` and `reads.py`, plus `compare.py` (one row per transcript: requests, mean and last prompt, growth
per request, cache writes by TTL, reads, output, cost, Reads whole/sliced, Greps, Bash slices) and `timeline.py` (one
line per tool call with the prompt size at its request).

**Batch:** `work batch start` (32.2 s) made batch-357:
- t1: b205 (chore; files `tests/scripts/test_model_spec_terms.py`, `tests/scripts/test_work_items.py`), branch
  `batch-357-b205`.
- t2: b277 (scenarios r54), branch `batch-357-b277`.

**Compile** (`shop spec compile --target langgraph --operation batches.run --json`, straight from the clone):
- Returned in 0.9 s with `errors: []`. `program.py` is 621 lines (run 9: 614; the 7 lines are i1444's caching setting).
- It gave the same notices as runs 7 to 9: `reviews.review: failed` has no member requirement that handles it;
  `batches.submit: refused: task not done` and `batches.submit: refused: batch with no base merge` have no replied
  reason.

**Test command:** the clone's default, the whole suite.

**Load average** (1-minute, sampled every 15 s; nothing else ran during the run but two read-only transcript scripts on
the usual batches' transcripts before the builds were far along):

| phase | 1-minute load |
|---|---|
| builds (0-400 s) | 1.4 to 7.3 (both builders and t1's finish at 45-105 s), then 0.9 to 5.3 |
| t2's finish (402-432 s) | 5.3 to 7.4 |
| submit (432-582 s) | 6.5 rising to 36.9 |
| brief, review and conclude (582-666 s) | 27 falling to 9 |

## The run, node by node (run 10: `python3 run.py run10 batch-357`)

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.52 | route from `batches.run` | resume | 0.10 |
| 0.63 | `batches.resume` | done | 0.18 |
| 0.81 | route | build t1, build t2 | 0.13 |
| 0.93 | `work directives --hook` ×2 | done | 0.10, 0.10 |
| 1.03 | `implementers.build` t1 b205 (chore) | done, commit `76f8156ac` | 54.56 |
| 1.03 | `implementers.build` t2 b277 | done, commit `363ee3965` | 400.71 |
| 55.59 | route from t1's build | finish t1 | 0.10 |
| 55.69 | `batches.finish` t1 | done | 11.15 |
| 66.85 | route | (nothing: t2 not done) | 0.12 |
| 401.74 | route from t2's build | finish t2 | 0.11 |
| 401.85 | `batches.finish` t2 | done | 29.85 |
| 431.70 | route | submit | 0.11 |
| 431.81 | `batches.submit` (whole suite) | done; draft PR `…/pull/1000` (stub) | 149.76 |
| 581.57 | route | brief | 0.12 |
| 581.69 | `batches.brief` | done | 13.61 |
| 595.30 | route | `reviews.review` | 0.12 |
| 595.41 | `reviews.review` (pr-reviewer) | done, 2 findings (both minor observations) | 69.91 |
| 665.32 | route | `reviews.conclude` | 0.12 |
| 665.44 | `reviews.conclude` | done | 0.21 |
| 665.65 | route | **ends `{outcome: done}`** | 0.10 |

Wall time was 665.8 s. There was no re-entry.

### Shop commands' time

| command | run 10 | run 9 |
|---|---|---|
| review (submit) | 1, 149.76 s | 2, 297.69 s |
| done (finish) | 2, 41.00 s (11.15, 29.85) | 3, 65.88 s |
| brief | 1, 13.61 s | 2, 25.36 s |
| route | 10, 1.13 s | 17, 1.98 s |
| reviewed (conclude) | 1, 0.21 s | 2, 0.41 s |
| directives | 2, 0.20 s | 2, 0.20 s |
| resume | 1, 0.18 s | 1, 0.18 s |
| **total** | **206.1 s** | 391.7 s |

Outside the run, `work batch start` took 32.2 s and the compile 0.9 s.

## Agents

| agent | node | wall (s) | cost | turns | input | cache-create (all 5 min) | cache-read | output | denials |
|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t1 b205 (chore) | 54.6 | $0.2891 | 18 | 24 | 27,271 | 232,588 | 5,307 | 0 |
| batch-implementer | build t2 b277 | 400.7 | $2.4403 | 106 | 162 | 119,371 | 5,438,940 | 37,751 | 0 |
| pr-reviewer | review 1 | 69.9 | $0.5056 | 17 | 26 | 53,063 | 481,714 | 7,191 | 0 |
| **total** | | 525.2 agent-s | **$3.2350** | 141 | 212 | 199,705 | 6,153,242 | 50,249 | 0 |

The t2 builder's 400.7 s split into 88 s of tool time (tests 37.2 s, the audit 21.9 s, git 21.5 s, spec 5.7 s) and
about 312 s of model time over 81 requests (3.9 s a request).

## The change (against base `089c32761`)

- **`batch-357`** (the workspace, at `10900ad80`): 13 files, +85 −10. It holds the spec rebuilt once with both items'
  lines, both tasks merged and the changelog gathered once.
- **`batch-357-b205`** (t1): 2 files, +7 −2, the chore's two files only. The tree's `spec_read` is compared with the
  conftest's own scripts path, and the v_t13 line naming `write` is matched exactly.
- **`batch-357-b277`** (t2): 11 files, +77 −8. `spec_lf_facts.count` refuses an `at most`, `exactly` or `fewer than`
  count whose scope holds more than one act, naming the bound; `features_generate.refused` puts the group before the
  requirement; `spec_steps4_counter.py` +5; the scenario's Given/Then bound in `feature_file_tools_collections.py`,
  `_capability.py` and `_handlers.py`; r54 out of scenarios' `unbuilt:`; `features/scenarios.feature` and its corpus
  page regenerated; the changelog entry `changelog.d/batch-357-t2.md`. Red first: the builder reports the scenario failed
  on its Then twice before the code change.

### Review findings (review 1: 2, both minor observations)

1. **f1 Minor observation** (b277, `spec_lf_facts.py:221`): r54's refusal sits in the facts translation, so `model
   logic` now calls such a line unread (`spec_solve.unread`) and the readiness bar refuses an item holding one ("no
   translation: …"). No line of the batch asks for that. The `TraceError` in `spec_steps4_counter.upper` and its old
   `[:1]` can no longer be reached through generation.
2. **f2 Minor observation** (b277, `features_generate.py:34`): every generation refusal of an unparsed requirement now
   starts with the group (`<cap>#<group>: <cap>#<req>: <why>`), not only r54's. The changelog entry says so; no test
   asserts the old prefix.

The conclusion took the reviewer's reply at once (two `- item: b277` lines; no re-review under r380). f1 is a product
question for the main session (whether the logic check should keep reading such lines), not a defect of the program.

## Did the 0.73.0 fixes and the earlier checks hold?

| fix | item | held? | evidence |
|---|---|---|---|
| The brief's audit command runs on a task's worktree with the base checkout's script, no KeyError | i1440 | **held** | t2 ran `python3 <base checkout>/plugin/scripts/shop features vocab --check --root <t2 worktree>/shopfloor` exactly as the brief gives it: "every step has one handler, outcome: passed", 21.9 s of tool time, once. Run 9's builder needed three runs and 251 s. t1 (a chore, no scenario) did not run it |
| `shop tools check` refuses a Python file over the size limit | i1441 | **held (section present; not exercised as a refusal)** | Both builders' lint output has `== size == / no changed Python file over 300 lines` between layout and ruff. No change came near the limit; both finishes passed |
| An implementer's prompt says an argument holding backticks or a dollar sign goes in single quotes | i1442 | **held** | Both build prompts carry the rule. t2 ran `spec parse --form '… \`work status\` …'` six times in single quotes; 0 denials across the three agents (run 9: 1) |
| `work record` refuses a title whose file name is too long | i1443 | not program-relevant | exercised only by this record's writing |
| The builder's prompt keeps its context small: slices, and the cache written at the 5-minute rate | i1444 | **held** | Every agent: `ephemeral_1h_input_tokens` 0, `ephemeral_5m_input_tokens` 27,271 / 119,371 / 53,063. The t2 builder read 17 of 18 Reads with offset and limit (77 k chars; the one whole Read was the 1.1 k-char backlog item) and 33 Greps (72 k chars, most in content mode with context). See Cost |
| Builders run the audit before finishing; the brief names the audit command | i1437 | **held** | as i1440 |
| The repair, fix and correct prompts name the lint command with the batch's base | i1438 | **not exercised** | no repair, fix or correct ran |
| X2: each task's build prompt and brief name its lint command with `--root <worktree> --base <batch base>` | i1432 | **held (both builders)** | each ran it once with `--base 089c32761…` before replying |
| W2: `- item: <id>` read by its id | i1428 | **held for the plain form** | two `- item: b277` lines, taken the first time |
| V4: `shop tools check` takes `--root` | i1424 | **held** | both builders |
| T1: no superstep wait | i1416 | **held** | t1's finish started at 55.69 s, 0.10 s after its build returned, while t2 built on to 401.7 s |
| T4: no denied calls | i1419 | **held** | 0 denials |
| i1421, i1422, i1423, i1427, i1429, i1431, i1433, i1434, i1435, i1436 | | not exercised | no test failed, no submit was refused, no look-at, repair, settle or correct ran, b277 adds no operation |

## Figures for the side-by-side (program, run 10)

| | program (batch-357 in the clone) |
|---|---|
| Got to | **`awaiting-merge`, review 1 concluded clean, PR made ready (stub)**. No rework loop |
| Cost | $3.24: builds $0.29 (t1) + $2.44 (t2); review $0.51 |
| Tokens (output / new input / cache-read) | 50,249 / 199,917 (212 input + 199,705 cache-create) / 6,153,242 |
| Wall | **665.8 s (11 min 6 s)** |
| Opening | 32.2 s (`work batch start`) + 0.9 s compile |
| Building | 400.7 s (both builds in parallel: 54.6 s and 400.7 s; t1's finish inside it) |
| Finishing | t1 11.2 s; t2 29.9 s |
| Submit | 149.8 s (whole suite, passed) |
| Review | brief 13.6 s + reviewer 69.9 s + conclude 0.2 s |
| Test runs | 2 `work batch done`; 1 whole-suite review (passed); plus the builders' scoped runs (t2: 9, 37 s) |
| Reviews and findings | 1 review, 2 findings (both minor observations) |
| Shop command time in the run | 206.1 s |
| Manual steps | **0** |

Against run 9 (1032.9 s, $4.32, two reviews) and run 8 (794.3 s, $3.76, one review), run 10 is the fastest program run
of i1265. Against the usual batches on other items, it is faster than batch-355 (730 s, $2.14) and near batch-353
(614 s, $1.90); its cost is higher than both (see Cost).

**Parity with the usual workflow: reached**, with no manual step, for the third run in a row.

## Defects

### E1: `shop --root <folder> spec …` is refused at the top level, so a builder that puts `--root` before the tool word loses a turn

- **Path:** build t2, its fifth request.
- **Evidence:** `python3 <base>/plugin/scripts/shop --root <t2 worktree> spec explain scenarios#r54` gave `shop: error:
  argument command: invalid choice: '<t2 worktree>'`, `outcome: refused`. The next call, `shop spec --root <wt> explain
  scenarios#r54`, ran. Run 8's Z1 was the same misreading one level down (`features --root` before `vocab`), which i1437
  made acceptable for `features` only.
- **Cost:** one request (about $0.01).
- **Proposed fix (requirement terms):** a line that `shop` reads `--root <folder>` given before the tool word as it
  reads it after, for every tool; or a line that its refusal names the form it takes (`shop <tool> --root <folder>
  …`).

### E2: every agent now starts cold: its whole first prompt is written to the cache, none of it read

- **Path:** all three agents.
- **Evidence:** first request of each: t1 13,248 tokens (0 read, 13,246 written), t2 13,248 (0 read, 13,246 written),
  reviewer 8,849 (0 read, 8,847 written). In run 9 the build's first request read 7,405 tokens of the shared system
  prompt from the cache (written at 1 hour by an earlier session) and wrote 6,363. At 5 minutes that shared prefix has
  expired by the time a program agent starts, and the two builders start in the same second, so neither reads the
  other's write.
- **Cost:** about 7.4 k tokens × ($5.00 − $0.20)/M ≈ $0.035 an agent, $0.11 over run 10. The 5-minute rate saved $0.60
  over the run (199,705 tokens × $3/M), so the trade is right.
- **Proposed fix (requirement terms), optional:** a line that when a node runs two agents at once, the second starts
  a few seconds after the first, so it reads the first's cache of the shared prompt. Not worth doing before the usual
  batch's comparison on the same items.

### Observations (not defects of the program)

- **t2's 81 requests.** The change is 77 lines, but the builder took 81 requests. About ten (requests 25-35) went into
  finding a two-act upper-bound line that parses, by trial with `spec parse --form` against the grammar corpus (its
  first try used the base checkout's script on the plugin's corpus folder and was refused, "spec/index.md does not say
  `language: codified-2`"). At request 62 it reverted `spec_steps4_counter.py` with `git checkout` and moved the
  refusal into `spec_lf_facts` (the placement review f1 questions). That is the item's difficulty and the agent's path,
  not the program's prompt; the usual batch on b277 will show whether it takes the same path.
- **Grep in content mode across `plugin/scripts`** returned 9.7 k and 9.3 k chars twice (`count=|\.count\b`, `def
  event` with 20 lines of context). The prompt's "find the place with Grep … with -A, -B or -C context" is followed;
  a scoped `path` would have been cheaper. Small.
- **The whole-suite submit pushed the load to 36.9** with nothing else running (run 9: 38.0). No test failed.
- **No harness mistake.** No re-entry was needed. The clone's batch was not merged and no real PR was made.

## Cost

The question of run 10: did 0.73.0 (i1444's sliced reads and `FORCE_PROMPT_CACHING_5M=1`, plus i1440's audit) close the
~2x gap that runs 8 and 9 measured between the program's agents and the usual batch's agents?

Method:
- The usual batch on b205 and b277 has not run yet (the main session runs it after this run). The comparison is
  therefore with the usual batch-353 (b295, b193) and batch-355 (b259, b262), from `shop measure batch`'s
  measurements (`.shop/records/measurements/2026-12-11-batch-353.md`, `…-batch-355.md`) with each subagent's transcript
  under `~/.claude/projects/-home-vscode-shopsystem-bdd-shopfloor/5af4b8d8-…/subagents/workflows/`, and with runs 8 and
  9's agents (their `claude -p` transcripts).
- Prices are `measure_cost.py`'s for claude-opus-5-5: $4 input, $20 output, $0.20 cache read; cache write $5 (5 min),
  $8 (1 h). The scripts' sums equal `claude -p`'s `total_cost_usd` to the cent.
- "Mean prompt" is the mean of each request's input + cache read + cache write. "Growth" is (last prompt − first
  prompt) / (requests − 1), the context each request adds; it is independent of how many requests an item needs.

### Per agent

| agent | requests | mean prompt | last prompt (growth a request) | writes 5 min | writes 1 h | cache reads | output | cost | Reads whole/sliced (chars) | Greps (chars) | Bash slices (chars) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| usual 353 chore b193 | 7 | 18,464 | 21,591 (+1,861) | 21,589 | 0 | 107,649 | 2,097 | $0.17 | 2/0 (10k) | 0 | 1 (3k) |
| usual 353 build b295 | 49 | 44,208 | 62,202 (+1,078) | 55,796 | 0 | 2,110,306 | 17,160 | $1.04 | 1/0 (9k) | 0 | 28 (58k) |
| usual 353 fix | 13 | 19,787 | 24,046 (+1,035) | 17,640 | 0 | 239,577 | 3,456 | $0.21 | 0/0 | 0 | 8 (16k) |
| usual 353 review | 9 | 36,059 | 50,682 (+5,099) | 50,678 | 0 | 273,838 | 3,365 | $0.38 | 5/2 (103k) | 5 (28k) | 0 |
| usual 355 build b259 | 37 | 38,472 | 57,208 (+1,301) | 57,206 | 0 | 1,366,208 | 19,336 | $0.95 | 0/0 | 0 | 15 (45k) |
| usual 355 chore b262 | 14 | 26,910 | 33,761 (+1,800) | 27,355 | 0 | 349,369 | 5,992 | $0.33 | 1/0 (9k) | 0 | 5 (26k) |
| usual 355 fix | 12 | 16,880 | 19,280 (+699) | 12,874 | 0 | 189,663 | 3,151 | $0.17 | 0/0 | 0 | 4 (3k) |
| usual 355 review | 13 | 47,889 | 67,249 (+4,782) | 67,247 | 0 | 555,288 | 7,157 | $0.59 | 4/1 (116k) | 11 (44k) | 0 |
| run 8 chore b193 | 9 | 26,512 | 31,447 (+2,207) | 0 | 24,040 | 214,554 | 2,883 | $0.29 | 2/2 (17k) | 2 (37k) | 0 |
| run 8 build b295 | 56 | 89,416 | 132,954 (+2,166) | 0 | 125,547 | 4,881,672 | 27,541 | $2.53 | 17/6 (213k) | 21 (50k) | 0 |
| run 8 repair | 14 | 29,068 | 41,151 (+2,070) | 0 | 33,744 | 373,190 | 5,069 | $0.45 | 1/3 (20k) | 5 (32k) | 0 |
| run 8 review | 7 | 33,254 | 43,597 (+5,731) | 0 | 43,595 | 189,171 | 5,201 | $0.49 | 3/0 (91k) | 5 (14k) | 0 |
| run 9 chore b262 | 21 | 38,161 | 50,988 (+1,860) | 0 | 43,581 | 757,770 | 9,353 | $0.69 | 3/7 (55k) | 6 (28k) | 0 |
| run 9 repair | 14 | 22,060 | 27,945 (+1,092) | 0 | 20,538 | 288,276 | 4,858 | $0.32 | 1/0 (29k) | 4 (1k) | 0 |
| run 9 build b259 | 52 | 63,573 | 95,019 (+1,593) | 0 | 87,612 | 3,218,118 | 29,082 | $1.93 | 7/7 (53k) | 18 (30k) | 0 |
| run 9 review 1 | 16 | 52,286 | 68,948 (+3,984) | 0 | 68,946 | 767,604 | 9,759 | $0.90 | 6/5 (145k) | 9 (39k) | 0 |
| run 9 correct | 10 | 20,573 | 24,497 (+1,198) | 0 | 17,090 | 188,627 | 3,233 | $0.24 | 2/0 (22k) | 1 (1k) | 0 |
| run 9 review 2 | 4 | 21,985 | 30,609 (+7,144) | 0 | 24,796 | 63,136 | 1,707 | $0.25 | 5/1 (61k) | 0 | 0 |
| **run 10 chore b205** | 12 | 21,656 | 27,273 (+1,275) | 27,271 | **0** | 232,588 | 5,307 | $0.29 | 1/2 (5k) | 5 (15k) | 0 |
| **run 10 build b277** | 81 | 68,623 | 119,373 (+1,326) | 119,371 | **0** | 5,438,940 | 37,751 | $2.44 | 1/17 (77k) | 33 (72k) | 0 |
| **run 10 review** | 13 | 41,138 | 53,065 (+3,684) | 53,063 | **0** | 481,714 | 7,191 | $0.51 | 6/3 (102k) | 7 (25k) | 0 |

### Per role, cost a request

| role | usual 353 | usual 355 | run 8 | run 9 | run 10 |
|---|---|---|---|---|---|
| scenario build | $0.021 (b295, 49) | $0.026 (b259, 37) | $0.045 (b295, 56) | $0.037 (b259, 52) | **$0.030** (b277, 81) |
| chore build | $0.024 (b193, 7) | $0.024 (b262, 14) | $0.033 (b193, 9) | $0.033 (b262, 21) | **$0.024** (b205, 12) |
| repair / fix | $0.016 | $0.014 | $0.032 | $0.023; correct $0.024 | (none ran) |
| review | $0.042 | $0.045 | $0.070 | $0.056; $0.061 | **$0.039** |
| total | $1.90 | $2.14 | $3.76 | $4.32 | $3.24 |

### Is the 1-hour rate gone?

**Yes.** All three agents wrote 0 tokens at 1 hour and 199,705 at 5 minutes. At run 9's 1-hour rate the same writes
would have cost $0.60 more (199,705 × $3/M), 18.5% of run 10's $3.24, which is run 9's 18% share. The one side effect is
E2: no agent reads the shared system prompt from the cache any more (about $0.035 an agent).

### Did the context per request fall?

**Yes, to the usual implementer's level.**
- **Growth a request.** The scenario builder adds 1,326 tokens a request, against the usual's 1,078 (b295) and 1,301
  (b259), and run 8's 2,166 and run 9's 1,593. The chore builder adds 1,275 (usual 1,861 and 1,800; runs 8 and 9 2,207
  and 1,860). The reviewer adds 3,684 (usual 5,099 and 4,782).
- **Prompt at the same request.** At request 37 the run 10 builder's prompt was 63.3 k tokens against the usual b259's
  57.2 k (1.11×); at request 49 it was 77.7 k against the usual b295's 62.2 k (1.25×). Run 8's builder was at about 2×.
  The first prompt is still 13.2 k against the usual's 10.4 k: the program's prompt carries each directive's full text
  and the tool rules.
- **Reading.** 17 of 18 Reads were sliced (run 8: 6 of 23; run 9: 7 of 14), 77 k chars of Read plus 72 k of Grep. The
  usual implementer reads about 45-60 k chars of `sed`/`grep` slices on fewer requests. The builder follows the prompt's
  Grep-first instruction: 33 Greps, two of them broad (see Observations).
- **Output per request** is in the same band on both sides: run 10 466 tokens (37,751 / 81), usual 350 (b295) and 523
  (b259), run 9 559.

### What remains

1. **Per turn, the gap is closed.** The chore and the reviewer cost what the usual batch's do per request ($0.024 and
   $0.039-$0.045). The scenario builder costs $0.030 a request against $0.021-$0.026, down from $0.037-$0.045; what is
   left is mostly the larger first prompt (+2.8 k tokens, carried on every request) and the cold start (E2).
2. **Per item, run 10's total ($3.24) is still above the usual batches' ($1.90, $2.14)**, because the b277 build took
   81 requests where the usual scenario builds took 37-49, and run 10 has no repair loop and no driver cost to set
   against it. 81 requests at the usual b259's $0.026 would be $2.10, so the item's length, not the program's price per
   turn, makes most of the build's $2.44. Whether the usual implementer also needs about 80 requests for b277 (finding a
   parsable two-act line, placing the refusal) is the question the usual batch on the same items answers.
3. **Wall time** is no longer the program's weak side: 665.8 s, against the usual 614-730 s on other items, with the
   audit now taking 21.9 s where it took 251 s in run 9.

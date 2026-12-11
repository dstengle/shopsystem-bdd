---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1451-pair-1-program-side-batches-run-on-i1450-and-b290-after-0-74-0-clean-in-one-review-cost-a-request-at-the-usual-s-the-gap-is-a-cold-15k-first-prompt-and-an-acceptance-command-a-builder-cannot-run-as-given
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1451 pair 1, program side: batches.run on i1450 and b290 after 0.74.0: clean in one review; cost a request at the usual's, the gap is a cold 15k first prompt and an acceptance command a builder cannot run as given

# i1451 pair 1, program side: the compiled `batches.run` with real agents on i1450 and b290, after release 0.74.0

## Outcome in short

**Parity of outcome again, in one clean review.** The program ran batch-359 in the clone from `batches.run` to
`awaiting-merge` with no manual step and no re-entry; the route's `ends` was `{outcome: done}` and `work batch status`
says `batch-359 awaiting-merge … reviews: 1, last clean`. Wall time 787.2 s, agent cost $3.62 (3 agents, 109 requests).
Nothing was merged; the gh stub saw `auth status`, `pr create --draft`, one `pr comment` and `pr ready`.

**i1452 and i1453 held.** Every agent's system prompt holds the repository's CLAUDE.md (5,356 characters, about 1.9 k
tokens, appended to the agent definition). Every agent node ran with `--model opus`, the model the graph gives its role
(the transcripts show `claude-opus-5-5`); since the agent definitions also say `opus`, the run cannot tell the setting
from the definition's.

**Per request, the program's builder costs what the usual builder costs.** The i1450 builder costs $0.032 a request and
adds 1,377 tokens a request; the usual batch-358 builders (the last usual batch, other items, decomposed with this
record's script) cost $0.029-$0.030 and add 1,636-1,761. What the program pays more is a **larger, cold first prompt**
(15.2 k tokens all written, against the usual's 10.9 k of which 6.4 k is read from the cache) and, on i1450, **context
lost to an acceptance command the builder could not run as the brief gives it** (D1). Whether i1450 takes the usual
builder 77 requests too is for the usual batch on the same items, run next by the main session.

## Setup (i1265 run 10's method)

- Base: `main` at `b0938f36ba97869961c676fda2cb0620bf7a0c5d` exactly, release 0.74.0 (i1452, i1453) in it. Its only
  ready items: i1450 (scenarios shop#r24: the shop program reads a context folder given before the plugin tool) and b290
  (a chore on `tests/scenarios/world_order.py`).
- Bare remote `shopfloor/.shop/scratch/i1451-pair1-remote.git` (given `main` by a push of `b0938f36b…:refs/heads/main`
  from the main checkout, HEAD set to `refs/heads/main`); clone `shopfloor/.shop/scratch/i1451-pair1` with the main
  checkout's git identity.
- Harness `shopfloor/.shop/scratch/i1451-pair1-harness/`: run 10's `start.py`, `compile.py`, `run.py`, `gh_stub.py`,
  `summarize.py`, `loadlog.py`, `bashcalls.py`, copied (copy only), the clone path pointed at pair 1. The program and the
  shop were not changed. `GH_TOKEN` unset, `SHOPSYSTEM_WORK_GH` the stub. No caching variable set: the program's own
  `FORCE_PROMPT_CACHING_5M=1` (i1444) set it for each agent.
- `work batch start` (43.8 s) made batch-359: t1 i1450 (branch `batch-359-i1450`), t2 b290 (chore, branch
  `batch-359-b290`).
- Compile (`shop spec compile --target langgraph --operation batches.run --json`): 0.9 s, `errors: []`, `program.py`
  651 lines (run 10: 621). The same three notices as runs 7 to 10. The program's `run_agent` passes
  `--append-system-prompt <each CLAUDE.md from the context folder up to the repository's root>` and `--model <node
  model>`; each agent node (build, repair, look at, correct, review) has `model: opus`.
- Load (1-minute, every 15 s): builds 0.5-1.4, rising to 5.6 at 255 s (t2's finish and t1's tests), 1.8-3.5 to 480 s;
  t1's finish 5-16; submit (whole suite) up to 33.9; 7.5 at the end.

## The run, node by node

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.36-0.74 | route, `batches.resume`, route, `work directives --hook` ×2 | done | 0.6 |
| 0.83 | `implementers.build` t1 i1450 | done | 487.10 |
| 0.86 | `implementers.build` t2 b290 (chore) | done | 101.19 |
| 102.19 | `batches.finish` t2 | done | 30.22 |
| 488.07 | `batches.finish` t1 | done | 73.56 |
| 561.74 | `batches.submit` (whole suite) | done, draft PR (stub) | 144.23 |
| 706.07 | `batches.brief` | done | 10.23 |
| 716.41 | `reviews.review` (pr-reviewer) | done, 3 minor observations | 70.22 |
| 786.76 | `reviews.conclude` | done | 0.25 |
| 787.02 | route | **ends `{outcome: done}`** | 0.14 |

Shop time in the run 260.0 s (review 144.2, done 103.8, brief 10.2, route ×10 1.2, the rest 0.6).

The change (`b0938f36b..batch-359`): 15 files, +184 −14. i1450: `plugin/scripts/shop` moves a `--root` given before
the tool after the tool's name (`--root <f>` and `--root=<f>`); `measure`, `migrate` and `features` read `--root`; the
scenario handlers in a new `tests/scenarios/shop_handlers_root.py`; spec, corpus, feature, code map and changelog.
b290: `world_order.py` keys an order's members by their own kind's sense of the word.

Review 1 (clean, 3 minor observations, all on i1450): f1 a `--root` folder that does not exist crashes `migrate` and
`features` (`os.chdir`) where a refusal belongs; f2 `measure show <record>` reads a relative record path from the
current folder, not the `--root` folder; f3 only `work` is tested for `--root` before the tool, not `measure`,
`migrate`, `features` or the `--root=` form.

## Agents

| agent | node | wall (s) | cost | requests | mean prompt | first prompt | last (growth) | cache writes 5 min / 1 h | cache reads | output (thinking) | denials / refusals / errors |
|---|---|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t1 i1450 | 487.1 | $2.4885 | 77 | 76,203 | 15,154 | 119,777 (+1,377) | 119,775 / 0 | 5,747,686 | 36,975 (9,636) | 0 / 2 / 1 |
| batch-implementer | build t2 b290 (chore) | 101.2 | $0.5371 | 21 | 30,974 | 15,151 | 43,510 (+1,418) | 43,508 / 0 | 606,905 | 9,901 (3,382) | 0 / 0 / 0 |
| pr-reviewer | review 1 | 70.2 | $0.5956 | 11 | 50,303 | 10,748 | 69,679 (+5,893) | 69,677 / 0 | 483,635 | 7,522 (3,799) | 0 / 0 / 0 |
| **total** | | 658.5 agent-s | **$3.6213** | 109 | | | | 232,960 / **0** | 6,838,226 | 54,398 (16,817) | 0 / 2 / 1 |

Cost a request: i1450 build $0.032 (run 10 b277 $0.030); chore $0.026 (run 10 $0.024); review $0.054 (run 10 $0.039;
usual batch-358 $0.053 and $0.039). The i1450 builder's $2.49 is reads $1.15, writes $0.60, output $0.74. Its tool time
was 282 s of 487 s: the features audit alone 120 s (run 10: 21.9 s), at a load of 2-5.

## The decomposition (i1451's question)

Method: `decomp.py` (below) over each agent's `claude -p` transcript. It reads the transcript's own request records:
the first request's system blocks and tools (`api-request-shape`) and its first messages (`api-request-blob`), each
assistant message's usage (prompt = input + cache read + cache write, writes by TTL, output and thinking tokens), and
each tool call with the characters its result put into the context. The first prompt's parts are given in characters
and in tokens estimated by scaling to the first request's real token count. The same script reads a Claude Code
subagent's transcript, so the usual batch's agents give the same table.

### The first prompt: 15.2 k tokens for a builder, all written, none read

| part | program builder (i1450) | usual builder (batch-358) |
|---|---|---|
| identity line | 34 | 20 |
| agent definition (system) | 2,840 | 3,604 (definition and environment notes) |
| CLAUDE.md | 1,938, appended to the system prompt (i1452) | 1,958, as a user reminder |
| tool definitions | 4,455: Read, Glob, Grep, Bash, Edit, Write, a deferred-tool placeholder, advisor | 2,807: Read, Bash, Edit, Write, StructuredOutput, advisor |
| context reminders (email, git status, attribution) | 443 | 850 |
| the task prompt | 1,330 (brief path, rules, directives, tool rules, reply form) | 1,006 |
| environment | (none) | 607 |
| **plugin SessionStart output** | **4,113**: the live directives (~500) and the repository's item names table (~3,600) | (none: a subagent gets no SessionStart output) |
| **total** | **15,154: 0 read, 15,152 written** | **10,850: 6,445 read, 4,403 written** |

The reviewer's first prompt is 10,748 (definition 3,408, CLAUDE.md 1,931, tools 2,329, SessionStart 2,771 (a shorter copy of the
same output), the brief path 42), also written whole.

So the program builder's first prompt is 4.3 k tokens larger than the usual's: the SessionStart output (+4.1 k), the
extra tools Glob and Grep (+1.6 k) less the environment and definition differences. It carries them on every request:
at 77 requests the names table alone is ~3.6 k × 77 × $0.20/M + 3.6 k × $5/M ≈ $0.07. The cold start (E2 of run 10)
costs about 10.7 k × ($5.00 − $0.20)/M ≈ $0.05 an agent against the usual's warm start: t1 and t2 started 0.03 s apart,
so neither read the other's write.

### The context, request by request (i1450 builder)

- Growth 1,377 tokens a request (usual batch-358: 1,636 and 1,761; run 10 b277: 1,326). The program builder does not
  grow faster per request than the usual one.
- Tool results put into context, 154.7 k characters over 107 calls: Grep in content mode 32 calls, 56.2 k (two broad:
  10.1 k for `shop` over the code map, 8.4 k for `no handler for` over the whole worktree); tests and checks 15 calls,
  45.5 k, **28.5 k of it one `shop features test --help`** (pytest's whole help, D1); Read 17 calls, 32.4 k (10 sliced,
  7 whole, the largest whole one 7.0 k); other shop calls 8.6 k; git 2.3 k; Edit and Write 4.6 k. The usual builder reads
  its 116 k through `sed`/`grep` slices in Bash; the program builder through Grep and Read, as its prompt says.
- The steps in the prompt: request 7→8 +9.0 k (the pytest help), 9→10 +4.2 k (the broad Grep), 64→65 +4.5 k (the
  other broad Grep), 47→48 +3.7 k and 52→53 +3.5 k (shop output and a file list).
- Thinking: 9,636 of 36,975 output tokens (26%), most in requests 24-37 (planning the handlers) and 71-73; effort is
  `medium` on both sides.

### Requests spent on refusals and errors

- Request 6: the brief's acceptance command, run from the base checkout with `--root <worktree>` appended, is broken:
  `features test` hands `--root` to pytest ("unrecognized arguments"). Requests 7 and 8 went to `features test --help`
  (28.5 k characters, ~9 k tokens kept in the context for the 70 requests after: about $0.17) and to finding the
  `-c <worktree>/pytest.ini --rootdir <worktree>` form. Three requests and ~$0.20 in all (D1).
- Request 46: a refusal the builder made on purpose (`shop --root /tmp bogus`, checking its own refusal); not lost.
- Request 53: `shop --root <worktree> features test …` with the base checkout's script, refused as run 10's E1 (the
  base checkout does not have i1450 yet); one request lost. It goes away once i1450 merges.
- No call was denied (0 of 149 across the three agents).

### The chore and the reviewer

- The b290 chore: 21 requests, $0.54; 26 calls, 43.6 k characters (Read sliced 20.3 k, Grep 13.2 k, Read whole 8.5 k);
  it ran the chore's check with absolute paths (`python3 -m pytest -q <worktree>/tests/…`), no request lost.
- The reviewer: 11 requests, $0.60; 10 whole Reads (93.6 k, the largest 32.2 k and 30.4 k: the review brief and the
  diff) and 6 Greps (28.4 k). It grows 5,893 a request, like the usual reviewers (6,356 and 6,959 in batch-358).

## Did 0.74.0 hold?

| fix | item | held? | evidence |
|---|---|---|---|
| A program's agent runs with the context's CLAUDE.md | i1452 | **held** | each agent's `system[1]` ends with the clone's root CLAUDE.md, 5,356 characters (builders and reviewer alike); the clone's `shopfloor/` has none |
| A program's agent runs on its role's model | i1453 | **held** | the compiled nodes carry `model: opus` and `run_agent` passes `--model`; every request ran on `claude-opus-5-5`. Not separable from the definitions' own `model: opus` |
| Earlier checks: 5-minute cache (i1444), single-quote rule (i1442), lint `--root --base` (i1432), audit command (i1440), no superstep wait (i1416) | | **held** | 0 tokens written at 1 hour; 0 denials; both builders ran the lint command with `--base b0938f36…`; t1 ran the audit as the brief gives it; t2's finish began 0.14 s after its build, while t1 built on |

The system prompt's identity line changed with `--append-system-prompt`: "You are Claude Code, Anthropic's official CLI
for Claude, running within the Claude Agent SDK" where run 10's was "You are a Claude agent, built on Anthropic's
Claude Agent SDK". No effect seen.

## Defects

### D1: a scenario task's acceptance command in the brief cannot be run as given by a builder that may not `cd`

- **Evidence:** the brief gives "Acceptance tests (in the worktree): `python3 <base>/plugin/scripts/shop features test
  -q tests/scenarios/test_shop.py -m "r24"`", relative paths to be run from the worktree, while the build prompt says
  "no cd (give absolute paths…)". Run from the base checkout it tests the base's files; with `--root` appended it is
  broken; the builder spent requests 6-8 and read pytest's whole help to find `-c <worktree>/pytest.ini --rootdir
  <worktree>`.
- **Cost:** 3 requests and ~9 k tokens carried for 70 requests, about $0.20 of the build's $2.49.
- **Proposed fix (requirement terms):** a line that a task's acceptance command in the batch brief names the task's
  worktree as its context folder (`shop --root <worktree> features test …`, as the lint command names it), so it runs
  as given from any folder; likewise a chore's check, with its paths under the worktree.

### D2: every program agent's first prompt carries the plugin's SessionStart output, the item names table included

- **Evidence:** 11,365 characters (~4.1 k tokens) in each builder's first prompt, 7,689 in the reviewer's: the live
  directives (which the build prompt already gives) and the names table of the repository's items, meant for talking
  with the person. A usual subagent gets no SessionStart output. Run 10 carried it too (11,311).
- **Cost:** about $0.07 for a 77-request build, $0.15 over the run; more on a larger backlog.
- **Proposed fix (requirement terms):** a line that a program's agent node runs with no session-start text of the
  plugin's (its directives given once, in its prompt); or a line that the session-start hook gives the names table
  only to a session that talks with the person.

### D3 (run 10's E2, still open): every agent starts cold

- **Evidence:** first request 15,152 of 15,154 tokens written by each builder, 10,746 of 10,748 by the reviewer; t1
  and t2 started 0.03 s apart. The usual builder reads 6.4 k of its first 10.9 k from the cache.
- **Cost:** about $0.05 an agent, $0.15 over the run.
- **Proposed fix (requirement terms), optional:** a line that when a node run starts two agents at once, the second
  starts once the first's first request has returned, so it reads the shared prefix from the cache.

### D4 (small): `shop features test --help` prints pytest's whole help

- **Evidence:** 28,512 characters, the largest single tool result of the run (request 7 of t1).
- **Proposed fix (requirement terms):** a line that `features test --help` says the options it reads itself (and that
  the rest go to pytest) in a few lines, not pytest's help.

### Observations (not defects of the program)

- **The features audit took 120 s** (run 10: 21.9 s) at a load of 2-5; i1450 adds handlers and a feature, so more
  steps were audited. The builder later re-ran it on `features/shop.feature` only.
- **The review renders an item title holding an id with that id's name substituted inside it**: "(i1265 "Experiment:
  batches.run's graph run through the LangGraph a…" run 10 E1)". Cosmetic.
- **The review's three observations** are i1450's to settle (hardening a missing `--root` folder, `measure show`'s
  relative path, the untested tools); none is a defect of the program.
- No harness mistake, no re-entry; nothing merged, no real PR.

## The decomposition scripts

In the session's scratchpad, `/tmp/claude-1000/s/389907778180/scratchpad/i1451-pair1/decomp.py` (read-only):

- `python3 decomp.py <transcript.jsonl>`: header (agent, model, effort, requests, cost, prompt first/mean/last and
  growth, writes by TTL, reads, output and thinking), the first prompt's parts, tool calls by kind with their result
  characters, and each denial, refusal or error with its request.
- `--requests` adds one line a request (time, prompt, growth, writes 5 min / 1 h, reads, output, thinking, cost, the
  calls it made with their result characters); `--calls` one line a tool call.
- `python3 decomp.py --row <transcript.jsonl> …`: one table row per transcript.
- A transcript is a `claude -p` session's
  `~/.claude/projects/-home-vscode-shopsystem-bdd-shopfloor--shop-scratch-i1451-pair1-shopfloor/<session>.jsonl` (this
  run: t1 `9a01e2d9-d0a1-4365-b73a-46ed12fd91e9`, t2 `361e02d3-8399-4a96-87fb-01e023d1be0d`, review
  `123ab2bd-a9d3-4d1a-af9d-1b7de5921c17`) or a Claude Code subagent's
  `~/.claude/projects/-home-vscode-shopsystem-bdd-shopfloor/<session>/subagents/[workflows/<wf>/]agent-<id>.jsonl`.

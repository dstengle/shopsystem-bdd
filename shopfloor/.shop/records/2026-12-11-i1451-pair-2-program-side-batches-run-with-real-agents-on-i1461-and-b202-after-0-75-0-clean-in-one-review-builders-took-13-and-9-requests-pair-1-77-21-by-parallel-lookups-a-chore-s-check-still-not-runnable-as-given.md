---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1451-pair-2-program-side-batches-run-with-real-agents-on-i1461-and-b202-after-0-75-0-clean-in-one-review-builders-took-13-and-9-requests-pair-1-77-21-by-parallel-lookups-a-chore-s-check-still-not-runnable-as-given
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1451 pair 2, program side: batches.run with real agents on i1461 and b202 after 0.75.0: clean in one review; builders took 13 and 9 requests (pair 1: 77, 21) by parallel lookups; a chore's check still not runnable as given

# i1451 pair 2, program side: the compiled `batches.run` with real agents on i1461 and b202, after release 0.75.0

## Outcome in short

**Parity of outcome, in one clean review, after one repair and one look-at.** The program ran batch-361 in the clone
from `batches.run` to `awaiting-merge` with no manual step and no re-entry; the route's `ends` was `{outcome: done}` and
`work batch status` says `batch-361 awaiting-merge … reviews: 1, last clean`. Wall time 982.5 s, agent cost $3.19
(5 agents, 45 requests). Nothing was merged; the gh stub saw `auth status`, `pr create --draft`, one `pr comment` and
`pr ready`.

**0.75.0 cut the program's requests by a factor of five to six.** The builders took 13 (i1461) and 9 (b202 chore)
requests, against pair 1's 77 and 21. They did not join lookups with `&&` as the prompt suggests; they issued 3 to 8
lookups (`sed -n` slices, `grep`, Read, Grep) as parallel tool calls in one request, 4.8 calls a request for i1461
against pair 1's 1.4. Each request now carries more (growth +9,516 tokens a request against +1,377), so cost a request
rose ($0.108 against $0.032) while the requests fell; the build's cost is the sum of its prompts, and that fell. Whether
the usual batch on the same items costs the same is for the usual batch, run next by the main session.

**i1456, i1457 and i1458 held**, i1456 only for the scenario task (D1 below).

## Setup (pair 1's method)

- Base: `main` at `c8abfa3fa0a670cb132de745a15207513235accf` exactly, release 0.75.0 in it. Its ready items: i1461
  (graph-runner r28), b202 (a chore on `tests/scenarios/requests_handlers_issues.py`), i1462 (scenarios r54, r55).
- Bare remote `shopfloor/.shop/scratch/i1451-pair2-remote.git` (given `main` by a push of `c8abfa3fa…:refs/heads/main`
  from the main checkout, HEAD `refs/heads/main`); clone `shopfloor/.shop/scratch/i1451-pair2` with the main checkout's
  git identity.
- Harness `shopfloor/.shop/scratch/i1451-pair2-harness/`: pair 1's scripts copied (copy only), the clone path pointed
  at pair 2. The program and the shop were not changed. `GH_TOKEN` unset, `SHOPSYSTEM_WORK_GH` the stub.
- `work batch start` (116.8 s) made batch-361: t1 i1461 (branch `batch-361-i1461`), t2 b202 (chore). **It moved
  i1462 back to shaped**: "scenarios#r55: its scenario … passes on the lay, before the item is built". So two tasks,
  not three.
- Compile (`shop spec compile --target langgraph --operation batches.run --json`): 1.0 s, `errors: []`, `program.py`
  691 lines (pair 1: 651), the same notices. `run_agent` passes `--settings={"disableAllHooks": true}` (i1457),
  `--append-system-prompt <CLAUDE.md>`, `--model opus`, and build/repair/correct/look-at grant `Read, Glob, Grep, Edit,
  Write, Bash(python3:*), Bash(git:*), Bash(grep:*), Bash(sed -n:*), Bash(head:*)` (i1458); review grants Read, Glob,
  Grep.
- Load (1-minute, every 15 s): builds 2.3-7.5; each whole-suite run of `batches.submit` up to 29.6 and 30.8.

## The run, node by node

| at (s) | node run | outcome | duration (s) |
|---|---|---|---|
| 0.49-0.94 | route, `batches.resume`, route, `work directives --hook` ×2 | done | 0.6 |
| 1.03 | `implementers.build` t1 i1461 | done | 453.8 |
| 1.04 | `implementers.build` t2 b202 (chore) | done | 59.8 |
| 60.95 | `batches.finish` t2 | done | 32.5 |
| 454.95 | `batches.finish` t1 | **refused**, breaking scenario `tests/scripts/test_shop_run.py::test_every_shop_program_is_run_by_the_runner` | 25.2 |
| 480.21 | `implementers.repair` t1 | done (names the new test's sed call in MEANT) | 38.9 |
| 519.26 | `batches.finish` t1 | done | 28.2 |
| 547.51 | `batches.submit` (whole suite) | **refused**, breaking scenario `test_grammar4_guards.py::test_each_context_s_grammar_is_within_its_bounds` ("464 senses' funs for 412 kinds, over 460") | 153.8 |
| 701.86 | `implementers.look at` | done (raised the bound to 464, as the guard file's history does) | 36.7 |
| 738.74 | `batches.submit` (whole suite again) | done, draft PR (stub) | 137.7 |
| 876.57 | `batches.brief` | done | 10.4 |
| 887.13 | `reviews.review` | done, clean, 5 minor observations | 94.9 |
| 982.15 | `reviews.conclude`, route | **ends `{outcome: done}`** | 0.3 |

Shop time in the run about 390 s (submit ×2 291.6, finish ×3 85.8, brief 10.4, route ×14 2.0).

The change (`c8abfa3fa..batch-361`): i1461 adds `plugin/scripts/langgraph_lookups.py` (a checked `sed` put first on the
agent's PATH, refusing `-i`/`--in-place` and running sed in `--sandbox`, which refuses w, e and r), wires it through
`langgraph_nodes.py` and `langgraph_source.py`, scenario handlers, a unit test, code map, changelog. b202 deletes the
two-line `unoverstated` branch from `requests_handlers_issues.py` (no scenario reached it).

Review 1 (clean, 5 minor observations): f1 a shell redirection (`sed -n 1p a > b`, also grep and head) is not checked
by r28's check; f2 `--sandbox` also refuses sed's r command, which only reads, and a sed with no `--sandbox` refuses
every `sed -n`, against the changelog's "a slice that only reads is answered as before"; f3 new text calls a compiled
graph a program (decision 0192); f4 the checked sed has no adapter decision; f5 b202 leaves `unoverstated` and the
branch that feeds it dead, outside the chore's files.

## Agents

| agent | node | wall (s) | cost | requests | mean prompt | first prompt | last (growth) | cache writes 5 min / 1 h | cache reads | output (thinking) | Read / Grep / Glob / Bash / Edit+Write | help reads | denials / refusals / errors |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| batch-implementer | build t1 i1461 | 453.8 | $1.4007 | 13 | 87,089 | 11,665 | 125,863 (+9,516) | 125,861 / 0 | 1,006,266 | 28,503 (7,434) | 11 / 4 / 1 / 31 / 16 | 0 | 1 / 1 / 0 |
| batch-implementer | build t2 b202 (chore) | 59.8 | $0.4759 | 9 | 37,502 | 11,662 | 56,827 (+5,646) | 56,825 / 0 | 280,675 | 6,779 (843) | 2 / 8 / 1 / 20 / 1 | 0 | 0 / 0 / 1 (grep no match) |
| batch-implementer | repair t1 | 38.9 | $0.2057 | 8 | 22,911 | 12,046 | 29,085 (+2,434) | 19,741 / 0 | 163,528 | 3,711 (160) | 1 / 1 / 0 / 13 / 2 | 0 | 0 / 0 / 0 |
| batch-implementer | look at (submit) | 36.7 | $0.2837 | 8 | 32,467 | 12,041 | 40,001 (+3,994) | 30,657 / 0 | 229,065 | 4,228 (333) | 3 / 2 / 0 / 12 / 2 | 0 | 0 / 0 / 0 |
| pr-reviewer | review 1 | 94.9 | $0.8246 | 7 | 69,282 | 8,157 | 104,622 (+16,078) | 104,620 / 0 | 380,338 | 11,271 (3,608) | 20 / 15 / 2 / 0 / 0 | 0 | 0 / 0 / 0 |
| **total** | | 684.1 agent-s | **$3.1907** | 45 | | | | 337,704 / **0** | 2,059,872 | 54,492 (12,378) | | 0 | 1 / 1 / 1 |

Cost a request: i1461 build $0.108 (pair 1 i1450 $0.032); chore $0.053 (pair 1 $0.026); review $0.118 (pair 1 $0.054).
Against pair 1: requests 45 against 109, agent cost $3.19 against $3.62, though this run had two more agents (a repair
and a look-at, $0.49) and other items.

### The new grants and how they were used

| agent | Bash calls using grep / sed -n / head | joined with `&&` | requests with several Read/Grep/Glob calls | parallel calls a request |
|---|---|---|---|---|
| build t1 | 13 (7 `sed -n`, 6 `grep`) | 0 | 5 | 63 calls / 13 = 4.8 |
| build t2 | 13 (9 `sed -n`, 4 `grep`) | 0 | 3 | 32 / 9 = 3.6 |
| repair | 2 | 0 | 0 | 2.1 |
| look at | 0 | 0 | 1 | 2.4 |

`head` was not used. No call joined lookups with `&&`; instead each builder issued its lookups as parallel tool calls
in one request (t1 request 3: 2 `sed -n` slices, 5 whole Reads, 1 `grep`; t2 request 3: 7 `sed -n` slices and a Grep).
That is what cut the requests: the agents read the prompt's "lookups to combine" as "in one turn". No help read (`--help`)
in any agent (pair 1: 2, one of them 28.5 k characters).

### The first prompt: 11.7 k tokens for a builder, no session-start text

| part | pair 2 builder | pair 1 builder |
|---|---|---|
| identity line | 34 | 34 |
| agent definition | 2,844 | 2,840 |
| CLAUDE.md (appended) | 1,941 | 1,938 |
| tool definitions | 4,526 (Read, Glob, Grep, Bash, Edit, Write, placeholder, advisor) | 4,455 |
| context reminders | 444 | 443 |
| the task prompt | 1,528 | 1,330 |
| environment (system message) | 351 | none |
| plugin session-start text | **none** | 4,113 |
| **total** | **11,665, all written** | 15,154, all written |

The reviewer's first prompt is 8,157 (pair 1: 10,748). Every agent still writes its whole first prompt (D5).

### Requests spent on denials and refusals

- t1 request 2: `shop spec explain graph-runner#r28 --root <worktree>` refused: `spec` reads `--root` only before its
  subcommand ("unrecognized arguments"). The builder read the lines another way in the same request batch; no request
  lost alone, ~0.5 k characters (D3).
- t1 request 7: `python3 - <<'EOF' … open(…, "w").write(…)` **denied** under `dontAsk` though `Bash(python3:*)` is
  granted: the permission check does not match a multi-line heredoc to the prefix. The builder wrote the files with
  Write in request 8. One request, about $0.16 (D4).
- t2 request 4: `grep -c` with no match exits 1 and reads as an error; not lost.

## Did 0.75.0 hold?

| fix | item | held? | evidence |
|---|---|---|---|
| build/repair/correct/look-at granted grep, sed -n, head, named as lookups to combine | i1458 | **held** | the compiled grants carry `Bash(grep:*)`, `Bash(sed -n:*)`, `Bash(head:*)`; 28 calls used them across the builders, none denied; requests 13 and 9 against 77 and 21 |
| `claude -p` with `--settings` `disableAllHooks`, no session-start text | i1457 | **held** | `NO_HOOKS` in `run_agent`; no session-start text in any agent's first prompt; builder first prompt 11.7 k against 15.2 k |
| acceptance tests as `shop features test --root <worktree>`; a chore's check with its worktree | i1456 | **held for the scenario task, not as given for the chore** | t1 ran the brief's acceptance command verbatim on its first try ("1 xfailed … outcome: passed"); the chore's check is given as `cd <worktree> && python3 -m pytest … && ! grep -q …`, which the grants do not allow as one call; t2 rewrote it as `shop features test --root <worktree> …` and `grep -c …` (D1) |
| Earlier: CLAUDE.md (i1452), model (i1453), 5-minute cache (i1444), lint `--root --base` | | **held** | CLAUDE.md 5,356 characters appended in every agent; `claude-opus-5-5` throughout; 0 tokens written at 1 hour; both builders ran the lint with `--base c8abfa3fa…` |

## Defects

### D1: a chore's check in the brief starts with `cd` and uses `!`, which a program agent's grants do not run

- **Evidence:** brief line "Chore check: `cd <worktree>/shopfloor && python3 -m pytest -q tests/… && ! grep -q
  unoverstated tests/…`". The build grants allow `python3`, `git`, `grep`, `sed -n`, `head` only; the builder rewrote
  it into two calls of its own. No request lost here, but the check the builder ran is not the one `work batch done`
  runs.
- **Proposed fix (requirement terms):** a line that a chore's check in the batch brief is given in forms a build node's
  grants allow, each path absolute under the task's worktree and no change of folder (`python3 -m pytest -q
  <worktree>/tests/…`, `grep -c <word> <worktree>/<file>`), as the acceptance tests' call is.

### D2: a task's finish passes what the whole suite at submit then refuses

- **Evidence:** t1's finish (25 s, then 28 s) ran the tests its change reaches and passed; the whole suite at submit
  failed the grammar bounds guard (i1461's vocabulary lines put the senses' funs at 464, over 460). It cost a look-at
  agent ($0.28) and a second whole-suite run (138 s at a load up to 31). The first finish refusal (the shop-run guard on
  a new test calling `sed`) was likewise outside the builder's own checks and cost a repair ($0.21).
- **Proposed fix (requirement terms):** a line that a task's finish runs every guard test that reads the files the task
  changed (the grammar bounds for a change under `spec/` or `grammar/`, the runner guard for a new test file), so a
  breaking guard is the task's repair, not the batch's look-at. It is i1464's direction (a finish runs every mechanical
  check itself).

### D3 (small): `shop spec <subcommand> --root <folder>` is refused

- **Evidence:** t1 request 2, "shop spec: error: unrecognized arguments: --root …"; `spec` reads `--root` only before
  its subcommand, where `features test --root` (i1456) reads it after.
- **Proposed fix (requirement terms):** a line that every shop tool reads its context folder option after its
  subcommand as well as before it.

### D4 (small): a multi-line `python3 - <<EOF` call is denied under the build grants

- **Evidence:** t1 request 7, "Permission to use Bash has been denied because Claude Code is running in don't ask
  mode", although `Bash(python3:*)` is granted; the builder used Write next.
- **Proposed fix (requirement terms):** a line that the build prompt says a file is written with the Write or Edit
  tool and that a multi-line shell call is denied; or that the grants' contract in the Claude CLI's contract states the
  heredoc's denial and a test holds it.

### D5 (pair 1's D3, still open): every agent starts cold

- **Evidence:** each builder writes its whole first prompt (11,663 of 11,665; t1 and t2 started 0.01 s apart), the
  repair and look-at 12 k each, the reviewer 8.2 k.
- **Cost:** about 7.5 k × ($5.00 − $0.20)/M ≈ $0.04 an agent, $0.18 over the run.

## Observations

- **The look-at raised a guard's bound** (460 to 464) itself, after reading the guard file's history, where earlier
  commits did the same. It is how the repository has treated this guard, but it is a change no item names.
- **i1461's check leaves redirections open** (review f1): r28 says "a call that writes", and `sed -n 1p a > b` writes.
  For i1461's owner to settle; a follow-up may be needed.
- **A build's wall is mostly tool time now**: t1's 13 requests spanned 452 s, of which requests 9→10 (147 s) and
  12→13 (82 s) were its tests and the audit.
- No harness mistake, no re-entry; nothing merged, no real PR. i1462 was not built (start moved it back to shaped).

## Scripts and transcripts

- Decomposition: `/tmp/claude-1000/s/389907778180/scratchpad/i1451-pair1/decomp.py` (pair 1's, unchanged); the extra
  counts (help reads, joined lookups, new-grant calls, parallel lookups, denials):
  `/tmp/claude-1000/s/389907778180/scratchpad/i1451-pair2/extra.py <transcript.jsonl> … [--list]`.
- Transcripts under `~/.claude/projects/-home-vscode-shopsystem-bdd-shopfloor--shop-scratch-i1451-pair2-shopfloor/`:
  build t1 `7e57e437-c5a2-4726-9a99-83d37672d742`, build t2 `a64f3508-4f71-4c34-98e8-8dcf4b001496`, repair
  `93950ffb-04c1-4f99-afb1-3c9e62dc0a25`, look at `159dc17b-0c51-4d7d-900d-5e06662e01bb`, review
  `4ae51b87-40b9-4270-ae20-b02fb9101ebc`.
- Harness logs: `shopfloor/.shop/scratch/i1451-pair2-harness/runs/pair2.{cmds,agents}.jsonl`, `runs/load.jsonl`,
  the review `runs/pair2/reviews.review-c16a5bcb.json`.

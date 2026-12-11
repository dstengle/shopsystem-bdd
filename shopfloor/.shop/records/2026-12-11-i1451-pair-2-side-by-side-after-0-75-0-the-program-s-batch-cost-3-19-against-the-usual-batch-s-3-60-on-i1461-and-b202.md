---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1451-pair-2-side-by-side-after-0-75-0-the-program-s-batch-cost-3-19-against-the-usual-batch-s-3-60-on-i1461-and-b202
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1451 pair 2 side by side: after 0.75.0 the program's batch cost $3.19 against the usual batch's $3.60 on i1461 and b202

# i1451 pair 2, side by side: after 0.75.0 the program's batch cost less than the usual batch on i1461 and b202

Both sides started from main at `c8abfa3fa`, after release 0.75.0 (i1456, i1457, i1458), with the same ready items:
- i1461, graph-runner r28: a read-only grant refuses a call that writes;
- b202, a chore on `tests/scenarios/requests_handlers_issues.py`.

i1462 went back to `shaped` at the opening on both sides: its r55 passes before it is built. The program ran first, in
the clone `.shop/scratch/i1451-pair2`. The usual batch ran after it, here (batch-361, PR #382, merged). Every agent was
decomposed with pair 1's script.

## Outcome

| | program | usual |
|---|---|---|
| path | t1's finish refused by the runner guard on its new test, then a repair; submit refused by the grammar bounds guard (464 over 460), then a look-at; review 1 clean (5 minor observations) | the same two refusals, a fix and a judge's look-at; review 1 found f1 (Important, fix now: the written sed guard crashes on a long option), then a fix and a clean review 2 |
| wall | 982.5 s | 1,138 s (18 min 58 s) |
| cost | **$3.19** (5 agents, 45 requests) | **$3.60** (`measure batch`, all sessions; 7 working agents $3.34, 89 requests) |

Both sides met the same two guards. Those guards are run only by the whole suite at submit, not by a task's finish
(i1464).

## Per agent

| role | program: requests, cost | usual: requests, cost |
|---|---|---|
| build i1461 | **13**, $1.40 | **36**, $1.59 |
| repair i1461 (runner guard) | 8, $0.21 | 6, $0.13 |
| build b202 (chore) | 9, $0.48 | 15, $0.33 |
| look at (grammar bounds) | 8, $0.28 | 9, $0.35 (judge) |
| review 1 | 7, $0.82 | 8, $0.55 |
| fix f1 | none | 11, $0.23 |
| review 2 | none | 4, $0.16 |

## What changed since pair 1

1. **The program's builders now take fewer requests than the usual implementers.** With grep, sed -n and head granted
   and named as lookups to combine, the i1461 builder made 4.8 tool calls a request, as parallel calls in one turn.
   It took 13 requests against the usual implementer's 36. In pair 1 it was 77 against 47. Each request is larger
   (prompt growth +9.5k a request against +2.4k), but because a build's cost grows with the square of its requests,
   fewer, larger requests cost less in all. The chore went the other way ($0.48 against $0.33), with 8 Greps that
   returned 30k chars.
2. **The first prompt is smaller.** It is 11.7k tokens against 15.2k, now that no session-start text is in it
   (i1457). It is still written cold, about $0.035 an agent.
3. **The program's reviewer now costs most.** It read 14 whole files (156k chars) where the usual reviewer read 4
   (96k), and cost $0.82 against $0.55. The reviewer's tools are unchanged (Read, Glob, Grep); it is the one agent the
   grants did not touch.
4. **The quality question stays open.** The usual review found a real defect in the usual implementation (f1). The
   program's review of a different implementation of the same line was clean. One pair cannot tell a better
   implementation from a weaker review.

## Where i1451 stands

Across pairs 1 and 2, after 0.75.0, the program's batch is at the usual batch's cost or below it. The gap pair 1
measured is closed by i1456, i1457 and i1458. Still to do:
- the reviewer's whole-file reading;
- the cold first prompt of every agent;
- the guards that only the submit runs (i1464, which helps both drivers);
- whether the program's reviews are as sharp as the usual's. That needs repeated runs on fixed tasks, which is
  epic-4's evaluation suite (i1460), not more live pairs.

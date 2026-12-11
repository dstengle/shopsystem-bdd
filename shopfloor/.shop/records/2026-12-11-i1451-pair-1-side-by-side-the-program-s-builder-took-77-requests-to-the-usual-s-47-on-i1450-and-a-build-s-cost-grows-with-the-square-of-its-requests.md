---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1451-pair-1-side-by-side-the-program-s-builder-took-77-requests-to-the-usual-s-47-on-i1450-and-a-build-s-cost-grows-with-the-square-of-its-requests
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1451 pair 1 side by side: the program's builder took 77 requests to the usual's 47 on i1450, and a build's cost grows with the square of its requests

# i1451 pair 1, side by side: the program's batch-359 against the usual batch-359 on i1450 and b290

Both sides started from main at `b0938f36b`, after release 0.74.0, with the same two ready items:
- i1450, shop r24: the shop program reads a context folder given before the plugin tool;
- b290, a chore on `tests/scenarios/world_order.py`.

The program ran first, in the clone `.shop/scratch/i1451-pair1`. The usual batch ran after it, here (PR #380, merged).
Every agent transcript of both sides was decomposed by the same script (program side's record: its `decomp.py`).

## Outcome

| | program | usual |
|---|---|---|
| got to | awaiting-merge, review 1 clean (3 minor observations) | awaiting-merge after review 1 found f1 (Important, fix now), a fix and a clean review 2; merged |
| wall | 787 s | 937 s (15 min 37 s) |
| cost | $3.62 (3 agents) | $2.74 (`measure batch`, all sessions; agents alone $2.62) |

The usual review found a real defect: `shop --root <folder> features <sub>` passes `--root` on to subcommands that
ignore it, so they answer for the current folder's context. The program's reviewer, on a different implementation,
noted three minor gaps of the same family (`migrate` and `features` crash on a missing folder; `measure show` reads a
relative path; only `work` is tested). One pair cannot say whether either reviewer is the sharper; both found the
`--root` hand-off incomplete.

## Per agent

| role | program: requests, mean prompt, cost | usual: requests, mean prompt, cost |
|---|---|---|
| build i1450 | 77, 76.2k, **$2.49** | 47, 47.7k, **$1.18** |
| fix f1 (i1450) | none | 14, 25.0k, $0.32 |
| build b290 (chore) | 21, 31.0k, $0.54 | 18, 25.7k, $0.44 |
| review 1 | 11, 50.3k, $0.60 | 10, 40.3k, $0.42 |
| review 2 | none | 7, 31.3k, $0.26 |

The prompt grows about the same per request on both sides (i1450's build: +1,377 against +1,296 tokens a request;
the chore: +1,418 against +1,407). So cost per request is at parity, as in run 10. The difference is the number of
requests, and the cost of a build grows with the square of it: each request rereads everything before it. 77 requests
against 47 is 1.64 times as many requests, and 5.75 M cache-read tokens against 2.17 M is 2.65 times as many, which is
1.64 squared.

## Why the program's builder takes more requests

1. **Its tools look up one thing a call.** The program grants Bash only `python3` and `git` (i1419's narrow grants),
   so its builder searched and read with the Grep, Read and Glob tools: 33 Greps, 17 Reads and 31 Bash calls, 81 calls
   in all. The usual builder, whose Bash is not narrowed, did almost everything in 45 Bash calls (one Read), each one
   often a pipeline of several lookups (`grep -n … ; sed -n …`). The same knowledge cost the program about 36 more
   calls, roughly the 30 extra requests.
2. **Its acceptance check cannot be run as the brief gives it** (program side's D1). The brief gives a relative path
   "in the worktree" and the build prompt forbids `cd`. Three requests were lost finding a form that runs, and 28.5k
   characters of pytest help stayed in the context for 70 requests (about $0.20).
3. **Its first prompt is 4.4k tokens larger and cold** (D2, D3). The plugin's session-start text (directives and the
   names table, about 4.1k tokens) is in every program agent's prompt and in no usual subagent's. Every program agent
   writes its whole first prompt to the cache, where a usual subagent reads 6.4k of it. That is about $0.15 to $0.20
   a run.

Cause 1 is most of the gap. It is a trade: the narrow grants keep a program agent from running anything but the shop
and git, and the usual subagent has no such limit. Widening them, for example to read-only `grep` and `sed -n`, is a
decision about isolation, and the person has said to use the shop's tools rather than basic shell tools (directive-26).

## Proposed

- **i1456:** the acceptance command and a chore's check in the brief name the task's worktree as their folder, so they
  run as given without `cd` (D1).
- **i1457:** a program's agent node runs with no session-start text, the directives given once in its prompt (D2).
- **To decide (the person):** whether a program builder's Bash grants include read-only search and slice tools, or the
  build prompt teaches it to batch its lookups (several Greps or Reads in one turn, as parallel tool calls), so that
  one request covers several lookups. The second keeps the isolation and can be measured in pair 2.
- One pair only: i1451 wants at least three, and the next pair waits for i1456, i1457 and the call above.

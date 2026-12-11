---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-11-i1265-run-10-side-by-side-the-usual-batch-357-parked-b277-where-the-program-built-it-cost-per-request-at-parity
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-11
---

# i1265 run 10 side by side: the usual batch-357 parked b277 where the program built it; cost per request at parity

# i1265 run 10, side by side: the usual batch-357 on b205 and b277 against the program's batch-357 in the clone

Both sides started from main at `089c32761`, after release 0.73.0, with the same two ready items:
- b205 "Sharpen two weak assertions of the CNL 4 foundation tests", a chore;
- b277 "A count's counter-example in a response refuses a scope of more than one act instead of keeping only the
  first Then", scenarios r54.

The program ran first, in the clone, and the usual batch ran after it, in the main checkout. They did not run at the
same time.

## Figures

| | program (clone, batch-357) | usual (main, batch-357, PR #378) |
|---|---|---|
| got to | awaiting-merge, both items built, review 1 clean (2 minor observations), 0 manual steps | awaiting-merge with b205 only; b277 parked with a question; review 1 clean (0 findings); merged |
| wall | 665.8 s | 573 s (9 min 33 s) |
| opening | 32.2 s + 0.9 s compile | 33 s |
| agent cost | $3.24 (3 agents) | $2.24 (4 planning $0.09, 2 implementing $1.92, 1 review $0.23) |
| b205 chore build | $0.29, 12 requests | in the $1.92 of the two implementers |
| b277 | built in 81 requests, $2.44 | the implementer read the generator and the corpus and returned a question; the item was parked |
| whole-suite test runs | 1 (149.8 s) | 1 (2 min 11 s) |

## What the pair shows

1. **The cost per request is at parity.** The program-side record measured this: no 1-hour cache writes, and prompts
   per request at 1.1-1.25 times the usual's. 0.73.0 closed the per-turn gap that runs 8 and 9 found.
2. **The remaining cost difference is the b277 build, and it is a difference of judgement, not of runtime.** The
   program's builder built r54 as worded in 81 requests. The usual implementer found the same flaw that the program's
   reviewer later noted only as minor observation f1: r54's condition ("a requirement has an upper bound and obliges at
   least two acts") also holds for items#r106, which generates correctly today, and no line reaches
   `spec_steps4_counter.upper`'s `[:1]` cut. It asked whether to reword r54 or drop the item, and the item was parked.
   The program's change would have reached the person's merge with a line that refuses a correct generation, and with
   its refusal placed in the facts translation, so the logic check reads such a line as unread.
3. **One sample.** Two agents of the same definition can judge the same item differently. The program's graph has a
   park path (i1358's seven paths include park), and its builder did not take it. This run does not show whether the
   program's build prompt makes a question less likely than the usual brief does. It is noted for the next run, not
   called a defect.
4. **The item was badly shaped.** The shaping wave readied r54 without checking that a line reaches the case. The
   session took the shaper's question ("refuse the whole feature or skip the group?") as a detail and did not ask
   whether the case is reachable. b277 is now withdrawn.

## Where i1265 stands

Parity of outcome was reached in runs 8, 9 and 10, and parity of cost per request was reached in run 10. What is left
between the program and the usual batch is per-item judgement, which these figures cannot separate from chance. The
adapter can be called finished for i1265's question. Whether batches move to it is i1271's research.

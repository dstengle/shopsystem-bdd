---
id: measurement/missingmass.io/shopsystem/shopsystem-bdd/2026-12-12-replay-trial
kind: measurement
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-12
---

# Five delivered items rebuilt with Sonnet through the graph runner: the replay works, the build costs 0.62 of Opus's, and one review is no steady judge of either

Five items delivered by the graph runner with Opus 5.5 as the builder (batches 375, 377, 378, 379, 380) rebuilt on 2026-12-12 with Sonnet 5.5 as the builder, through the same graph, from the commit each batch was opened at. Each ran in a clone that held no later commit, with a local remote and the evals' stand-in for gh; no builder's tool call names the real repository. The live run is the Opus arm. Only the build ran on Sonnet: repairs, corrections and reviews ran on Opus in both arms. One run an arm of each item, so nothing here is a rate.

| batch | item | Opus: run, build, fix now | Sonnet: run, build, fix now |
|---|---|---|---|
| 375 | i1510, lines reworded | $2.38, $1.62, 0 | $1.63, $0.93, 0 |
| 377 | i1502, the audit's crash | $2.15, $1.53, 0 | $1.64, $0.98, 0 |
| 378 | i1464, the finish's checks | $5.96, $4.91, 0 | $5.93, $3.73, 1 |
| 379 | i1521, the fifteen clashes | $2.72, $0.87, 1 | $2.74, $0.40, 0 |
| 380 | i1522, lines that cover another | $5.76, $3.40, 1 | $4.71, $1.60, 2 |
| all | | $18.97, $12.33, 2 | $16.65, $7.64, 3 |

Every rebuild ended done with a clean last review.

What the counts hide:

- The review of Sonnet's 379 found nothing to fix, but the build has the fault the live review found in Opus's: a directive that is not live, promoted to an item that does not exist, is refused naming the directive. Both builders made it and one review of two saw it. A count of one review's findings is no steady judge.
- Sonnet's 378 took an audit that did not run as clean; Opus's refuses. Sonnet's 380 missed a cover where the trigger names two things; Opus's finds it (tried on the review's case). Opus's 380 missed one that Sonnet's review does not speak of, the values a closed list leaves.
- The finishes of Sonnet's 379 and 380 were refused six times, test_check_scale among the failed tests each time, at a load above the machine's 32 processors that the session caused by running three batches at once. The repairs that followed cost $2.58 together, and are in the figures above.

What it shows of the method: a replay of a delivered item works and needs no written task; it costs about $3.30 an item and arm. Before a run of about 20 (some $130 for both arms), the judge has to be better than one review: each fault found in one arm's build is looked for in the other's, and the faults the history knows of an item are looked for in both. Runs at once are held to what the machine carries.

A by-product: the repair of 380 made the brave solve of spec logic decide the shown atoms first. Tried on main, spec logic's output is the same to the byte and test_check_scale's file takes 7 s in place of 16.

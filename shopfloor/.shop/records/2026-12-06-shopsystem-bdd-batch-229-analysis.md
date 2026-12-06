---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-06-shopsystem-bdd-batch-229-analysis
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-06
---

# shopsystem-bdd, batch-229: analysis

# shopsystem-bdd, batch-229: analysis

Plugin 0.51.0. 2026-12-05 19:03 to 20:59 UTC. Measurement: .shop/records/measurements/2026-12-05-batch-229.md. Compared with: .shop/records/measurements/2026-12-05-batch-228.md.

## The delivery

| total | value |
|---|---|
| wall time | 1 hour 56 minutes 25 seconds |
| session time | 1 hour 1 minute 38 seconds |
| output tokens | 199687 |
| new input tokens | 1298323 |
| cache-read tokens | 36088652 |
| cost | 17.70 |
| test runs | 3 |

| role | sessions | session time | output tokens | new input tokens | cache-read tokens | cost |
|---|---|---|---|---|---|---|
| planning | 12 | 37 minutes 44 seconds | 102021 | 764258 | 17094478 | 9.28 |
| implementing | 1 | 19 minutes 33 seconds | 78199 | 389988 | 17848438 | 7.08 |
| review | 2 | 1 minute 40 seconds | 10197 | 111297 | 666381 | 0.89 |
| fixing | 1 | 2 minutes 41 seconds | 9270 | 32780 | 479355 | 0.45 |

Digression (the starting session's other work in the window): 85 requests, 47 minutes 2 seconds, 4.40.

## Against batch-228

| total | batch-228 | batch-229 | ratio |
|---|---|---|---|
| cost | 4.33 | 17.70 | 4.08 |
| planning cost | 2.64 | 9.28 | 3.52 |
| implementing cost | 1.36 | 7.08 | 5.21 |
| review cost | 0.34 | 0.89 | 2.63 |
| digressions cost | 0.77 | 4.40 | 5.69 |
| changed lines | 489 | 771 | 1.58 |
| reviews | 1 | 2 | 2 |
| items | 1 | 1 | 1 |

## Findings and defects

| finding or defect | grade | item | earliest it could have been caught | cited |
|---|---|---|---|---|
| f1: $SHOPSYSTEM_GF_DEB installed GF from any local file with no sha256 check, asked by no line | Important | b1085 | the task: no requirement line asked for an override, so the implementer added a path no line governs | .shop/batches/229/review-1.md |

## Items parked

none

## Observations

- Of the 12 planning sessions only one is the batch's driver (ac2d6a1be819320dd, 1.42); the other eleven are general-purpose agents the starting session ran in the window for other items (shaping b1092, b1094, b1093, b1095, b258, b394/b507, b521, b1100, the new-user backlog review, persona critique 1), 0.52+1.65+0.87+0.63+0.83+0.67+1.70+0.38+0.30+0.28 = 7.83. (sessions table)
- Without them the batch cost 17.70 - 7.83 = 9.87, 2.28 times batch-228's 4.33. (totals; compare)
- The implementer's one session made 142 requests and read 17848438 cache tokens for 7.08, 5.21 times batch-228's implementing cost, on 1.58 times the changed lines. (cost by role; compare)
- Wall time was 1 hour 56 minutes against 1 hour 1 minute of session time across all sessions. (totals)

## Candidates

- Try: measure batch counts as a batch's planning only the agents whose description names the batch (batch-<n> ...), and every other agent of the window as a digression. Rests on: the first observation. It worked if: planning cost of a batch run beside shaping work falls to its driver's sessions (here 1.42 + 0.03), with digressions rising by the same amount.
- Try: an item whose lines need an outside artifact the session has not handled (here GF's real .deb) is tried once at shaping, so the implementer meets no unknown format. Rests on: the third observation. It worked if: implementing cost per changed line moves toward batch-228's (1.36 / 489).

## Not counted

The implementer's time split between its own work and waits on background suite runs, and the stretch in which its completion notice reached the starting session and not the driver, are not counted: the measurement gives session time, not idle time within a session. The cost of the zstd fallback work inside the implementer's 142 requests is not separable without reading the transcript.

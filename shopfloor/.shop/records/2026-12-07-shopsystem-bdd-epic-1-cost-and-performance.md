---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-07-shopsystem-bdd-epic-1-cost-and-performance
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-07
---

# shopsystem-bdd, epic-1: cost and performance

# shopsystem-bdd, epic-1 (batches 268–276): cost and performance

Plugin 0.57.0 (this repository's own code). Window 2026-12-07 00:02:02Z – 02:46:20Z. Measurements:
`.shop/records/measurements/2026-12-07-batch-268.md` … `-batch-276.md`. Compared with: batches 255–264 (the ten measured before
the testing fixes of batches 265–266).

## The delivery

| batch | items | changed lines | wall | cost | planning | implementing | review | fixing | reviews | findings C/I/M | fix now | test runs | test s | opening s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 268 | b1208 | 1372 | 27m44s | 5.65 | 0.24 | 4.56 | 0.69 | 0.16 | 2 | 0/0/5 | 1 | 4 | 262 | 35 |
| 269 | b1211, b1214 | 502 | 17m49s | 3.38 | 0.70 | 2.26 | 0.42 | 0.00 | 1 | 0/0/2 | 0 | 4 | 238 | 39 |
| 270 | b1209 | 611 | 17m41s | 2.49 | 0.14 | 1.54 | 0.62 | 0.19 | 2 | 0/1/2 | 1 | 3 | 188 | 67 |
| 271 | b1213 | 432 | 9m58s | 1.74 | 0.23 | 1.19 | 0.33 | 0.00 | 1 | 0/0/2 | 0 | 2 | 112 | 146 |
| 272 | b1210 | 709 | 17m08s | 3.92 | 0.42 | 3.00 | 0.50 | 0.00 | 1 | 0/0/3 | 0 | 2 | 117 | 37 |
| 273 | b1097 | 747 | 22m55s | 5.60 | 0.92 | 3.36 | 1.10 | 0.22 | 2 | 0/1/3 | 1 | 3 | 208 | 82 |
| 274 | b1215, b1216 | 516 | 11m54s | 2.58 | 0.48 | 1.73 | 0.37 | 0.00 | 1 | 0/0/2 | 0 | 3 | 114 | 87 |
| 275 | b1212 | 217 | 9m50s | 1.84 | 0.34 | 1.09 | 0.41 | 0.00 | 1 | 0/0/2 | 0 | 2 | 129 | 23 |
| 276 | b1217, b1218 | 53 | 5m56s | 1.42 | 0.42 | 0.66 | 0.34 | 0.00 | 1 | 0/0/2 | 0 | 3 | 93 | 18 |
| **all** | **12** | **5159** | **140m55s** | **28.63** | **3.89** | **19.39** | **4.77** | **0.58** | **13** | **0/2/23** | **3** | **26** | **1460** | |

Tokens across the nine: output 399626, new input 2879529, cache read 59036333. Main-session digressions in the batch
windows (the shaping and readying done alongside): 1.71 + 0.17 (271), 0.48 + 0.81 + 0.30 (273), 0.19 + 0.15 (275) = 3.81.
b1216 (the README examples) is in no epic and rode in batch-274.

## Against batches 255–264

| | 255–264 | epic-1 | per item, 255–264 | per item, epic-1 |
|---|---|---|---|---|
| items | 25 | 12 | | |
| changed lines | 4832 | 5159 | 193 | 430 |
| wall | 207m27s | 140m55s | 8m18s | 11m45s |
| cost | 45.09 | 28.63 | 1.80 | 2.39 |
| cost per 100 changed lines | 0.93 | 0.55 | | |
| implementing | 31.70 | 19.39 | 1.27 | 1.62 |
| review | 6.10 | 4.77 | 0.24 | 0.40 |
| test runs / minutes | 42 / 39.6 | 26 / 24.3 | | |
| Important findings / fix now | 4 / 5 | 2 / 3 | 0.16 / 0.20 | 0.17 / 0.25 |

## Findings and defects

No Critical finding. Three batches needed a second review (268, 270, 273), each from one fix-now finding; batch-270's
and batch-273's were Important. No defect after merge is recorded yet.

## Items parked

none. b1097 and b1212 came back from `work batch start` before building, each with a line that already passed; each was
fixed and readied again in the main session, counted under digressions where it fell in a window.

## Observations

- The epic's items were about twice the size of the earlier ones (430 changed lines an item against 193), and cost 33%
  more an item (2.39 against 1.80) but 41% less per 100 changed lines (0.55 against 0.93).
- Implementing is 68% of the cost (19.39 of 28.63); review 17%, planning 14%, fixing 2%.
- batch-268 (the epic model, 1372 lines) and batch-273 (the `i<n>` ids) are 40% of the cost (11.25 of 28.63).
- Test time a run is unchanged: 56 s (1460 s over 26 runs) against 57 s before (2374 s over 42).
- batch-271's opening took 146 s, against 18–87 s for the others: line parse 41 s and grammar 4 compile 35 s, as its item
  brought new vocabulary.

## Candidates

- Try: split an item over ~700 changed lines into two before its batch. Rests on: batch-268 and batch-273. It worked if:
  the cost per batch's highest stays under 4.00 and fix-now findings stay at 0 or 1.
- Try: reuse the grammar 4 the item's readiness check already compiled when the batch opens. Rests on: batch-271's opening.
  It worked if: an opening with new vocabulary stays under 60 s.

## Not counted

The shaping waves between batches (the `shopfloor-shape` workflows for b1209–b1215, b1210, b1217, b1218) outside any
batch window; the brainstorming; the release. The measurement priced every request (no unpriced ones).

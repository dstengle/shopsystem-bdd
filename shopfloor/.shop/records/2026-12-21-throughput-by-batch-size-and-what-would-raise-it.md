---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-21-throughput-by-batch-size-and-what-would-raise-it
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-21
---

# Throughput by batch size, and what would raise it

## Question

How throughput changes with the items in a batch, and whether grouping items of similar size would raise it (quote-443).

## Measured, batches 470 to 533 of shopfloor, waits for merges and gaps between batches left out

| items in the batch | batches | delivered an hour | changed lines an hour |
|---|---|---|---|
| 1 | 47 | 2.6 | 2,118 |
| 2 | 9 | 5.6 | 2,292 |
| 3 or more | 8 | 7.2 | 2,515 |

Items an hour rise more than lines an hour, so part of the gain is that the items of larger batches are smaller.

## Simulated

The 93 items with a kept run log, each with its estimate and its measured minutes of build, repair and finish, drawn in 400 random orders. A batch takes its slowest item's minutes and 9 for the shared steps. The estimate follows the minutes with a rank correlation of 0.56. The model leaves out dependencies, parks, review rounds, epics and a busier machine, and holds the time of the shared steps the same whatever the batch's size, so it favours larger batches.

| change | items an hour |
|---|---|
| none, limit 1500, ten items ready | 8.2 |
| similar sizes preferred | 8.2 |
| similar sizes only | 7.7 |
| review limit 1000 | 6.0 |
| review limit 2250 | 11.1 |
| review limit 3000 | 13.6 |
| shared steps 6 minutes in place of 9 | 9.3 |
| no item over 12 minutes | 10.3 |
| builds and repairs a quarter quicker | 9.8 |

## Conclusion

Grouping by size gains nothing and is not built. The review limit is the strongest lever, then items that take over 12 minutes.

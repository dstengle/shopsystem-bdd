---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-review-limit-of-this-shop-is-2250-estimated-lines-tried-for-five-batches
kind: design-decision
summary: "A batch of this repository takes items up to 2250 estimated changed lines, not 1500, for five batches, then the figure is kept or taken back by the faults found after their merges."
date: 2026-12-22
status: accepted
tier: requirement
enforced_by: [batches#r131]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-review-limit-of-this-shop-is-1500-estimated-lines]
source: [quote-460, quote-430]
by: "the person, 2026-12-22"
---

# 0235. The review limit of this shop is 2250 estimated lines, tried for five batches

## Context

Since the limit of 1500, 39 items were merged in 17 batches, 2.3 a batch against 1.3 before. A simulation of 93 items put the items built an hour at 8.2 with 1500 and 11.1 with 2250, the review limit being the strongest lever found. The figures of measure compare: batch-525, under 1000 to 1500, had 1181 changed lines, one Important finding, two reviews and cost 2.93 dollars an item; batch-542, already 2164 lines with generated files, had no Important finding, two reviews and cost 3.61 dollars an item in the same 21 to 24 minutes.

## Decision

[review] size of this repository's .shop/delivery.toml is 2250 for the next five batches of shopfloor that merge after batch-544. After the fifth, the faults found after their merges, their findings to fix, their reviews and their cost an item are set beside those of batches 526 to 543: it goes back to 1500 if more faults were found after a merge for each item, else it stays. The plugin's default and the other contexts stay as they are.

## Alternatives

Staying at 1500: items of medium size stay one or two to a batch. 3000, which the simulation put at 13.6 items an hour: too large a step for what one review reads well, with nothing measured there.

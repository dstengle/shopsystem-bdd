---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/the-review-limit-of-this-shop-is-1500-estimated-lines
kind: design-decision
summary: "A batch of this repository takes items up to 1500 estimated changed lines, not 1000, so three or four small items with lines fit in one batch."
date: 2026-12-21
status: superseded
tier: requirement
enforced_by: [batches#r131]
source: [quote-431, quote-430]
by: "the person, 2026-12-21"
---

# 0228. The review limit of this shop is 1500 estimated lines

## Context

Batches of 487 to 523 held 1.3 items each while batch_size allows 7. batch-525 was opened with four small ready items and took two: they were estimated at 980 lines, and a third at 575 would have passed 1000. Over 112 batches from batch-400 the estimate is 1.03 times the lines changed at the median, and 1.68 times the lines outside generated files, which are all a reviewer reads of a change since i1781.

## Decision

[review] size of this repository's .shop/delivery.toml is 1500. At the median that is about 900 lines a reviewer reads, and about 1250 or more in a quarter of the batches that fill it. The plugin's default stays 1000. The figure is looked at again once several batches of three or more items have merged, by their reviews, their findings to fix now and their cost an item, and again when i1796 changes what the estimate counts.

## Alternatives

Keeping 1000: most batches of small items with lines stay at two. Cutting the estimate's shares to count only what a reviewer reads (i1796): a better measure, but work to build first. No limit but batch_size: a batch of large items would pass what one review reads well.

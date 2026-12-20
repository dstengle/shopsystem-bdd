---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-497/review-2
kind: review
batch: batch-497
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/542
head: 21b1eb90d3e06ceb77daedf8b07ae8c87edc596c
range: e5a6b93187b5a60aae8559084b2438b083d6620a..21b1eb90d3e06ceb77daedf8b07ae8c87edc596c
result: clean
---

# batch-497 review 2

## Verdict

The fix corrects f1. r505 is retired for r518, which refuses every violation except a `v_s3` group that another item of the batch holds, so it no longer contradicts r516. The code already behaved this way, and every citation of r505 has moved to r518. No fix is needed; there is one observation.

## Findings

### f4 Minor observation: the item file does not hold r518 or the retirement of r505
- item: i1758
- where: -
The risk I checked was that the fix's line exists only on the branch. `.shop/backlog/i1758.md`, in both the base checkout and the batch's worktree, still holds only g516 and g517. It has no r518 and no `retires:` entry for r505. The capability file, the feature, `cli.toml` and the corpus all have r518 at the head, and the corpus cites it as `From: i1758 r518`.

i1709 recorded its own retirement in its item file, as `retires: [r505 r500]`. A reader tracing r518 back to i1758 does not find the line there.

The head is correct after the batch's rebuild and merge, so nothing is lost in this pull request. To close the gap, add g518 and the retirement of r505 to the item through `shop work`.

## Earlier findings
- f1: fixed

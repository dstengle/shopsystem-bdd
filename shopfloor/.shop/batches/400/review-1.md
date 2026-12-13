---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-400/review-1
kind: review
batch: batch-400
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/421
head: 1824a34e8958ce561967d2a88f64e45908090d99
range: 50e027bb82d9a33e18a9eb4a9de23c314af52240..1824a34e8958ce561967d2a88f64e45908090d99
result: clean
---

# batch-400 review 1

## Verdict

The batch builds i1581's chore and all four lines of i1576 (pages#r48 to r51), and nothing needs fixing before the merge. No test was removed or weakened, no check got worse than at the base, and the size is within the limit. There are two observations, both about artifacts an item names in the plural.

## Findings

### f1 Important observation: an item that cites "quotes 292 to 295" gets no quote on its requirement's page
- item: i1576
- where: shopfloor/plugin/scripts/spec_page_why.py:42
The risk I checked was whether `cited` finds the quotes that real items name. It takes only what `Shop.mentions` finds, and a quote is found there only as `quote-<n>` or by its full id (`NAMES` and `MENTIONS` in plugin/scripts/spec_pages.py).

Nine items of this shop's backlog name their quotes as "quotes 292 to 295": i1555, i1556, i1565, i1571, i1573, i1574, i1575, i1576 and i1581. i1576, the item that asks for this, is one of them. Where that is the only form used, the requirement's page shows no words of the person's, with nothing to say one was missed.

Reproduction, from reading: `python3 plugin/scripts/shop work open pages#r49 --json` should give an empty `cites`, as the notes of i1576 hold no `quote-<n>`.

This is not a wrong answer against r49. The vocabulary defines an artifact mention as an artifact name written in the text, and "quotes 292 to 295" is not one; the recogniser is also older than this batch. Fix, as an item of its own: either read the plural and range forms as mentions, or have the notes of an item write `quote-<n>` for each.

### f2 Minor observation: of "decisions 0115 and 0122" only the first is linked
- item: i1576
- where: shopfloor/plugin/scripts/spec_page_why.py:42
This has the same cause. The design-decision form, `(?:design-)?[Dd]ecisions? (?P<number>\d{4})`, matches the first number after the word and none after it. At least 15 older items write a list this way, for example b540, b543, b548 and b563. A requirement one of them brought shows the first decision under "Why it is here" and leaves out the others, unless the item names them elsewhere in a form that is read. A partial list reads as a whole one. The fix belongs with the one above.

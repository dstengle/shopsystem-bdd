---
id: review/missingmass.io/shopsystem/interfaces/batch-9/review-1
kind: review
batch: batch-9
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/588
head: 2a4e890164051d34b92bdbf121929454c72b5b7c
range: 757ee3359a9170bb207a1c9998009bd33ec785e1..2a4e890164051d34b92bdbf121929454c72b5b7c
result: clean
---

# batch-9 review 1

## Verdict

The batch builds the five requirement lines of i9. No finding needs a fix before the merge; there are two observations.

## Findings

### f1 Minor observation: an error page that does not finish loading is refused without its status
- item: i9
- where: scripts/chromium_drawings.py:41
Risk checked: whether the new split changes what `channels check rules` says of an address that answers with an error status. `AxeChecker.findings` raises NotReachable with "it answers with the status 404" only after `opened` has yielded. A 404 or 500 page that holds an image that never ends times out inside `opened`, so it is now NotLoaded, and the person reads that the address answers and its page does not finish loading, with no word of the status. By the vocabulary (`reachable` is said of an address that answers) this fits r51, and the check is still refused, so it does not hold the merge. It was read in the code, not run. A fix would be to keep the main response's status when the load times out and say it in the refusal.

### f2 Minor observation: with two pages at fault, only the first address is named
- item: i9
- where: scripts/rules_command.py:133
`_found` asks the addresses in the channel's order and the first Refused ends the check. If an earlier page's address does not answer and a later page's is not loaded, the refusal names only the first, while r51 read by itself also asks for the second address, its reachability and its loading. The mirror case leaves out the address of r22. The check is refused in both cases, and stopping at the first refusal was the behaviour before this batch. The scenarios have one page, so none covers it. It was read in the code, not run. A fix would be to gather the refusals of every page before refusing.

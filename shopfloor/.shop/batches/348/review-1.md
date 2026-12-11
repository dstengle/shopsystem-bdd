---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-348/review-1
kind: review
batch: batch-348
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/369
head: 171db74ebae83e443f7314476f88d96c08f235e0
range: 8562f89bbace5679a1ec17581020c4869f9b7bcb..171db74ebae83e443f7314476f88d96c08f235e0
result: clean
---

# batch-348 review 1

## Verdict

The batch builds all four lines of i1428. A finding's `- item: <id> "<title>"` is now read as that id, and any other item value is refused with the `reply outside the findings form` reason (review-guarantees r18, r17). `work batch reviewed` keeps a count of the batch's refused concludes and clears it on a conclude done (r381, r382). `work batch route --from reviews.conclude --outcome refused` asks for the review again at most once in a row (r380). The checks in Runs passed at `Head:` and at the base. The size is within the limit. No test is removed or weakened. The code map has rows for both new files and for the changed ones. There is nothing to fix now; two observations follow.

## Findings

### f1 Minor observation: the batch.js driver still ends the run on a refused conclude
- item: i1428
- where: plugin/workflows/batch.js:128
r380 is built only in the routing decisions (`batch_route_conclude.review_again`), which a driver reaches through `work batch route`. The batch.js workflow is the near-term driver of decision 0177. It runs `work batch reviewed` through a runner agent and throws `the review was not concluded` when that is refused, so it never asks the reviewer again. I checked this because the item says "batches.run sends the reviewer back once". The line is met by the graph's transition, which is what the item's notes ask for ("reviews.conclude refused has no transition in batches.run"). A batch run through batch.js still stops on a reply outside the findings form, as runs 5 and 5b did. A later item could have batch.js follow the route on a refused conclude.

### f2 Minor observation: a refused conclude with no reason code is counted under its whole message
- item: i1428
- where: plugin/scripts/batch_refusals.py:262
`concluding` counts `why.reason or reason(why)`. `Refused.reason` defaults to the full message when no reason is given (plumbing/shop_refused.py:17), so the fallback `reason(why)` never runs. A refusal without a code is therefore kept under its whole message, which can span several lines. `finishing` and `submitting` use the first line instead. This changes nothing for r380, whose reason is the `reply outside the findings form` code. It only affects how the kept reason reads for other refusals. Fix if wanted: use `reason(why)` when `why.reason == why.spelled()`.

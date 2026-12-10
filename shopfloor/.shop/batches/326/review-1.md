---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-326/review-1
kind: review
batch: batch-326
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/347
head: 4c830c26ce7efc2cd46ea5240a368e78181c811f
range: be63242e2b69854e2b24e2d5b148751108b71b8f..4c830c26ce7efc2cd46ea5240a368e78181c811f
result: fix-now
---

# batch-326 review 1

## Verdict

The batch builds r333 and r334. One finding to fix: it adds routing decisions for seven more batches.run lines, but none of those lines' scenarios run them, which goes against decision 0193. There is also one observation.

## Findings

### f1 Important fix now: the new routing decisions of r267, r269, r284, r285, r287, r311 and r312 are checked by no scenario of their lines
- item: i1381
- where: plugin/scripts/batch_route_review.py:15
Decision 0193 (judgement, accepted) says each routing decision "is code, built in batches like any other code, and checked by the scenarios its requirement lines compile to". The decision itself gives the reason: ten defects passed "because their scenarios run work batch advance, whose batch_next makes up what they leave out".

This batch adds a routing decision for each of these lines in `batch_route_review.py`: `brief_submitted` (r284), `review_briefed` (r285), `conclude_reviewed` (r267), `correct_concluded` (r312), `concluded` (r287), `submit_corrected` (r269) and `repair_conflicting` (r311). Only r334's scenario was moved to `work batch route` (`batches_handlers_route_review.py`). The scenarios of the other lines still run `work batch advance` and read `batch_next`'s step. The code map rows for `batches_handlers_driven_review.py`, `batches_handlers_driven_brief.py` and `batches_handlers_driven_conflict.py` say so, and the diff changes none of their Whens. So these seven decisions are exercised only by the unit tests in `tests/scripts/test_batch_route_review.py`, which mock `batch_queries` and `batch_findings`.

The item's own Notes plan this step: "their scenarios' When moved from work batch advance to work batch route". A wrong precondition in `correct_concluded` or `concluded` would pass every scenario. That is the gap decision 0193 was written to close.

Fix: route the scenarios of r267, r269, r284, r285, r287, r311 and r312 through `work batch route --from <node> --outcome <outcome> --reply <file> --json`, as `batches_handlers_route_review.py` does for r334, and read each Then from the route's `requests` or `ends`, with each request's `lines` naming the scenario's own line. If that is too large for this batch, take the seven decisions out of this batch and carry them in a follow-up item that moves their scenarios with them.

### f2 Minor observation: a concluded review that leaves the batch building with every open fix-now finding already cited returns neither a request nor an end
- item: -
- where: plugin/scripts/batch_route_review.py:44
`correct_concluded` (r312) corrects only what `batch_queries.unfixed` returns, which is open `fix now` findings that no commit cites. `concluded` (r287) ends the run only when `batch_findings.open_findings` is empty.

Take a batch in `building` where every open `fix now` finding is cited by a commit made after the review. `work batch route --from reviews.conclude --outcome done` returns `returned` with `requests: []` and `ends: null`, and the run has no next node. I found this by reading `route()` in `plugin/scripts/batch_route.py`, lines 141-149, which collects the decisions' results without checking that any were made.

No line names this state today. A guard there, or a line for it, would keep the graph from stalling silently.

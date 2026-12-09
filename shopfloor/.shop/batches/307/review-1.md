---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-307/review-1
kind: review
batch: batch-307
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/329
head: 98c7495035d8af8c08f3218f89817bf46ede369c
range: a6d8f01d487667999d7251c96da541cf1bbbe0dd..98c7495035d8af8c08f3218f89817bf46ede369c
result: clean
---

# batch-307 review 1

## Verdict

The batch builds i1316's three lines (batches r286, r287, r288). It retires r281 and r282 correctly, adds the model and vocabulary entries, regenerates the feature scenarios, adds a code-map row and stays under the size limit. Every check in `## Runs` passed, as it did at the base. There is nothing to fix now; two observations follow.

## Findings

### f1 Minor observation: a finding the driver never corrects is reported `open` for good
- item: i1316
- where: plugin/scripts/batch_finding_status.py:256
`statuses` treats a finding as `corrected` only in two cases: a later review says it is `fixed`, or `batch_fix.for_finding` finds a commit citing it. `for_finding` only looks at `batch_findings.open_findings`, and that list leaves out three kinds of finding:
- findings triaged `observation` or `drop`;
- findings whose item is no longer `in-batch` (parked);
- every finding of a batch that is no longer in `batch_plan.OPEN`, which is the case once the batch is `awaiting-merge`, merged or abandoned. See the risk below.

So `review findings` keeps showing those as `open`, even on a batch that is waiting for its merge. This does not break r286 or r287: both lines filter on `fix now`, and `_unfixed` still drives the poll. But a reader of `review findings`, such as the LangGraph adapter that decision 0190 has read the state whole, gets `open` findings nobody will ever correct.

Risk verified: `open_findings` returns `[]` for a batch outside `batch_plan.OPEN` (batch_findings.py:266-268). On a batch in that state, a fix-now finding that was cited by a commit but never confirmed by a re-review goes back to `open`.

Reproduction:
1. Run `work batch reviewed` with a reply that has one `fix now` finding.
2. Commit a fix citing `Finding: f1`.
3. Run `work batch abandon`.
4. `work batch next --json` then reports f1 as `open`.

### f2 Minor drop: the poll reads the findings' commits twice
- item: i1316
- where: plugin/scripts/batch_next.py:286
`poll` now calls `batch_fix.for_finding` twice: once through `_unfixed` (line 281) and again inside `batch_finding_status.statuses`. Each call runs `git log` once per open finding's branch. The result is correct; it just doubles the git calls on every advance step. Passing `cited` in from `_unfixed` would avoid the second read, but that means changing both functions' signatures for little gain.

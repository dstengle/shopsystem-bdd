---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-381/review-1
kind: review
batch: batch-381
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/402
head: 13ffd8d08176f3a532d5637baf9865fad5ecfa1b
range: e4b98a288518e852d7c9f175e6337675f31ff61d..13ffd8d08176f3a532d5637baf9865fad5ecfa1b
result: clean
---

# batch-381 review 1

## Verdict

The change builds all eight of i1494's requirement lines, r19-r22 of review-guarantees and r451-r454 of batches. Retiring r17 and r380 is matched by successor lines and tests, and no test was removed or weakened. I found nothing to fix before the merge; there are four observations.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1494
- where: -
The brief gives 46 files, +1312 -342, against a limit of 1000 changed lines. i1494 is the batch's only item and makes all of it. Much of the count is the findings form moved out of batch_findings.py into batch_findings_form.py, the regenerated grammar corpus and the new tests. The item's own notes estimated 500 to 800 lines and named the batch workflow's side as the part to split off if it grew.

### f2 Minor observation: a malformed item line on a fix now finding is told as two slips, the second untrue
- item: i1494
- where: plugin/scripts/batch_findings.py:86
I read `item_of` and `parse_findings`. For `- item: b1 Abandon` on a `fix now` finding, `item_of` takes the slip of the line and returns None. The check here then adds a second slip, `a fix now finding names - item: -`, though the reply never wrote `-`. The `SLIPS` list in test_review_slips.py expects both. The reviewer's one mend turn is told something false about its reply, though mending the first slip clears both. Possible hardening: skip the second check when the item line itself was a slip.

### f3 Minor observation: some places the change does hold are refused
- item: i1494
- where: plugin/scripts/batch_place.py:15
I read `PLACE`, `hunks` and `unheld`; these inputs go wrong:

- A path holding a space or a parenthesis, as `docs/my file.md:3`, is matched only from its last such character (`file.md:3`), so it is refused even when the line is in a hunk.
- Two touched files with no line, as `a.py, b.py`, are looked up as one path and refused.
- A file the diff gives no `---`/`+++` or rename line, as a binary file or a new empty one, is never in `hunks`, so a bare path to it is refused.

In the other direction, `a.py:1, b.py` never checks `b.py`. A wrong refusal costs one mend turn, and the reviewer can write `- where: -`, so none of these holds the merge.

### f4 Minor observation: a torn line in the run log breaks the mend in place of failing it
- item: i1494
- where: plugin/scripts/langgraph_log.py:54
The risk I checked is a run killed while it appends to `node-runs.jsonl`, which a second run of the batch then appends to. `last_session` calls `json.loads` on every line with no guard, so a partial line raises inside the `reviews.mend` node run. The mend then does not end `failed`, so r454's fresh review does not follow. `measure_batch_graph.read` passes over such a line in the same file. Possible hardening: pass over a line that is no entry here too.

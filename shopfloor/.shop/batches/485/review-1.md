---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-485/review-1
kind: review
batch: batch-485
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/530
head: 6cd67836b4385a24516aa0c202c37e21c3b1c84c
range: b303189cd643c984d3bc27331f5ab4e96e55a311..6cd67836b4385a24516aa0c202c37e21c3b1c84c
result: clean
---

# batch-485 review 1

## Verdict

The batch builds pages#r89 for i1729. The work page's work completed column now reads only the five batches merged last (`MERGED = 5`, passed to `spec_batch_merges.last`), so git is asked for a merge date five times instead of once for every merged batch. Scenario g89 checks that i17 of batch-12 and i1 of batch-4 are left out: they were merged before the last five (pages_front_testing's `RECENT`, five batches). r85 is retired and r89 added, by a new id, as decision 0085 asks. The code-map row is updated. All five runs pass at `Head:` as at the base. The change is 9 files and 146 lines, under the 1000-line limit. One small observation, which does not hold the merge.

## Findings

### f1 Minor observation: pages.md loses its `unbuilt:` line instead of keeping `unbuilt: []`
- item: i1729
- where: spec/capabilities/pages.md:10
Commit c26f062ec removed the whole `unbuilt: [r89]` line from the front matter of spec/capabilities/pages.md. It did not write `unbuilt: []`, which every other capability keeps (aggregates.md, backlog.md, batches.md and others) and which pages.md had at the base. The runs pass, so the readers seem to treat a missing key as empty. Still, the file no longer has the form the other capabilities share, and the next batch that marks a pages requirement unbuilt has to add the key back. Fix: write `unbuilt: []` back on the line after `retired:`.

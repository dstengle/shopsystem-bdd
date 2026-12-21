---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-526/review-1
kind: review
batch: batch-526
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/569
head: 6f56815407573f4757cb73106e2b49fd5f6d61dd
range: f51aa8bad98dc81f297a02e6aa9d0aff7b61327e..6f56815407573f4757cb73106e2b49fd5f6d61dd
result: clean
---

# batch-526 review 1

## Verdict

The batch builds the four items' lines. The runs that passed at the base still pass, and the change is within the size limit. There is nothing to fix before the merge; two observations are recorded.

## Findings

### f1 Minor observation: an excerpt can come from a file of the same name at the repository's top
- item: i1792
- where: shopfloor/plugin/scripts/batch_findings_whole.py:29
The risk I checked was whether the excerpt and the check of a finding's place read one path the same way. They do not. `Change.lines` in batch_place.py takes the first path from `told` that the batch's change touches. `Excerpts.lines` takes the first path from `told` that exists on the branch, and `told` tries the repository's top before the context folder.

Take a finding at `README.md:3`, told from the context folder, in a change that touches only the context's README.md. It is accepted as held. If the repository's top also has a README.md, `read-findings` then shows the top file's lines (review-guarantees r26, r30).

I found this by reading the code, not by running it. In this repository I saw no such pair of tracked files: README.md and CLAUDE.md are at the top only, so nothing is wrong today. A shop whose context folder has its own README.md would meet it.

Fix: in `Excerpts.lines`, try first the paths of `told` that are in `self.change.hunks`, then the others.

### f2 Minor observation: a "changes nothing" clash can name a change both lines oblige
- item: i1794
- where: shopfloor/plugin/scripts/spec_findings.py:163
The rule `cl(A,B,change)` in plugin/grammar/check.lp leaves out a change that the quiet line itself obliges (`not own(A,E)`). `beside` takes the other line's first change without that condition.

Take two lines on one trigger. One says "change nothing and keep a tag"; the other says "change nothing, keep a tag and keep a note". The clash is over the note, but the reason given would be that the second line obliges the service to keep a tag, which both lines oblige.

Both lines are still named and the command does not break, so the item's fault is mended. The code before this batch also picked the first change without this condition. I found this by reading the rule and the code, not by running it.

Fix: for the `change` kind, skip an event that the line with the end also obliges.

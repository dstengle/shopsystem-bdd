---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-537/review-2
kind: review
batch: batch-537
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/589
head: a9c10aaeb9300cc8beb743f41d9c09fd3716227c
range: 3edf55e645bab70e097a253287b24d11804cf7a3..a9c10aaeb9300cc8beb743f41d9c09fd3716227c
result: clean
---

# batch-537 review 2

## Verdict

The fix closes f1. A correction routed `done` is kept with the head of the last review before any decision reads the finding's status, so the settler's amendment then counts as the finding's correction and the finish submits the batch. An amendment whose correction has not completed still corrects nothing, and a completion from before a later review is ignored. A unit test and a path test cover this, and every check in the brief passed. No new finding.

## Findings

None.

## Earlier findings
- f1: fixed

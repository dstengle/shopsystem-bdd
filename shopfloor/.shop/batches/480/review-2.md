---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-480/review-2
kind: review
batch: batch-480
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/523
head: 2494e3a6b05785299c707b7dc1c7da16270e4248
range: 77e4c1af8f282e667e72c797c89a1dfd4cdc1a6d..2494e3a6b05785299c707b7dc1c7da16270e4248
result: clean
---

# batch-480 review 2

## Verdict

The fix answers f1. Commit 216e0ae30 removes the `try/except` around `questions.ask_about_slice` in `_asked`. A `Refused` from the questions port now reaches the run unchanged. The fix also takes out the module docstring's clause, the function docstring's clause and the code map row's wording about that refusal. Nothing else in the batch's tree names the removed reason or wording, `questions.ask about slice failed`. No test or scenario checked it either, so none is removed or weakened. The rebuild commit f79ad5a80 drops the `questions.ask about slice` node from `spec/adapters/graph.toml`, but the head commit puts it back. The node is still at `spec/adapters/graph.toml:50`, and the range's net change holds only the two files of the fix. Every run passed at `Head:` as at the base, and the change is well under the size limit.

## Findings

None.

## Earlier findings
- f1: fixed

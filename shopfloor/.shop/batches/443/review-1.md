---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-443/review-1
kind: review
batch: batch-443
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/475
head: c83557ff0a68a869b8cdf57ed5f7e6a5398866b6
range: 0cd815447860ad7d709e7c046f7b0d621a202b72..c83557ff0a68a869b8cdf57ed5f7e6a5398866b6
result: clean
---

# batch-443 review 1

## Verdict

The batch builds i1655 as its notes ask. The lines evaluations r1-r4 and r6-r8 (g1-g4, g6-g8) are retired in the capability's `retired:`. The measurement model loses evaluation, arm, variation, baseline, standard task, attempt, quality, verdict, hidden check and the operation `compare arms`, and cost and duration keep only `has → trend (one)`. Their vocabulary entries are gone, and `measurement.compare arms` is out of cli.toml's `[unexposed]`. evals/, tests/evals/, measure_evaluation.py, test_measure_evaluation.py, evaluations_handlers.py and test_evaluations.py are deleted, along with their code-map rows and the `evals/test_attempt_review.py::notes` entry of test_shop_run.py. The apply commit, not a hand edit, removed features/evaluations.feature, and `features generate --check` passed. A grep of the Tree for `measure_evaluation|evals/|evaluations_handlers` outside `.shop/` finds only decision 0215, kept as history. The import-linter and pytest config name none of the deleted files. The corpus's `meet#2` → `meet` change and writing-requirements.md's matching edit follow from removing the second sense of *meet* (`attempt.meets`). Every run passed at Head and at the base. The size is the one observation.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1655
- where: -
`## Size` gives 241 files, +55 -12345, over the limit of 1000 changed lines. Nearly all of it is i1655's deletion of evals/, tests/evals/, measure_evaluation.py and its tests, which the item asks for whole. The new lines (+55) are well within the limit.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-442/review-1
kind: review
batch: batch-442
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/474
head: 23955695c0466359eaa3b9e0daec2932c1a1b118
range: 3829b9d5b30b163d412b1d9bd6264da4bbc2b126..23955695c0466359eaa3b9e0daec2932c1a1b118
result: clean
---

# batch-442 review 1

## Verdict

The batch builds applying#r76 for i1664, and I found nothing to fix. `features_generate.retired` is the old check from `features`, now in a shared module, so `generate`, `--check` and `--preview` all use the same test. `batch_generator.generate` returns None for a capability whose every line is retired, both in-process and through the tree's own generator (`done.stdout or None`). `spec_apply.generated` then deletes that capability's feature file and lists the deletion among the changed paths.

The g76 scenario's handler is `tests/scenarios/applying_handlers_retire_all.py`. It commits a capability with one live line and its feature, applies an item that retires that line, and asserts that the feature is gone and listed in `changed`. `test_features_generate.py` adds a test that `--preview` of a capability whose every line is retired prints nothing. A risk I checked: `batch_reached.prepared` (through `generate_all`) could now receive None from `generate`. It already skips None, and it only handles capabilities that the batch's items do not add lines to, so nothing it does changes.

No test is weakened. The new `retired` monkeypatch in `test_batch_generator.py` only stops the in-process test from reading a capability file that does not exist. The `.feature` change passes `features generate --check`. The new Python file has its row in the code map. Every changed file stays under 300 lines, and the change is 157 lines, under the 1000 limit. Every run passed at `Head:` as at the base.

## Findings

None.

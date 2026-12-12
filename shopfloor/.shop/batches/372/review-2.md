---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-372/review-2
kind: review
batch: batch-372
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/393
head: 1893c21fd9231a8eab14fe0d29f3022851b9bcdb
range: 9d30cf34ad3c438aad22a48546c74363c28d118a..1893c21fd9231a8eab14fe0d29f3022851b9bcdb
result: clean
---

# batch-372 review 2

## Verdict

The three findings are fixed, each with a test that covers its failure. Nothing to fix now; two observations on the fixes. The runs the brief gives all passed. They do not include the test suite or the provider-marked contract scenario for print#r7, so I checked neither.

## Findings

### f6 Minor observation: a review whose own reviewer is not found is given the wait of an earlier review's session
- item: i1474
- where: shopfloor/plugin/scripts/measure_batch_startup.py:111
With no dispatch found for review k, `reviewed_last` takes the latest review node run's session that ended at or before review k's record. It does not check that the session ended after review k-1's record. If review k's own reviewer left no transcript, or was dispatched with another description, an earlier review's session is used.

Reproduction, from reading the code, with the helpers of `test_measure_batch_startup.py`:

```python
waited(tmp_path, recorded(tmp_path, 600, 1200), [at(560, session="s1")], {}, review_runs("s1"))
```

This gives `[40, 640]`. Review 2's wait is measured from review 1's reviewer, where "not found" (`None`) is the true answer. The fix f3 asked for has this edge, and it needs a missing or misnamed reviewer, so it does not hold the merge. Hardening: also require the session's last request to be after the record of review k-1.

### f7 Minor observation: the code map's row of the Claude CLI contract test does not name print#r7
- item: i1474
- where: shopfloor/docs/reference/code-map.md:156
The row of `tests/scripts/test_claude_cli_contract.py` lists what the test covers up to print#r6. The fix added the print#r7 scenario and its steps: the session id given is the final result's, and its transcript is kept. The test's docstring was updated and the row was not. Fix: add print#r7 (i1474) to the row. The line number is the diff hunk's.

## Earlier findings
- f1: fixed
- f2: fixed
- f3: fixed

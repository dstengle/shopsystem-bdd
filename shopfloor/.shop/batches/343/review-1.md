---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-343/review-1
kind: review
batch: batch-343
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/364
head: fcf8bb7ebe50fd0ca7b0ff2b0b7556544962eeae
range: fd0e3868b7e68bd06e8844a3c9194e580d8679ac..fcf8bb7ebe50fd0ca7b0ff2b0b7556544962eeae
result: fix-now
---

# batch-343 review 1

## Verdict

The batch builds graphs r77 and r78 (i1276) and batches r375 (i1362). One finding to fix: a commit cited to i1276 takes a scaling test out of every test run.

## Findings

### f1 Important fix now: test_check_scale's four-copies test is taken out of every run under i1276
- item: i1276
- where: tests/scripts/test_check_scale.py:53
Commit 02cc7fb6a adds `@pytest.mark.timing` to `test_a_four_times_scaled_spec_grounds_near_linear_and_in_time`. `pytest.ini:4` has `addopts = ... -m "not fixture and not timing and not provider"`, so the test no longer runs in the default suite that `work batch done` and `work batch review` gate on. At the base it ran there, because `live_logic` is not deselected. b1197 says timing tests run nowhere else: no check decision names them and the release runs no tests. In effect this is a skip added to a test.

Neither graphs r77 nor r78 asks for this change, yet the commit cites i1276. The commit message itself says the slowdown shows on main's spec as on the batch's. The flakiness belongs to b1054, which main's recent annotation opened to "find why" the check's time grows faster than its rules.

Fix: revert the mark on i1276's branch. Whether the test is re-gated or the bound changed is b1054's work.

### f2 Minor observation: r375's "join" is a fourth sense of a word already used for graph pairs
- item: i1362
- where: spec/vocabulary/execution.md:160
The new entry `join → relation kept change.joins` sits beside `requirement group.joins` (specification), `drafting.join graph` and `epics.join` (tracking). The corpus rebuild therefore renamed the existing group-joins-operation atom to `join#2` in applying r73, checking and drafting. The r375 line, "a kept change of the task joins a requirement group", reads close to "a requirement group joins an operation" but means "writes a `graph:` line by hand". The checks pass, so nothing is broken today. A more specific verb, such as "writes the graph pair of", would keep the two relations apart for anyone reading the lines.

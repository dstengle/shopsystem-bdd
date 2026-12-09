---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-304/review-1
kind: review
batch: batch-304
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/326
head: a62b6f5a6a2e5b3e97f13e92e99bebdcd23bdf96
range: 2284a84a78edd2e30a88f7c909ed6d3643e5d2ec..a62b6f5a6a2e5b3e97f13e92e99bebdcd23bdf96
result: clean
---

# batch-304 review 1

## Verdict

The batch builds both of i1298's lines. r58's pairing in `check.lp` finds a refusal or failure beside a change on one trigger as an L1, and r59's `takes(I,W)` names each line an If line takes precedence over without making it a finding. r5 is retired under r59 as decision 0085 requires. The checks that ran passed, as they did at the base. Nothing needs fixing now; there are four observations.

## Findings

### f1 Minor observation: the old r5 world row is no longer used
- item: i1298
- where: tests/scenarios/design_model_check_worlds.py:259
The row `(("capability has requirement", "requirement override requirement"), capability("overriding"), {})` built r5's scenario, and this batch removed that scenario. The only scenarios left that say "overrides the requirement" are r59's, which the new PRECEDENCE row matches first because it sits earlier in TABLE, and the `model explain` one at features/consistency.feature:126. That one has no "capability has requirement" step, so it is served by the row at line 260. The row at line 259 now looks unreachable, and vulture cannot see that because it is a table entry. Remove it with the next work on these worlds.

### f2 Minor observation: 14 new L1s in this repository's own spec are parked only as questions in conftest
- item: i1298
- where: tests/scripts/conftest.py:33
The new check finds real overlaps in the live spec: twelve pairs in batches (r109, r229-r235), directives r3/r6 and handoffs r7/r9. They were added to `EXPECTED`, which lets the live-logic tests pass over them. This follows the file's existing practice ("each why is a question for the person"), so it is not a weakened test. But no backlog item holds these questions: I searched `.shop/backlog` for the ids and found only b1120, which is about something else. Until someone answers them they live only in a test file. File one idea that holds the questions, so that rewriting the lines as If lines, or answering which refusal takes precedence, gets onto the backlog.

### f3 Minor observation: the `precedence` key in `--json` is not tested
- item: i1298
- where: plugin/scripts/spec_solve_precedence.py:411
The CHANGELOG promises `precedence` in `--json`, but only the text form is asserted (tests/scripts/test_check_requests.py and the r59 scenario). No test reads `as_json`'s `{"precedence": [{"id", "if"}]}`, so its shape could change and no test would notice. Add one assertion on `report(findings, True)` beside the text test.

### f4 Minor observation: no test run is among the given runs
- item: -
- where: -
`## Runs` lists size, tools check, features generate --check, bindings and decisions --check, but no pytest run. Nothing given here shows that the new r58/r59 scenarios, the two tests in test_check_requests.py, the README's `docs:` examples and the live-logic tests with the new EXPECTED entries pass at `Head:`. I could not check them because I run nothing; the merge should rest on a pytest run.

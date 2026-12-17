---
id: design-decision/missingmass.io/shopsystem/evals/the-hidden-checks-are-held-to-their-reference-solutions-wrong-builds-and-the-sample-by-evals-check-tests
kind: design-decision
summary: "U1-U3 are verified by the check tests, which run each hidden check on its reference solution, its wrong builds and the sample product."
date: 2026-12-17
status: accepted
tier: check
enforced_by: [tests/checks/test_checks.py::test_a_check_passes_on_the_reference_solution, tests/checks/test_hard_checks.py::test_a_check_passes_on_the_reference_solution, tests/checks/test_hard_checks.py::test_a_check_fails_on_a_wrong_build, tests/checks/test_checks.py::test_a_check_fails_on_the_sample, tests/checks/test_hard_checks.py::test_a_check_fails_on_the_sample]
verified_by: [check]
rests_on: [U1, U2, U3]
---

# 0001. The hidden checks are held to their reference solutions, wrong builds and the sample by evals' check tests

## Decision

Each hidden check is run by tests/checks on the reference solution of its standard task, which it passes (U1), on each wrong build kept for it, which it fails (U2), and on the sample product, which it fails (U3); a hidden check that does either the other way fails the suite.

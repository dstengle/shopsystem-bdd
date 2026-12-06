---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/python-files-stay-at-300-lines-sized-by-tools-size
kind: design-decision
summary: "Every tracked Python file stays at 300 lines or fewer; tools size --limit 300 names each one over it, and the suite fails on one."
date: 2026-12-06
status: accepted
tier: check
enforced_by: [tests/scripts/test_decision_checks.py::test_every_tracked_python_file_is_300_lines_or_fewer]
verified_by: [check]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/python-files-stay-at-300-lines]
by: "the session, before b3's batch, at the person's directive-24 (quote-187)"
---

# 0180. Python files stay at 300 lines, sized by tools size

## Context

b3 makes every command exit 0 but on a crash (decision 0156); 0076 said tools size exits 1.

## Decision

Every tracked Python file stays at 300 lines or fewer; tools size --limit 300 prints each one over it with its line count, and the suite fails on it.

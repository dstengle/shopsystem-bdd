---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-refusal-leaves-by-one-path-at-the-outcome-refused
kind: design-decision
summary: "Every refusal of every command reaches one base exception, shop_refused.Refused, and leaves through one catch at the outcome refused, naming the reason and changing nothing."
date: 2026-12-06
status: superseded
tier: check
enforced_by: [tests/scripts/test_refusal_path.py::test_every_refusal_class_reaches_the_one_base, tests/scripts/test_refusal_path.py::test_a_refused_command_exits_0_naming_the_reason_and_changes_nothing]
verified_by: [check]
rests_on: [U17]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/one-refusal-path]
by: "the session, before b3's batch, at the person's directive-24 (quote-187)"
---

# 0178. Every refusal leaves by one path, at the outcome refused

## Context

b3 makes every command exit 0 but on a crash (decision 0156); 0091 named the exit 1 of a refusal and the test that checks it, which b3 renames.

## Decision

Every refusal of every command is a shop_refused.Refused (re-exported as shop_files.Refused); the other Refused classes and batch_git.GitFailed are its subclasses. Each tool catches the base once and answers at the outcome refused, naming the reason. A refusal is raised before anything is written, or what was written is put back (U11). What exit the outcome refused gives is decision 0156's, kept in the CLI adapter's contract. The path is tested once, by tests/scripts/test_refusal_path.py.

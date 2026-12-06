---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-refusal-leaves-by-one-path-migrate-s-included
kind: design-decision
summary: "Every refusal of every command, migrate's write failure included, is a shop_refused.Refused and leaves through the tool's one catch at the outcome refused, naming the reason and changing nothing."
date: 2026-12-06
status: accepted
tier: check
enforced_by: [tests/scripts/test_refusal_path.py::test_every_refusal_class_reaches_the_one_base, tests/scripts/test_refusal_path.py::test_a_refused_command_exits_0_naming_the_reason_and_changes_nothing, tests/scripts/test_refusal_path.py::test_a_refusal_of_another_modules_class_is_caught_by_each_tool]
verified_by: [check]
rests_on: [U17]
supersedes: [design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-refusal-leaves-by-one-path-at-the-outcome-refused]
by: "the batch-254 t2 agent building b204, at the person's directive-24 (quote-187, quote-188)"
---

# 0181. Every refusal leaves by one path, migrate's included

## Context

0178's enforced_by named tests that passed while migrate caught its own migrate_write.Failed, which was no Refused, outside the base (b204).

## Decision

Every refusal of every command is a shop_refused.Refused (re-exported as shop_files.Refused); the other Refused classes, batch_git.GitFailed and migrate_write.Failed are its subclasses. Each tool catches the base once, in its respond path, and answers at the outcome refused, naming the reason; no tool catches a refusal of its own outside it. A refusal is raised before anything is written, or what was written is put back (U11). What exit the outcome refused gives is decision 0156's, kept in the CLI adapter's contract. The path is tested by tests/scripts/test_refusal_path.py, a refusal of another module's class raised inside each tool, migrate included, among its cases.

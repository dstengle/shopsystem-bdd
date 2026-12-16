---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-449/review-1
kind: review
batch: batch-449
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/481
head: 137e0e0cddcc08f91a3719d509be8ed492279854
range: cf4aa084e4e179744bc63f50c5b54d72ad0b632a..137e0e0cddcc08f91a3719d509be8ed492279854
result: fix-now
---

# batch-449 review 1

## Verdict

The batch builds i1668's five lines: work ready passes an item's new operations in a context with no command line (r167, r168), an apply writes no table of them (r77, r78), and spec check skips v_a1 there (r225). One finding to fix: an apply in a context with no command line drops the whole CLI block of the item, not only the tables of the operations the item's model lines add, which goes against applying r10, r11 and r13.

## Findings

### f1 Important fix now: an apply with `cli: absent` drops every CLI block of the item, against applying r10, r11 and r13
- item: i1668
- where: shopfloor/plugin/scripts/backlog_adapter.py:183
In a context whose index says `cli: absent`, `backlog_adapter.lay` skips any block whose port is `cli`. So none of the item's operation tables and none of its `withheld:` operations reach `spec/adapters/cli.toml`, for any operation.

Applying r78 asks for less. It only asks that no adapter contract hold a table of an operation that a model line of the item specifies and the domain model does not hold yet. Three live lines carry no `cli` condition and still govern an absent context:
- r10: "While an item holds an operation table … keep an adapter contract that holds the operation table".
- r13: the same, for a table under requirement ids a capability holds.
- r11: "While an item holds an operation … keep no operation table of the operation", which the skipped `withheld` loop is what enforces.

Reproduction from the code: in a context with `cli: absent` and an existing `cli.toml`, an item that runs `--expose` on an operation the model already holds (r10) is applied and its table is silently not kept. An item that withholds an operation the contract tables (r11) is applied and the table stays.

No line of the batch asks for either behaviour, and the item's notes ask only that new operations need no table or withholding.

Fix: in a context with no command line, skip only the tables of the operations the item's model lines add that the domain model did not hold before. `backlog_adapter_ops.lay` already computes these as `new` and takes them out. Lay the rest of the CLI block as before, and add a scenario or test of an absent context with a table of an existing operation.

### f2 Minor observation: v_a2–v_a4 are switched off with `cli: absent`, beyond what checking r225 says
- item: -
- where: shopfloor/plugin/scripts/adapter_cli_check.py:66
`problems` returns nothing when `context_cli.absent(root)`, so v_a2, v_a3 and v_a4 are skipped as well as v_a1. Checking r225 only says that an operation with no table in any adapter contract does not fail the check, which is v_a1.

For example, in a context with `cli: absent`, a leftover `cli.toml` table of an operation the model does not declare (v_a2) or naming a command the program lacks (v_a3) now passes `spec check` without a word.

This matches the person's choice in i1668's notes ("spec check's adapter rules (v_a1-v_a4) do not apply to it"), so it does not hold the merge. But no requirement line states it, so nothing checks it. A line, or a warning that names a CLI contract kept in a context with no command line, would make it checkable.

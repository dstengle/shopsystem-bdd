---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-202/review-2
kind: review
batch: batch-202
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/223
head: 1df9bfec22699f3ab3071c7fbbbaa4ad722a0da1
range: bcf06df5eaa2ed49d2013c2040f6753171e0b8ab..1df9bfec22699f3ab3071c7fbbbaa4ad722a0da1
result: fix-now
---

# batch-202 review 2

## Verdict

f1 is fixed and its test is sound. The rebuild commit that landed with the fix undid b677's correct command-line contract for `product.reassign`; one finding to fix.

## Findings

### f3 Important fix now: the rebuild made cli.toml give spec reassign two options the command does not have
- item: b677
- where: spec/adapters/cli.toml:1986
The risk I checked is that 518896bf0, a rebuild made at the resubmit, changes a file f1's fix does not touch. It replaces the parameters of `product.reassign`, which were right at the last review:

```
-job = { positional = 1, example = "j1" }
-"bounded context" = { option = "--to", example = "bounded-context/missingmass.io/shopsystem/shopsystem-bdd" }
+job = { option = "--job", example = "job-1" }
+"bounded context" = { option = "--bounded-context", example = "bounded context-1" }
```

The command still takes `<job> --to <bounded context>` (scripts/product_assign_cli.py:49-50), as the item's notes, docs/reference/commands.md:1429 and the sibling `product.assign` table (cli.toml:1607-1608) give it. The contract is now wrong on both parameters. Read from `problems` in scripts/adapter_cli_check.py, `shop spec check` on this tree reports three violations:

- v_a3 for `spec reassign --job`
- v_a3 for `spec reassign --bounded-context`
- v_a4 for `spec reassign --to`

I ran nothing, and none of the runs in `## Runs` is `spec check`, so their passing does not show it.

Cause, as far as I read it: b677 holds no `### cli adapter` block, so `backlog_adapter_ops.lay` writes the default table on each apply. `batch_rebuild.taken` then takes cli.toml from the rebuild. The task's later edit of the table was not merged back onto it this time; 1df9bfec2, the one merge after the rebuild, is of b841 only.

Fix: on b677's branch, give the two parameters back their `positional = 1` and `--to` tables. Make sure the next submit's rebuild does not write the default again: either b677's branch is merged after the rebuild with that edit, or the item holds the table (`shop work line b677 --expose '<tables>'`). Then read cli.toml at the new head and run `shop spec check` there.

## Earlier findings
- f1: fixed

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-202/review-1
kind: review
batch: batch-202
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/223
head: bcf06df5eaa2ed49d2013c2040f6753171e0b8ab
range: c3ebb0e5d2027ab898d1e9e1778c0f753bf5da9c..bcf06df5eaa2ed49d2013c2040f6753171e0b8ab
result: fix-now
---

# batch-202 review 1

## Verdict

The batch builds b677's eight lines, and b841's rewritten contract agrees with the readers I checked it against. There is one finding to fix: together the two items leave `spec --help` with a list of the product file's writers that omits `reassign`.

## Findings

### f1 Minor fix now: spec --help's list of the commands that write the product file omits reassign
- item: b841
- where: scripts/model_contract.py:76
The risk I checked is that the two items were built on separate branches and the contract written by b841 does not know b677's command. It does not. The contract says of `.shop/product/product.toml`:

```
It is written by
    product, actor, job, subdomain, context, assign, plays, unassign and
    drop, each in one commit;
```

In this tree `cmd_reassign` (scripts/product_assign_cli.py:19) also writes and commits that file. `product_store.HEADER`, the docstring of product_store.py, docs/reference/commands.md and docs/reference/design-model.md were all updated to name `reassign`. b841 is the chore that makes this contract describe the layout a context keeps now, and commands.md sends a reader to `--help` where the two differ, so the change lands with its own new sentence already wrong. The chore's check does not catch it, since it looks only for the file's path.

Fix: add `reassign` after `assign` in that list.

### f2 Minor observation: spec rules' argparse help still states the order the contract no longer does
- item: b841
- where: scripts/spec:68
b841 changed the contract from "the v_ rules then the w_ rules" to "in the order model.lp gives them", which is what `rule_order` (scripts/model_check.py:37) sorts by. The subcommand's own help still says `print every rule's code and plain label, the violations first`, and the docstring of `rules` (scripts/model_check.py:103) says the same. `rule_order`'s docstring says model.lp's order puts the violations before the warnings, so the statements differ in wording and I did not find them contradicting each other. scripts/spec is outside the chore's files, so this is for a later item. Read only; not run.

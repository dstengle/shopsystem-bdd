---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-437/review-1
kind: review
batch: batch-437
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/460
head: bbb8352fe9542a2f2ea9cadf7a906a9c8bc4f27a
range: d0db739c265993fb828352b40fee3ead54951336..bbb8352fe9542a2f2ea9cadf7a906a9c8bc4f27a
result: clean
---

# batch-437 review 1

## Verdict

The batch builds all four lines of b1027 (r485 to r488). Nothing needs fixing before the merge. There are two observations.

## Findings

### f1 Minor observation: project_folder.py's code-map row does not say what the file now does
- item: b1027
- where: shopfloor/tests/scenarios/project_folder.py:16
`name` now also returns the context folder that a scenario's shop file says holds this repository and has a context name (batches r485-r488, b1027). Before, it only returned the project folder a session works in. The change does not touch the code map's row for `tests/scenarios/project_folder.py` (docs/reference/code-map.md:622). That row still says only "the repository of a scenario whose session works in a project folder (b1063)". CLAUDE.md treats the code map as binding when a Python file is reviewed. Fix in a later change: add the shop-file case and b1027 to that row.

### f2 Minor observation: the task-branch pattern accepts any one-segment prefix, not only a context name
- item: -
- where: shopfloor/plugin/scripts/plumbing/shop_files.py:25
The pattern is now this:

```
(?:[^/\s]+/)?(batch-[1-9]\d*)-([ib][1-9]\d*)
```

So any branch named `<anything>/batch-<n>-i<j>` is read as a task's branch, even in a shop of one context or with a prefix that is not this context's name. One example is `feature/batch-1-i2` with no such batch. `refuse_task_branch` then refuses every command that keeps a change on that branch, and says "a task of batch-1". r488 only asks for a refusal on a branch whose name holds this context's name. No client creates such a branch today, so this is hardening. To fix it, accept the prefix only when it is `batch_branches.context_name(root)`.

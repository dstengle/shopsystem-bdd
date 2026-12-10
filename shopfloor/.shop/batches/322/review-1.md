---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-322/review-1
kind: review
batch: batch-322
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/343
head: ccd004f2fb184eb56daf0dbd0dc762d34bea45c5
range: b04f1ae593c495a23f7ff018ced7dec08d051686..ccd004f2fb184eb56daf0dbd0dc762d34bea45c5
result: clean
---

# batch-322 review 1

## Verdict

The batch builds all four items. i1376 builds r313 and r314: the read form gives touched files relative to the context folder, and each workspace is the context folder in the task's worktree. i1279's chore does what its notes ask: the refusal's names now hold `file:` and `item:` entries, and a merge git refuses with no path in conflict now raises `Unmerged`, which `--json` reports as `broken`. i1378 builds r315 with a scenario only; the behaviour was already on main. i1379 builds r316 and r317 with the `fixed` status. All runs passed at Head, as at the base. Nothing needs fixing now; there are two minor observations.

## Findings

### f1 Minor observation: the code map's batch_merge.py row does not mention the new `Unmerged` failure
- item: i1279
- where: docs/reference/code-map.md:317
The batch_merge.py row still says only that a change that does not merge is "refused naming the path and the item" and that another conflict is refused. Since i1279, a merge git refuses with no path in conflict raises `Unmerged`, a failure outside the domain, and every refusal also carries `file:`/`item:` names. The module docstring says this, but the code map row (CLAUDE.md: "Read it when placing or reviewing a Python file") does not. Fix: add `Unmerged` and the `file:`/`item:` names to the row.

### f2 Minor observation: batch_read_form._workspace repeats batch_git.tree_path
- item: i1376
- where: plugin/scripts/batch_read_form.py:125
`tree = batch_git.trees_path(root).resolve() / name / batch_git.offset(root)` rebuilds by hand what `batch_git.tree_path(root, name)` already gives: the context folder in the worktree `name`, at its place below the top level (b1063). The two can drift apart if one is later changed, for example over how `[batch] worktrees` is resolved. I read `batch_git.tree_path`'s docstring to check that it gives the same path. Fix: call `batch_git.tree_path(root, name)`.

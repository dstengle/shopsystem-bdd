---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-223/review-1
kind: review
batch: batch-223
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/244
head: 6395aad8d7537bf45613ac90193ab7bfb8cab743
range: b8e3d0350b91db918c4a8b29f8fa37fcc8f3cc8b..6395aad8d7537bf45613ac90193ab7bfb8cab743
result: fix-now
---

# batch-223 review 1

## Verdict

The batch builds the lines of both items. b1061's module import is drafted, laid, applied and read by the readiness bar as drafting#r127-r129, applying#r69 and items#r78 ask. b1063's worktree, diff, owned-path and chore paths are now read relative to the context folder for batches#r224, r226 and r227. But the `tools check` run fails at `Head:` and passed at the base: b1063 adds layout paths that the layout rule forbids. That is one finding to fix now. The change is also over the size limit.

## Findings

### f1 Important fix now: tools check fails on the layout paths b1063 adds
- item: b1063
- where: scripts/batch_git.py:167
`## Runs` shows `python3 scripts/tools check --base b8e3d0350` as `failed (base: passed)`, under its `== layout ==` heading:

```
scripts/batch_git.py:167: layout path --show-toplevel
scripts/batch_git.py:178: layout path --show-toplevel
scripts/batch_merge.py:34: layout path --show-toplevel
scripts/spec_apply.py:121: layout path --show-toplevel
tests/scenarios/batches_handlers_project.py:63: layout path .shop
tests/scenarios/batches_handlers_project.py:67: layout path --show-toplevel
tests/scenarios/batches_handlers_project.py:68: layout path spec
```

All seven lines come from b1063's commit e110e4081. The layout rule (scripts/tools_layout.py:1-6) lets only an entry point use `--show-toplevel`. Other Python files get the top level from `plumbing/layout.top_level(start)` (scripts/plumbing/layout.py:234), and their folder paths from `layout.located(...)`.

Fix:
- In `batch_git.uncommitted`, `batch_git.remove_tree`, `batch_merge.top` and `spec_apply._put_back`, use `layout.top_level(...)` instead of running `git rev-parse --show-toplevel`.
- In `then_holds`, read the plan through `layout.located(step.repo).batches`, the index file through `layout.located(top / folder).spec`, and the top level through `layout.top_level(top)`.
- Run the check again so that it passes.

### f2 Important observation: `is_tree` now counts any folder inside a linked worktree, so `remove_tree` can remove a whole linked base checkout
- item: b1063
- where: scripts/batch_git.py:120
`_is_top` used to accept only a worktree's top folder. `_in_linked` accepts any folder inside a linked worktree. `remove_tree(root, path)` calls `is_tree(path)` with no branch, then runs `git worktree remove --force` on that path's `--show-toplevel`.

The risk: if the base checkout is itself a linked worktree, any folder under its `.shop/worktrees/` passes `is_tree`. That includes the empty `batch-<n>-base` or `batch-<n>-rebuild` folder a crashed run leaves behind, which `base_runs` and `rebuilt` remove first. `remove_tree` would then force-remove the base checkout, uncommitted changes included. Before this change, such a folder was "a directory that is not a worktree, left alone (S1)".

I read `remove_tree`, `is_tree`, `_in_linked`, and the callers in batch_brief.py:132 and batch_rebuild.py:33. No client runs `shop work batch` from a linked base checkout today, so this does not hold the merge.

Hardening: in `is_tree`, also require `top_of(root, path)` to be the worktree's top level, or that `path`'s top level differs from the base checkout's top level.

### f3 Minor observation: `work batch start`'s refusal still names `spec/ or features/`
- item: b1063
- where: scripts/batch_start.py:107
The status check now reads the layout's spec and features folders, relative to the context folder. The refusal text still names the literal `spec/ or features/`. In a context whose layout file renames those folders, the message names folders that do not exist there.

### f4 Minor observation: the change is over the size limit
- item: -
- where: -
`## Size` gives 50 files, +1025 -108 (1133 changed lines) against a limit of 1000. Both items add about equally:
- b1063 changes paths across about twenty `scripts/batch_*` files and adds the project-folder scenario fixture (project_folder.py, batches_handlers_project.py).
- b1061 adds backlog_module_import.py and three handler files (drafting, applying, readiness), about 365 lines.

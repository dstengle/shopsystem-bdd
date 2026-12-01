---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-208/review-1
kind: review
batch: batch-208
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/229
head: 1b041bd2a9461c7ed85048662bb8db584b80d830
range: 1cccbd2094ab301c385722fc459c66194e1ee052..1b041bd2a9461c7ed85048662bb8db584b80d830
result: clean
---

# batch-208 review 1

## Verdict

The batch builds both items: each of the nine lines is met by the code and has its scenario, and nothing found holds the merge. I read the change and ran nothing. The runs given hold no test run, so whether the test suite passes is not shown by this brief.

## Findings

### f1 Minor observation: the change is over the size limit
- item: b927
- where: -
`## Size` gives 59 files, +961 -460, against a limit of 1000 changed lines. b927 makes most of it: the scratch copy `migrate_upgrade_scratch.py` (156 new lines, partly moved out of `migrate_upgrade_modules.py`), `test_old_modules_folder.py`, `test_migrate_upgrade_scratch.py`, `old_folder_handlers.py` and the readers' edits. b987 is mostly generated: features, corpus, contract and capability lines.

### f2 Minor observation: the refusal names an upgrade that does nothing in a repository already recorded past 0.47.0
- item: b927
- where: scripts/spec_modules.py:31
Risk looked at: whether `shop migrate upgrade`, which the refusal names, always clears it. `migrate_upgrade.pending` gives only the steps above the recorded version, and the 0.47.0 "modules folder" step moves tracked files alone.
Reproduction, by reading: take a repository recorded at the plugin's own version whose files are in `spec/modules/`, and merge into it an older branch that adds `spec/model/x.md`. Every reader of the model then refuses with "run shop migrate upgrade", and `shop migrate upgrade` prints "no upgrade step is pending". An untracked `spec/model/x.md` left by the move is refused the same way. Before this change a `spec/model/` beside `spec/modules/` was ignored.
The `.shop/modules.toml` refusal (`scripts/spec_coupling_imports.py:43`) has the same dead end for a table written by hand with `modules` after 0.46.0. A message that also says to move the file, or to rename `modules` to `files`, would cover both. The lines ask only that the folder is named, so they are met.

### f3 Minor observation: the refusal does not say whose spec/model/ it is
- item: b927
- where: scripts/spec_modules.py:20
`OldFolder` takes no root and always names `spec/model/`. Risk looked at: a reader of one specification meeting the old folder of another. `adapter_uses._ported` calls `domain_model.exists(parent)`, so a check of an adapter spec under `adapters/<name>/` whose parent still holds `spec/model/` fails with the file problem `spec/model/`, although that folder is the parent's and the adapter spec may hold none. A check of the top specification reads no adapter spec's model in the code I followed (`product_trace`, `model_product`), so the reverse does not occur there. Giving `OldFolder` the root and naming the path would settle it.

### f4 Minor observation: the refusal of a modules.toml table with no files is stated by no line
- item: b927
- where: scripts/spec_coupling_imports.py:42
`shop spec coupling` now refuses a table of `.shop/modules.toml` that has `modules` and no `files`. No requirement line of the batch says it: b927's two lines are of `spec check` and `spec parse`. The item's title and Notes ask for it in words ("is refused naming the table and files, not read as no file"), and `docs/upgrading.md` and `test_spec_coupling.py` cover it, so it is not unasked behaviour. It is recorded because only the item's prose stands behind it.

### f5 Minor drop: the modules folder check is imported inline in cmd_line
- item: b927
- where: scripts/backlog_cli.py:191
`__import__("spec_modules").exists(args.root)` sits beside three plain local imports. An `import spec_modules` there reads the same and does the same.

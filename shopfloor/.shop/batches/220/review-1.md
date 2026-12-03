---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-220/review-1
kind: review
batch: batch-220
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/241
head: fcec7a99ec9fb5838dfda7390c442364f62c1e39
range: 325af4815d7c1c376d434cb632d7606c55960120..fcec7a99ec9fb5838dfda7390c442364f62c1e39
result: fix-now
---

# batch-220 review 1

## Verdict

The code changes build all three items. b1044's guard and adapter detection now read the context's layout and each adapter spec's own layout, with the same results as the old regexes in a default layout. b1045's `shop inspect` finds the plugin version file through the layout, and `Layout.relative` gives a `..` path for a folder outside the context folder. b1049's probe tests both cases the item names. But `tools check` now fails at Head and passed at the base: the layout rule of decision 0169 (code-analysis r19-r21) flags nine hard-coded layout paths in test lines this batch adds. Each of the three items adds some, so there is one finding to fix now for each item.

## Findings

### f1 Important fix now: b1044's new adapter test adds hard-coded layout paths that tools check refuses
- item: b1044
- where: tests/scripts/test_migrate_upgrade_adapters.py:99
At Head, `python3 scripts/tools check --base 325af4815...` fails; at the base it passed. Its `== layout ==` section shows:
```
tests/scripts/test_migrate_upgrade_adapters.py:99: layout path /spec/
tests/scripts/test_migrate_upgrade_adapters.py:100: layout path adapters/depot/context.toml
tests/scripts/test_migrate_upgrade_adapters.py:101: layout path adapters/depot/
tests/scripts/test_migrate_upgrade_adapters.py:103: layout path adapters/depot/specs/capabilities/stock.md
```
Decision 0169 (tier requirement) says tools check refuses a change that adds a literal layout path in a Python file under `tests`, reading only the lines the change adds. I read `scripts/tools_layout.py` to confirm the rule covers `tests/` (`UNDER`), so the failure belongs to this batch. Fix: build the staging paths in `test_an_adapter_spec_whose_layout_file_moves_its_spec_folder_is_brought_to_its_forms` from the layout module. For example, take `/spec/` and the adapters folder from `layout.default()` (`DEFAULT.relative(DEFAULT.spec)`, `DEFAULT.relative(DEFAULT.adapters)`), and read the capability path off `layout.located(root / folder).capabilities`. Then the check passes.

### f2 Important fix now: b1045's new tests add hard-coded layout paths that tools check refuses
- item: b1045
- where: tests/scripts/test_shop_inspect.py:61
The same failing `tools check` run (base: passed) flags lines that b1045 adds:
```
tests/scripts/test_layout.py:121: layout path spec/index.md
tests/scripts/test_migrate_upgrade.py:136: layout path spec/index.md
tests/scripts/test_migrate_upgrade.py:143: layout path .shop
tests/scripts/test_shop_inspect.py:61: layout path .shop
```
This goes against decision 0169 / code-analysis r19-r21. Fix: get these paths from `layout.default()`. For example, use `DEFAULT.relative(DEFAULT.index)` in place of `"spec/index.md"`, and `DEFAULT.shop` / `DEFAULT.plugin_version` in place of `root / ".shop" / ...` and `tmp_path / ".shop"`. The assertions stay the same.

### f3 Important fix now: b1049's probe test names its scripts copy with a layout folder name
- item: b1049
- where: tests/scripts/test_work_items.py:118
The failing `tools check` run (base: passed) flags:
```
tests/scripts/test_work_items.py:118: layout path scripts
```
This is the line `scripts = tmp_path / "scripts"` in `test_a_work_items_importing_plumbing_at_top_level_is_caught_at_load`. `scripts` is one of the layout rule's `FOLDERS`, joined here as a path segment. The probe sets the copy's place explicitly through `PYTHONPATH` and `cwd`, so the folder's name does not matter. Fix: give the copy a folder name that is not a layout folder (for example `tmp_path / "copy"`), and the check passes.

### f4 Minor observation: an upgrade under a shop folder outside the repository now fails at `git add`, where it used to fail at `relative`
- item: -
- where: scripts/upgrades/migrate_upgrade.py:262
`Layout.relative` now returns `../x/plugin-version` instead of raising (b1045 asks for this). So `migrate upgrade` for a context whose `shop = "../x"` points above the repository would reach `git add -f -- ../x/plugin-version`. Git refuses a path outside the repository, and the step's `except` resets the tree. Before, the `ValueError` from `relative` reached the same reset. Either way the upgrade is put back, so nothing is lost, but the error the person sees is now git's. No client moves its shop folder above the repository today. This is recorded only.

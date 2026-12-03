---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-217/review-2
kind: review
batch: batch-217
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/238
head: a1ad6af69e25d714519d080b923166a45c4d225e
range: 6d40a6644284a55c7ab0f921eee249829023cb50..a1ad6af69e25d714519d080b923166a45c4d225e
result: clean
---

# batch-217 review 2

## Verdict

The fix closes f1. `upgrade` now stages the plugin version file at the same path it wrote it, and the `no_version` refusal names that path. The fix's own change has nothing wrong with it. There are two observations: `shop_inspect.py` still checks the default path, and no test covers the fix.

## Findings

### f4 Minor observation: shop inspect still looks for the plugin version file at the default path
- item: b1025
- where: scripts/shop_inspect.py:49
The f1 finding asked for `shop_inspect.py`'s use of `VERSION_FILE` to be changed too, or left with a note saying so. Commit 65c3c302d does neither. `version(root)` still tests `(root / VERSION_FILE).is_file()`, which is always `.shop/plugin-version`. But `no_version(root)` (scripts/upgrades/migrate_upgrade.py:95) reads `layout.located(root).plugin_version`.

Reproduction: take a context whose layout file sets `shop = "work"` and holds `work/plugin-version`. `shop inspect` reports that the repository has no plugin version file `.shop/plugin-version`, even though the file exists where the layout puts it. Lines 52 and 55 also name the default path. They call `refusal(held)` without `root`, so they name the default path as well.

Fix: use `lay.relative(lay.plugin_version)` from `layout.located(root)` for the check and for both messages, and pass `root` to `refusal`. This does not hold the merge, but it belongs in the backlog. It sits next to the observations already recorded as b1043 and b1044.

### f5 Minor observation: no test stages the version file under a non-default layout
- item: b1025
- where: scripts/upgrades/migrate_upgrade.py:260
The fix changes only `migrate_upgrade.py`. No test adds a context whose layout file sets `shop` to a folder other than `.shop` and then runs `migrate upgrade` through to its commit. So nothing guards against the f1 crash coming back, where `git add` fails with "pathspec did not match".

I checked one risk in the fix itself. `Layout.relative` (scripts/plumbing/layout.py:184) calls `relative_to(self.folder)`. That raises an error if the `shop` entry points outside the context folder, for example `../x`. `_entries` refuses only absolute paths, so a `..` entry is accepted. No client is known to write one.

Fix: add a test that runs `upgrade` in a context with `shop = "work"` and checks that the commit holds `work/plugin-version`.

## Earlier findings
- f1: fixed

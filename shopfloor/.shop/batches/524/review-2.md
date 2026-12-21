---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-524/review-2
kind: review
batch: batch-524
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/567
head: 91a9bd5169072cd5f89d8ea04b169deb5bbc1c11
range: 25a27c7a0eefd5e05b254c4528f2ca1e47030ae7..91a9bd5169072cd5f89d8ea04b169deb5bbc1c11
result: clean
---

# batch-524 review 2

## Verdict

The fix corrects f1. In a context folder that keeps its plugin, both added checks now run that tree's own `plugin/scripts/shop`, at the head and at the base. The test runs the commands and shows which script answers. There is nothing to fix, and one observation on test coverage.

## Findings

### f3 Minor observation: no test covers a context that holds no plugin
- item: i1781
- where: shopfloor/plugin/scripts/batch_brief_change.py:30
f1 asked for a test case of a context that holds no plugin, where the running plugin's absolute `shop` is kept. The fix adds only the case of a tree that keeps the plugin.

The absolute path is still asserted by `test_each_changed_kind_of_generated_file_has_its_check_once`. Its shop comes from `nested_shop`, which has a plugin folder with grammar and manifest but no `shop` script. The fallback is therefore reached by `own.is_file()` being false, not by `plugin_home.plugin_folder(tree)` being None. If the `plugin_folder` condition were dropped, no test in this file would fail, and a consumer context with a `scripts/shop` of its own would then have that file run as the check.

The code is right as written, by reading: with no plugin folder it returns the absolute path. A case whose tree holds `scripts/shop` and no plugin would pin it.

## Earlier findings
- f1: fixed

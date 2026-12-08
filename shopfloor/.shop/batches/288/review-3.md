---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-288/review-3
kind: review
batch: batch-288
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/310
head: 8d57da021bc17348fb9e07644f3cb9bf796d1833
range: a491c3f7a505a1761e5365979f1121f454757a9d..8d57da021bc17348fb9e07644f3cb9bf796d1833
result: clean
---

# batch-288 review 3

## Verdict

Both open findings are fixed. The re-review's commits change only the test stand-in and the code map. `tools check` now passes at Head, and it passed at the base too. Nothing new to fix.

## Findings

### f5 Minor observation: the new code-map row is not in sorted order
- item: i1255
- where: docs/reference/code-map.md:609
The f4 finding asked for the row in sorted order. The row for `tests/scripts/test_spec_compile_gherkin.py` sits after `test_skill_shaping_setup.py` and before `test_readme_keeps.py`. This part of the map was not sorted before the change either: the `test_readme_*` rows already come after the `test_s*` rows, and more `test_s*` rows follow at line 640. So the row follows the order of the rows around it, and no check reads that order. The row names graphs r15, which is in `spec/capabilities/graphs.md:63`.

### f6 Minor observation: the specification-rebuild commit takes out the `--target` option and the next commit puts it back
- item: i1255
- where: spec/adapters/cli.toml:2488
Commit b738cb660 removes the `"compile target" = { option = "--target", example = "graph" }` entry from `cli.toml`. Head 8d57da021 has no patch, so it is a merge. `change.diff` shows no change to `cli.toml` over the range, so the merge put the entry back and the net change is nil. I verified only that the net change keeps the entry, from `change.diff`. The `features generate --check` and `features bindings --unbound` runs both pass.

## Earlier findings
- f3: fixed
- f4: fixed

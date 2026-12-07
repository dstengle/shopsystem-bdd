---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-268/review-2
kind: review
batch: batch-268
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/290
head: 1d489916e75bfee4050625a2e3fe026a4f5bffc5
range: 46ac793e56a0150d2563ccb2f683885bf62bfdc3..1d489916e75bfee4050625a2e3fe026a4f5bffc5
result: clean
---

# batch-268 review 2

## Verdict

f1 is fixed. `open_epic` no longer reads the quotes folder. It now refuses a quote only when the quote is not written `quote-<n>`, which is the form check the finding said to keep. The sentence about a quote that is not kept is gone from commands.md, and the CHANGELOG never made that promise. No new finding needs fixing now. Every run passed, as it did at the base. The size is 2 files, +4 -6.

## Findings

### f4 Minor observation: the `quote-<n>` form refusal that remains has no scenario or test
- item: b1208
- where: shopfloor/plugin/scripts/epic.py:45
The finding allowed keeping this check, because the epic file form needs a quote named `quote-<n>`. Even so, it is still a refusal that no line of epics#r1 to epics#r3 names. Nothing in the range checks it either: the fix added no test. Reproduction: run `shop work epic open "t" --goal "g" --quote nope`. It is refused with `quote 'nope' is not quote-<n>`, naming `quote:nope`. If this refusal is meant to last, give it a line through an item. Until then it is behaviour that nothing checks.

### f5 Minor observation: commit 348909def rewrites the epics operations in cli.toml, and the merge that follows puts them back
- item: b1208
- where: shopfloor/spec/adapters/cli.toml:2266
The commit "the specification rebuilt from its base" replaces `work epic open` and the other epic commands with `epics open` etc., with generic `--epic`/`--item` options. The merge 1d489916e restores them. `change.diff` does not touch cli.toml, and the tree at Head still has `command = "work epic open"` at line 2266, so the net change is clean. The rebuild step is still worth watching: if a merge ever does not restore the file, it would silently overwrite the CLI contract.

## Earlier findings
- f1: fixed

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-391/review-1
kind: review
batch: batch-391
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/412
head: 23222c80604f4f5303b691329783bfd38e681d6e
range: b7fe8fcc07d51ed0f5877ce078e41515d897f9d6..23222c80604f4f5303b691329783bfd38e681d6e
result: clean
---

# batch-391 review 1

## Verdict

The batch builds both items, and nothing needs fixing before the merge. A shipped graph now holds the plugin's own programs alone, and a graph the context declares keeps its contract's. The base's files are linted under the resolved temporary folder. The one test replaced is the one i1561 names for replacement. No check failed in the runs, and the size is well under the limit. One observation, on the changelog.

## Findings

### f1 Minor observation: an older entry of the same unreleased changelog still says the contract's programs win
- item: i1561
- where: -
The risk I checked was text left saying the old precedence. The entry of i1546 in `plugin/CHANGELOG.md` (line 91), under the same `## Unreleased` heading as this batch's new entry, still says:

```
The run takes your context's folders, `.shop/delivery.toml`, `CLAUDE.md` and virtual environment as they are there, and the plugin's own programs where your CLI adapter contract names none.
```

The new entry of i1561, a few lines below, says a program the contract names is no longer taken. Both ship in the same release, so its reader is told two opposite things, and the "no longer" refers to a behaviour no release had. The code, its docstrings and the code-map rows all say the new way; only this sentence is behind. Fix, before the release is prepared: end the older sentence with "and always the plugin's own programs", or fold the two entries into one.

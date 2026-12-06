---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-244/review-1
kind: review
batch: batch-244
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/266
head: 1e729f4d8ac0b7ec8b318ce5789d54a1fca1050f
range: dd0b614822289077ac66416c8f367e7a0e3786be..1e729f4d8ac0b7ec8b318ce5789d54a1fca1050f
result: clean
---

# batch-244 review 1

## Verdict

The batch builds all five items: measurement#r15, batches#r232 and reviews#r22, plus the chores b881 and b936. All four checks passed. The change is 984 changed lines, under the 1000 limit. Nothing needs fixing before the merge. There are two observations.

## Findings

### f1 Minor observation: a conflict on a path the apply writes, settled in the later item's merge commit, is still refused on resubmit
- item: b72
- where: plugin/scripts/batch_merge.py:136
The risk: `own_paths` reads `log --first-parent --no-merges`, so it skips the later branch's own merge commit. That merge commit is where the conflict was settled. I checked what follows when the fix and the later item's kept change both touch a path the apply writes, for example a block of the spec corpus or a catalogue row.

1. The later branch merges and keeps only its own change there.
2. `_merge_all` merges the earlier branch again, and `_kept` lays the fix's own change over the later item's.
3. That 3-way merge gives `CONFLICT`.
4. The second `_merge` call inside the `held` loop raises `Refused`, and nothing catches it, so the submit is refused.

reviews#r22 covers any kept change that conflicts with the fix. The scenario only uses `src/shared.txt`, which is outside the paths the apply writes, so this case is not tested. Hardening: when the holding branch's merge commit changed such a path, keep its resolution, for example by taking the paths that commit changed as its own.

### f2 Minor observation: domain_model's docstring and code-map row say a module's name is its file's stem, but a `module:` line still wins
- item: b936
- where: plugin/scripts/domain_model.py:3
The new text says "a module's name its file's stem". Line 107 is still `name = module_of(head) or path.stem`, so a model file that keeps a `module:` line is still named by that line. The fixtures now carry no such line, so their behaviour is unchanged. Either the text should say the stem is the fallback, or the `module:` reading should go in a later item.

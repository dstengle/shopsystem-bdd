---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-276/review-1
kind: review
batch: batch-276
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/298
head: 02ebf2f07b2bd041501d9cfc08ba9fb46a507257
range: eb4dcbfebea50c1276971effa0f86dfc9ed3d76c..02ebf2f07b2bd041501d9cfc08ba9fb46a507257
result: clean
---

# batch-276 review 1

## Verdict

Both items are built as their chore lines ask. No finding holds the merge.

- **b1217:** the building-a-batch skill and the batch workflow now have the session reread each started epic that `work batch merged` names, after the merge. The session then reshapes, splits, withdraws or adds that epic's remaining items, and reports each change without asking, as decision 0185 says.
- **b1218:** adds the triaging-ideas skill, its row in the docs home table and its CHANGELOG entry.
- **Commands checked:** every command the new text names exists in the tree with the arguments it gives. These are `work retitle`, `work line`, `work split --requirement`, `work withdraw --reason`, `work epic join <b> --to`, `work epic open --goal --quote`, `work epic clusters`, `work place --item --capability` and `work quote`.
- **Other checks:**
  - The "building-a-batch, step 7" that batch.js cites is the right step.
  - The change touches no Python file and no `.feature` file.
  - All five runs passed at `Head:` and at the base.
  - The size, 5 files and +51 -2, is far under the limit.

## Findings

### f1 Minor observation: the skill tells the session to split an item that `work split` may refuse
- item: b1217
- where: plugin/skills/building-a-batch/SKILL.md:40
The new text says to split a remaining item of a started epic with `shop work split <item> --requirement <cap>#r<n>`. The help text of `split` (plugin/scripts/backlog_split.py:111) says it moves lines only from an item that is `idea` or `shaped`. The remaining items of a started epic are often `ready`, because they flow without asking. For such an item the split is refused, and the skill does not say what to do next.

The risk I checked was a refusal on a ready item, and I read only the parser help, not the guard. Hardening: name what to do with a ready item.

### f2 Minor observation: batch.js's `afterMerge` text leaves out the skill's later steps after a merge, and nothing reads the new field
- item: b1217
- where: plugin/workflows/batch.js:111
`AFTER_MERGE` lists `work batch merged`, `measure batch` and the epic reread. It leaves out `spec check`, the `spec plays` that waited for the merge, and starting the next batch, which step 7 of the skill also lists. The script now returns this text as a new field, `afterMerge`, which nothing in the change reads. The skill stays the authority for these steps, so this is a gap in a reminder and not a wrong answer. It could cite the skill step alone, or list every step.

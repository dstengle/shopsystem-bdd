---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-507/review-1
kind: review
batch: batch-507
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/552
head: 2f20d26c9c8a765a7dc89132b94085dd0ada880c
range: d89c1d9ad441c25c93606af8303d419258942d0e..2f20d26c9c8a765a7dc89132b94085dd0ada880c
result: fix-now
---

# batch-507 review 1

## Verdict

The batch builds the upgrade step 0.85.0 "requirement groups" for upgrades r71–r77, and the new r61 replaces r59 by a proper retirement. One finding must be fixed: the step also edits each feature file it touches, which no line asks for and which goes around `shop features generate`. Two observations follow.

## Findings

### f1 Important fix now: the upgrade step rewrites feature files, which no line asks for
- item: i1542
- where: plugin/scripts/upgrades/migrate_upgrade_groups.py:182
For each capability it rewrites, `plan` also writes that capability's `.feature` file. It does this through `untagged`, a regex that removes each `@g<n>` tag sitting in front of an `@r` tag. None of r71–r77 says the upgrade changes a feature: they name the capability and the item only. The item's own notes leave the tags to regeneration ("features generated after it give the same scenarios with the @g<n> tag gone"), and scenarios r61 is the line that removes a group-tagged scenario, at `shop features generate`.

This hand edit also breaks the rule that a feature file is written only by `features generate` (decision 0082). It is incomplete as well. A group of several requirements keeps one scenario tagged `@r1 @r2` until the feature is regenerated, so the step leaves the feature in a form generation would never write. The step's own printed note already tells the person to run `shop features generate`.

Fix: remove `untagged` and the feature write in `plan` (lines 180–182, and the function at line 124), along with `test_the_group_tags_of_a_rewritten_capability_s_feature_are_gone`. Keep the note. If a feature with a stale group tag must not survive the upgrade's commit, give that behaviour a requirement line, and have the step run generation itself rather than editing tags.

### f2 Minor observation: a capability left in groups is named, but no line says what happens to it
- item: i1542
- where: plugin/scripts/upgrades/migrate_upgrade_groups.py:172
r71 says the capability is changed and keeps no requirement group whenever one of its groups has a requirement. The step instead leaves the whole capability in groups, with the items' blocks of it, and prints a note naming it. It does this when any other group of that capability has no requirement, holds a line the new form has no place for, or has an unclosed given block. This handling is sensible, but no line names it, and the only output is the note (see the parametrized test `test_a_capability_that_cannot_be_rewritten_is_left_whole_with_the_items_blocks_of_it`). Reproduction: a capability with `### [g1] Kept` / `- [r1] A line.` and `### [g4] Bare` / `Restates: r1@0.29.` comes out of the step unchanged, with g1 still a group. Consider a line for it before i1769 removes the grouped form.

### f3 Minor observation: the change is over the size limit
- item: i1542
- where: -
`## Size` gives 22 files, +997 −59 (1056 changed lines) against a limit of 1000. All of it is i1542, the batch's only item. Most of it is the new `plugin/scripts/upgrades/migrate_upgrade_groups.py`, `tests/scenarios/upgrades_handlers_groups.py`, `tests/scripts/test_migrate_upgrade_groups.py`, and the seven scenarios added to `features/upgrades.feature` with their given blocks.

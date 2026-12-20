---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-511/review-1
kind: review
batch: batch-511
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/556
head: 93f22b7c328805d28f569c99b090bfdd3edb0af8
range: 39e3bcc11b95346506e249a1486e61776d60178f..93f22b7c328805d28f569c99b090bfdd3edb0af8
result: fix-now
---

# batch-511 review 1

## Verdict

The batch builds upgrades r83, and builds r82 for a group with exactly one requirement in a capability the step rewrites. In two other cases r82 also requires a change, and the code instead leaves the module alone, with behaviour no line asks for. That is one finding to fix. The size is within the limit, the code-map rows are added and every run passes as it did at the base.

## Findings

### f1 Important fix now: r82 is not built for a group of several requirements or a capability left in groups, and the code does what no line asks for there
- item: i1771
- where: shopfloor/plugin/scripts/upgrades/migrate_upgrade_groups_tests.py:37
r82 says: when a test module binds a capability's feature and holds the group id of one of the capability's requirement groups, and that group "has a requirement", the upgrades service shall change the module so it holds the requirement's id. `mapped` breaks this in two cases.

- **A group with more than one requirement** (line 37): the module is not changed. A note "its group has no one requirement" is printed, and `rewritten` (lines 58-62) leaves the whole module unchanged. r82's state holds here because the group has a requirement, so the line requires a change. r83 does not cover this case either: a group of a bound capability does have the id. So the printed note and the unchanged module are output no line of the batch asks for. `test_a_group_of_several_requirements_is_named_and_its_module_left` makes that output a test.
- **A capability the step leaves in groups** (lines 32-33, `kept`): a group id of that capability is kept silently. If that group has a requirement (`LEFT`'s `[g1]` with `[r4]` in the script test), r82's state again holds and the line requires a change. `test_a_group_id_of_a_capability_left_in_groups_is_kept_and_not_named` asserts the opposite.

Both behaviours are probably right. A handler keyed on `g1` cannot become two requirement ids, and a capability left in groups keeps its group tags. But no requirement line says so, and r82 as written requires the change. The item's text says "the group's one requirement"; its line does not.

Fix, on i1771's branch: add requirement lines to i1771 for the two cases, under new ids, since a line is never edited in place. One line names the module and the group id and leaves the module unchanged when the group has several requirements. The other keeps a group id of a capability the upgrade leaves in groups. Each new line needs its scenario. Alternatively, remove both behaviours and do what r82 says.

### f2 Minor observation: a group id in both a capability left in groups and a rewritten capability is kept, though the rewritten feature no longer has that tag
- item: -
- where: shopfloor/plugin/scripts/upgrades/migrate_upgrade_groups_tests.py:32
`mapped` checks `kept` before `live`. Take a module that binds two capabilities (say, by naming both `.feature` files) and holds `g3`. If one capability is left in groups with a `[g3]` and the other is rewritten with a `[g3]` of one requirement, `g3` is kept unchanged and nothing is printed. The rewritten capability's feature is generated again without `@g3`, so that capability's scenarios lose their handler key and no note says so. No client is known to hit this today. Reproduction: two capabilities, `a` (left, `[g3]` with no requirement) and `b` (rewritten, `[g3]` with `[r7]`), and a module whose text names `a.feature` and `b.feature` and holds `"g3"`. After the plan, the module still holds `"g3"` and no note names it.

### f3 Minor observation: the Then "keeps the test module" checks only that the file exists
- item: -
- where: shopfloor/tests/scenarios/upgrades_handlers_groups_tests.py:61
`keeps the test module _` asserts only `(step.repo / BOUND).is_file()`. The other Thens of that scenario check the content and the commit, so r82 is still covered. But this assertion alone would pass if the module were left uncommitted or changed wrongly.

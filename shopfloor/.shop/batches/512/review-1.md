---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-512/review-1
kind: review
batch: batch-512
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/557
head: 997cd8f06af1092ff464f6cb75831ede89a9e843
range: 43255b3df1b72629cc3b2753e4983f9dfd55c26b..997cd8f06af1092ff464f6cb75831ede89a9e843
result: fix-now
---

# batch-512 review 1

## Verdict

The batch builds r83 and r86 as written. r82 and r85 do not agree with the code: a capability that the requirement groups step leaves in groups for a reason other than an empty group gets its test modules' group ids kept without being named. r82 says to rewrite them, and no line asks to keep them. There is one finding to fix and one observation.

## Findings

### f1 Important fix now: a group id of a capability left in groups for text the form has no place for is kept, against r82, and no line asks for it
- item: i1771
- where: shopfloor/plugin/scripts/upgrades/migrate_upgrade_groups_tests.py:34
`mapped` returns "keep, name nothing" for every group id of a capability in `left`:

```
if any(gid in kept.get(name, ()) for name in bound):
    return None, None
```

`plan` in `migrate_upgrade_groups.py` (lines 159-163, read to check this) adds a capability to `left` whenever `capability(text)` raises `Left`. There are three causes (lines 78, 80, 82): a group with no requirement, a group line the requirement form has no place for, and a given block that is not closed. r85 covers only the first: "a requirement group of the capability has no requirement".

Take a capability left in groups for either of the other two causes, whose group g1 has one requirement. All of r82's While holds there, so r82 says "change the test module and keep the test module that holds the requirement id". The code leaves the module unchanged and says nothing about it. Keeping it is the sensible outcome: the capability and its feature keep their group tags, so a rewrite would break the scenarios. But the line asks for the rewrite, and the silent keep is behaviour no line of the batch asks for. The step's own unit test covers only the empty-group case (`LEFT` in `tests/scripts/test_migrate_upgrade_groups_tests.py`).

Fix: write a requirement line, under a new id, that covers a capability left in groups for any reason (for example "a capability the upgrade does not change"). Retire r85 for it, or narrow r82's While to a capability the upgrade changes. Add a unit test for a capability left because of an unplaceable line.

### f2 Minor observation: the code map row and docstrings misstate the several-requirements case and cite only r82, r83
- item: -
- where: shopfloor/docs/reference/code-map.md:475
The new row says a module "of a group of several requirements, named with the id and left as it is". `rewritten` actually keeps that one group id and still rewrites the module's other group ids (r86; `test_beside_a_group_of_several_requirements_a_group_of_one_is_written_as_its_requirement`).

The row and the module docstring of `migrate_upgrade_groups_tests.py` cite "upgrades r82, r83", and the row for `tests/scenarios/upgrades_handlers_groups_tests.py` cites "(r82, r83, i1771)". The code builds r85 and r86 as well.

A second, smaller point: a module that binds two live capabilities that both have g1, each with one different requirement, gets g1 kept with the reason "its group has no one requirement". That reason is untrue there, and no line covers the case (`mapped`, `len(found) > 1`).

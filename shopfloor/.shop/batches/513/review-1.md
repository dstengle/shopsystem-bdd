---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-513/review-1
kind: review
batch: batch-513
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/558
head: 09fb0b56f9c896dfe737e65550ecb40db88ea3d8
range: d9ed485b0015c164ddd5db80b2698591bc6da4e4..09fb0b56f9c896dfe737e65550ecb40db88ea3d8
result: clean
---

# batch-513 review 1

## Verdict

The batch builds all four lines of i1771. The r82, r83, r85 and r86 scenarios and the script tests cover each case: a module rewritten, a module left whole, a group id kept without being named, and a group id named and kept while the module's other ids are rewritten. No test is removed or weakened, the feature file is generated, every run passes as it did at the base, and the new Python files have their code-map rows. The findings below are hardening for inputs that no repository sends today.

## Findings

### f1 Minor observation: a context test module that binds an adapter spec's capability is named and left whole, not rewritten
- item: i1771
- where: shopfloor/plugin/scripts/upgrades/migrate_upgrade_groups_tests.py:56
`plan` adds a capability to `live` and `left` only when it is not under an adapter folder (`if not folder: live[path.stem] = ids` and `left |= set() if folder else {path.stem}` in migrate_upgrade_groups.py:170-173). The step still rewrites adapter capabilities. So `capabilities = set(live) | set(left)` never contains an adapter capability. A test module under the context's tests folder that binds such a capability's feature, for example one that names `langgraph.feature`, gets its group ids reported as `no group of a capability it binds has it`, and the module is left whole. r82 asks for them to be rewritten. The tests folder of an adapter folder is never scanned. I checked this repository: `adapters/langgraph/` has 26 groups and its own `features/`, but no file under `tests/` binds `langgraph.feature` or is named `langgraph_handlers*`. So no module here is affected today. A possible fix is to carry each adapter capability's ids into `rewritten` and scan the tests folder of each adapter folder.

### f2 Minor observation: a group id of a capability that is not codified is named, though no step rewrites that capability
- item: i1771
- where: shopfloor/plugin/scripts/upgrades/migrate_upgrade_groups_tests.py:38
`plan` skips a capability whose `language:` is not codified, so it is in neither `live` nor `left`. A bound module's group id of such a capability therefore falls to `UNMAPPED`: the id is named and the module left whole. r85 says the id is kept and not named, because no upgrade step rewrites that capability. I checked `spec/capabilities/*.md` here and every file is codified, so nothing is affected today.

### f3 Minor observation: a group id that two bound capabilities both have is reported as "its group has no one requirement"
- item: i1771
- where: shopfloor/plugin/scripts/upgrades/migrate_upgrade_groups_tests.py:39
When a module binds two capabilities (one by its file name, one by naming the other's feature) and both have a group `g1` of one requirement, `found` holds two tuples. The id is then kept and named with the reason `its group has no one requirement`. Keeping it is safe, but the reason given is wrong: the id is ambiguous, not a group of several requirements. Also, `HELD` rewrites any quoted `"g<n>"` in a bound module, including a value that happens to look like a group id. No line covers either case.

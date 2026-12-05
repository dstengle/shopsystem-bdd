---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-227/review-1
kind: review
batch: batch-227
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/250
head: ff59f72fb67de93feaa7c0c316b8dbf7a94f5357
range: 2a7ab07fceb73e938bb1c97d21bdba4c549b676d..ff59f72fb67de93feaa7c0c316b8dbf7a94f5357
result: clean
---

# batch-227 review 1

## Verdict

The batch builds both items, and nothing needs fixing before the merge. b1078: the README shows the example module's `object note` block in a `model` fence before the clashing lines. The block matches the module word for word (`plugin/docs/examples/notes-cli/spec/modules/notes-cli.md:13-17`) and links to it. The README adds the "the model says what may happen, the lines what shall" sentence, and step 3 now has Claude ready the item with no approval waited on. Two new tests check this, and no test was removed or weakened. b1079: the code map has rows for the three batch-226 test files. Its rows for `migrate_upgrade_conftest.py`, `batch_brief.py` and `measure_batch_read.py` now name `EARLIER`, the `CLAUDE.md` lookup up to the git top with batch_command's `kept`, and `sessions_dir`. I checked each of these against the scripts in the Tree. Every run passed at Head and at the base, and the size is well under the limit. One minor observation.

## Findings

### f1 Minor observation: the code map's test_readme_pitch.py row does not name what b1078 added to it
- item: b1078
- where: docs/reference/code-map.md:510
The `tests/scripts/test_readme_pitch.py` row still describes the README pitch as b1072 left it. It does not mention the new checks: the note's lifecycle block, taken word for word from the example module and placed before the clashing lines, and the basic flow's step 3 having Claude ready the item. The test's docstring was updated, but the map row was not. b1078's chore files leave out the code map, so the batch could not touch the row. A later code-map chore could add these two checks to the row, as b1079 did for batch-226.

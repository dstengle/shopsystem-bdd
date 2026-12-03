---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-196/review-1
kind: review
batch: batch-196
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/217
head: 2ed4e30a66f8b0201ea9444348f491ad5be29f43
range: cac3ee4c6467d8030d586d08f6cbe50d23ef50d6..2ed4e30a66f8b0201ea9444348f491ad5be29f43
result: clean
---

# batch-196 review 1

## Verdict

The batch builds both items: applying#r68, upgrades#r55 on its given block, and b929's chore within its listed files. There is nothing to fix now. No test is removed or weakened: g65 is retired by g68, whose handlers keep g65's checks, and `test_the_module_map_is_whole` is only renamed. The change goes against no judgement decision: 0155 is built, and the old-folder fallback in `spec_modules` is what b931's notes ask for (0097 says a compatibility path is not needed, it does not forbid one). The code-map rows are there and all runs passed. I read the change and ran nothing. The observations below are for the person; the first is a difference between r55's words and b931's own notes.

## Findings

### f1 Important observation: r55 says every tracked file that mentions the old folder, and the step leaves out six places
- item: b931
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:20
The line says the upgrades service shall "return every tracked file that mentions an old modules folder", and the glossary's tracked file is any file committed in the repository. `plan` names no file under `.shop/`, `spec/decisions/`, `spec/capabilities/` or `features/`, nor `CHANGELOG.md` (`KEPT`), so those that mention the folder are not returned. `test_what_is_never_edited_is_not_named` asserts exactly that. In this repository `spec/capabilities/` and `spec/decisions/` hold about twenty-three such files. The scenario's t1 and t2 are README.md and the index file, so it does not see the difference.
It is an observation and not `fix now` because b931's notes order this exclusion explicitly, and a fix in code would go against them. It should be settled in the specification: a new line that retires r55 and says which files are returned, or the kept files returned as well with a word that they stay as they are.

### f2 Minor observation: the index file is changed only when its prose holds the path
- item: b931
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:67
r55 says the service shall change the index file of this bounded context, with no condition on what the index says. `plan` puts `spec/index.md` in `changes.texts` only when `edit(text) != text`. Read, not run: an index file with no `spec/model/` in its prose, such as one `migrate init` founds, is left as it is, as `test_every_file_of_the_old_folder_moves` shows with `changes.texts == {}`. A bare `spec/model` with no slash after it is not rewritten either (`OWN` needs the slash), only named. The given block has the path, so the scenario passes. Nothing useful could be changed in such an index; the line is what is too wide.

### f3 Minor observation: a relative link or a path joined in code is not seen as a mention
- item: b931
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:21
The vocabulary's `mention` is "a text holds the path, a relative link to or the id of a thing". `MENTION` finds only the text `spec/model`. A page `spec/vocabulary/cart.md` that links `../model/cart.md`, or a script that reads `root / "spec" / "model"`, is not named, though the move breaks it; docs/upgrading.md says a script or test that reads the folder is named. I searched the tree for a `model/` or `../model/` Markdown link and found none, so no file here is known to be affected. Hardening: also match a relative link that resolves into the old folder and the joined spelling, or say in docs/upgrading.md that only the written path is found.

### f4 Minor observation: an emptied folder is removed in an unordered pass and only one level up
- item: b931
- where: scripts/upgrades/migrate_upgrade.py:153
`apply` walks a set of the moved files' direct parents and removes each that is empty. With `spec/model/sub/x.md` and `spec/model/cart.md` both moved, when `spec/model` comes before `spec/model/sub` in the set it still holds `sub`, so an empty `spec/model/` stays on disk. With only files in `sub/`, `spec/model` is never in the set. Read from the code; not run. It is harmless to readers, since `spec_modules.found` takes `spec/modules/` first, and git keeps no empty folder. Sorting deepest first and walking up the parents would close it. The same loop also runs for the moves of earlier steps, where it only removes folders git does not track.

### f5 Minor observation: the test's docstring says more than the test checks
- item: b931
- where: tests/scripts/test_spec_modules.py:45
`test_no_other_script_names_the_folder` says that no code names `spec/modules/`, but it skips every match that holds `spec/modules`, so a string `"spec/modules/x.md"` in code passes. It also scans `*.py` only, so the extensionless scripts (`scripts/spec`, `scripts/work`) are not covered; my search of `scripts/` found none of them naming `spec/model`. What b931's notes ask of the test, no `spec/model` spelled and no `model` joined to spec, is mostly checked: `SPELLED` catches the joined forms with `/` and `os.path.join`, not a `("spec", "model")` tuple.

### f6 Minor observation: the change is over the size limit
- item: b931
- where: -
153 files, +909 -336, against a limit of 1000 changed lines. b931 makes most of it: about thirty scripts, the fixtures' moves, the scenario worlds and the docs. b929 is the code map and fourteen other files.

### f7 Minor observation: CLAUDE.md links a file the batch moved
- item: b929
- where: CLAUDE.md:45
CLAUDE.md still names the module map and links `docs/reference/modules.md`, which is now `docs/reference/code-map.md`. b929's notes keep CLAUDE.md out of the chore (directive-17) and give its edit to the session right after the merge, before the next batch starts. Until then the link is dead, and the agents, which now name the code map, read a CLAUDE.md that says otherwise.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-224/review-1
kind: review
batch: batch-224
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/245
head: 97911501acbe756e99b29e22224d7dd8493cf4e7
range: 19df06bd19a9cadf42d17b60f5c3a5ec7bdf2a5a..97911501acbe756e99b29e22224d7dd8493cf4e7
result: fix-now
---

# batch-224 review 1

## Verdict

The batch builds batches#r228 (b1055) and code-analysis#r22 (b1064), but b1062 needs two fixes before merge. Its new `tests/plugin_found.py` makes `tools check --base` fail at Head, where it passed at the base. It also turned an assertion in `tests/scripts/test_layout.py` into one that compares a value with itself.

## Findings

### f1 Important fix now: tools check fails at Head on the layout paths tests/plugin_found.py adds
- item: b1062
- where: tests/plugin_found.py:9
`## Runs` shows `python3 scripts/tools check --base 19df06bd1` as `failed (base: passed)`:

```
== layout ==
tests/plugin_found.py:9: layout path __file__
tests/plugin_found.py:16: layout path grammar
tests/plugin_found.py:22: layout path scripts
```

`tests/plugin_found.py` is a new Python file under `tests/`. The layout rule reads it: `ruled` in `scripts/tools_layout.py:27` exempts only `PATH_MODULES`, which are plumbing/layout and plumbing/plugin_home. The file builds the plugin's folder from `Path(__file__)`, from the text `"grammar"` and from `PLUGIN / "scripts"`. This batch also adds the r228 refusal to `shop work batch done` (`tools_layout.adding`, called at `scripts/batch_tasks.py:192`), so the next task that touches this file will be refused at done.

The b1062 task got through `done` because its branch did not yet hold b1055's check. Its own check, `test_plugin_beside.py`, skips this file on purpose (`path == tests / "plugin_found.py"`). The decision to make it the suite's one path module was never carried into the layout rule.

Fix, choosing one of these:
- Make `tests/plugin_found.py` a path module that the layout rule knows. That changes `scripts/tools_layout.py`, which is not in b1062's chore files, so either widen the chore files to include it or record that the rule exempts this file.
- Rewrite `plugin_found.py` so it adds no layout path.

Either way, `tools check --base` has to pass at Head.

### f2 Important fix now: an assertion of the plugin home's scripts made a tautology
- item: b1062
- where: tests/scripts/test_layout.py:60
`test_the_plugin_home_holds_the_plugins_parts` asserted that `plugin_home.script` resolves under the plugin's own `scripts/` folder:

```
-    assert plugin_home.script("spec") == PLUGIN / "scripts" / "spec"
+    assert plugin_home.script("spec") == plugin_home.script("spec")
```

The new line compares a value with itself, so it always passes and checks nothing. This is a weakened test. Fix: compare against an independent expectation, for example `plugin_found.SCRIPTS / "spec"`, or `PLUGIN / "scripts" / "spec"` as before, since `PLUGIN` is now `plugin_found.PLUGIN`.

### f3 Minor observation: work batch done's layout check reads no context folder below the worktree's top level
- item: b1055
- where: scripts/tools_layout.py:111
`adding` lists changed files relative to the task's worktree top (`cwd=tree`). `ruled` then keeps only paths whose first part is `scripts`, `hooks` or `tests`.

When the context is a project folder below the repository's top level (b1063, batches r224-r227), every changed path starts with the project folder's name. Then `adding` finds nothing and `done` lets a layout path through. r228 does not name a project folder, so this is hardening.

What I read: `adding` passes `--relative` with `cwd=tree`, and `tree` is the worktree top from `tree_of` (`scripts/batch_tasks.py:171`). `tools check`, by contrast, now runs from `layout.context_folder()` (b1064). Running `adding` from the context folder inside the tree would make it match.

### f4 Minor observation: the code map's tools_check row does not say changed files are read relative to the context folder
- item: b1064
- where: docs/reference/code-map.md:18
b1064 makes `tools check` read the changed files relative to the context folder (`kept`, with `--relative`) and run import-linter from that folder. The row for `scripts/tools_check.py` was not updated and does not mention `kept` or reading relative to the context folder. Fix: add that to the row.

### f5 Minor observation: the change is over the size limit
- item: b1062
- where: -
`## Size` gives 164 files, +913 -351. That is 1264 changed lines against a limit of 1000. Most of it is b1062's chore (commit 88d61014d), which rewrites about 150 test files to read plugin_home or plugin_found in place of their own paths.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-222/review-1
kind: review
batch: batch-222
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/243
head: 5d55d7ef5a591da7268f90379d5859908af3484a
range: 60b643acd229f03a666021ecbcba998e8ad02634..5d55d7ef5a591da7268f90379d5859908af3484a
result: fix-now
---

# batch-222 review 1

## Verdict

The batch builds both items. The model_facts change in b1059 and the migrate_init change in b1060 each do what their item asks, and each test covers its item's cases. One finding must be fixed now: the `check` run fails at Head after passing at the base, because b1059's new test adds a layout path text.

## Findings

### f1 Important fix now: b1059's test adds a layout path, so `tools check` fails at Head
- item: b1059
- where: tests/scripts/test_old_layout_folders.py:50
The run `python3 scripts/tools check --base 60b643acd` exits failed at Head and passed at the base. Its output shows why:

```
== layout ==
tests/scripts/test_old_layout_folders.py:50: layout path records/
```

Line 50 compares against the literal `"records/"`:

```
assert [p.split(":")[0] for p in _named(tmp_path)] == ["records/"]
```

`scripts/tools_layout.py` (`opens_folder`) reports any string whose first path segment is a layout folder (`records` is in `FOLDERS`). This rule (decision 0168) covers every Python file under `tests`. The batch must leave `check` passing.

Fix: build the expected text from the layout instead of a literal, for example `[_old(tmp_path)["records"].name + "/"]`. The same file's line 174 already does this with `n + "/:"`. Then rerun `tools check`.

### f2 Minor observation: read_layout also skips an old folder that only holds a layout folder, which is more than the item's Work note asks
- item: b1059
- where: scripts/model_facts.py:34
The item's Work note says "passes over each old folder path that equals one of the layout's own folders". The code skips an old folder whenever any of the layout's own folders is at it or inside it (`p.is_relative_to(d.resolve())`). For example, with `shop = "work/kept"`, `work/` is never reported, even if it also holds old-layout content beside `kept/`. The commit subject, the docstring, the test `test_a_shop_folder_inside_an_old_folder_is_no_old_folder` and the code-map row all state this wider rule openly, and it fits the title's "names as one of its own folders" loosely. It is recorded only so it is a known choice. No reproduction of a wrong answer against a line.

I checked one risk in b1060: if the commit is refused, could `shop_files.committed` delete the existing `context.toml`? It cannot. `committed` (scripts/plumbing/shop_files.py:84-91) unlinks only paths that did not exist before. `context.toml` existed before, so it gets its original bytes back. The data is safe.

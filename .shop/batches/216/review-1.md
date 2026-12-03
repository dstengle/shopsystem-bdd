---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-216/review-1
kind: review
batch: batch-216
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/237
head: 22a53526a4a68a56aa24468db554995b8bdd8519
range: d69c705434e3fb53e273b02110b28f36c9741eeb..22a53526a4a68a56aa24468db554995b8bdd8519
result: fix-now
---

# batch-216 review 1

## Verdict

Both items are built. b1030's search now stops at the git repository's top level, and a test and a scenario cover it. b1023's scripts find a context's files through `layout` and `plugin_home`, and every commit for it stays inside its chore files. There is one finding to fix: `tools check` passed at the base and fails at Head, because b1030's new test code writes the default layout's paths by hand. There are also two hardening observations.

## Findings

### f1 Important fix now: tools check fails at Head on layout paths b1030's tests write by hand
- item: b1030
- where: tests/scenarios/shop_handlers_layout.py:74
`python3 scripts/tools check --base d69c705434e3fb53e273b02110b28f36c9741eeb` passed at the base and fails at Head. Its layout section gives these lines:
```
== layout ==
tests/scenarios/shop_handlers_layout.py:74: layout path spec
tests/scripts/test_layout.py:29: layout path spec
tests/scripts/test_layout.py:30: layout path spec
```
All three lines come from b1030's commit d122472cd:
- `nested()` builds the outer index as `step.repo / w["outer"] / "spec" / "index.md"`.
- `test_the_search_stops_at_the_top_level_of_the_git_repository` builds `tmp_path / "spec" / "index.md"`.

The check holds the repository's own rule that no file names a context's layout by a literal path, so the batch must not leave it failing.

Fix: name the index through the resolver, as the new b1023 tests in the same file already do. For example:
```
index = layout.default(step.repo / w["outer"]).index
index.parent.mkdir(parents=True)
```
In test_layout.py, use `layout.default(tmp_path).index` the same way.

### f2 Minor observation: spec_preview's whole copy drops a top folder that holds a nested spec folder
- item: b1023
- where: scripts/spec_preview.py:1960
`_beside` leaves out the first part of the spec folder's relative path from the links it makes (`copied = {Path(lay.relative(lay.spec)).parts[0], grammar.name}`). `laid` copies only the spec folder itself.

Take a layout file with `spec = "docs/spec"`. The copy holds `docs/spec`, but every other entry of `docs/` is neither linked nor copied, so a whole preview misses them. The default layout and a one-level spec folder are not affected, and no client uses such a layout today.

Reproduction: write `context.toml` with `spec = "docs/spec"` and another file under `docs/`, then run a whole preview of an item. The other file is absent from the copy.

### f3 Minor observation: a path of the plugin named from its home fails when HOME comes from $CLAUDE_PLUGIN_ROOT
- item: b1023
- where: scripts/model_rules.py:956
`implemented` now names `plugin_home.relative(plugin_home.script("model.lp"))`. The base hard-coded `scripts/model.lp`.

`SCRIPTS` is always the folder this module is in. `HOME` is `$CLAUDE_PLUGIN_ROOT` when the folder above the scripts holds no `grammar/` (I checked scripts/plumbing/plugin_home.py:9-18). In that case `relative_to(HOME)` raises `ValueError` where the base gave an answer.

An installed plugin keeps `scripts/` and `grammar/` side by side, so no client reaches this today. It is hardening only.

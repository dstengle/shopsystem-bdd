---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-217/review-1
kind: review
batch: batch-217
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/238
head: 6d40a6644284a55c7ab0f921eee249829023cb50
range: a3f8e50c36b6bfdc145564c8758c7866cbdda8a5..6d40a6644284a55c7ab0f921eee249829023cb50
result: fix-now
---

# batch-217 review 1

## Verdict

Both chores pass their checks, and every run is clean at `Head:`. The diff replaces hard-coded paths with the layout module, and for the default layout it keeps behaviour the same. One finding needs fixing now: `migrate upgrade` now writes the plugin-version file at one path and stages another. In a context with its own layout file, that inconsistency crashes the command where it used to work. Two observations follow on the same theme: several call sites still take their paths from `layout.default()` rather than from the context's own layout.

## Findings

### f1 Important fix now: migrate upgrade writes the plugin-version file through the layout but stages the default path
- item: b1025
- where: scripts/upgrades/migrate_upgrade.py:260
`upgrade` now writes the version file where the context's layout puts it, but it still runs `git add` on the module constant, which is always the default path:

```
layout.located(root).plugin_version.write_text(plugin_version() + "\n")
git(root, "add", "-f", "--", VERSION_FILE)
```

`VERSION_FILE` is `layout.default().plugin_version.as_posix()`, which is always `.shop/plugin-version`. Take a context whose layout file sets `shop = "work"`. The file is written to `work/plugin-version`, and then `git add -f -- .shop/plugin-version` fails with "pathspec did not match". `git` is called with `check=True`, so `migrate upgrade` crashes after it has applied every step's changes and before it commits. Before this change, the write and the add used the same path, so the command finished. The item exists so that a context with its own layout file is read right; this change instead breaks a command that worked in that context. Fix: stage the path that was written, for example `lay.relative(lay.plugin_version)`. Use that same relative path in `no_version`'s message (line 106) and in `shop_inspect.py`'s use of `VERSION_FILE`, or leave them and say so.

### f2 Minor observation: module constants built from `layout.default()` still ignore a context's layout file
- item: b1024
- where: scripts/backlog_items.py:14
Many constants now come from `layout.default()`. They pass the detector, but callers join them onto `root`, so they still point at the default layout and never ask `layout.located(root)`. Examples: `backlog_items.BACKLOG`, `batch_plan.BATCHES`, `conversation_quote.QUOTES`, `directive.DIRECTIVES`, `request_text.REQUESTS`/`FROZEN`, `shop_frozen.WORK`, `delivery_settings.REL`, `shop_contexts.REL`, `backlog_universal.REL`, `backlog_forms.UNIVERSAL_REL`/`INDEX_REL`, and `tools_map.MAP`. In b1025's scope the same pattern appears in `migrate_upgrade_codified.CAPS`/`RESTATED` (used as `root / CAPS` at lines 126, 225 and 227), `migrate_upgrade_ids.WORK`, `migrate_upgrade_simplified.WORK`/`MARKER`, and `migrate_init.CONFTEST`. The item's notes say the scripts ask `layout.of(root)` so that a context with its own layout file is read right. With `shop = "work"` in the layout file, the backlog is still read from `.shop/backlog`, while other call sites (for example `directive.target_exists` and `shop_ids.held`) now look under `work/backlog`, so the two halves disagree. The chore check cannot see this. It needs its own item, unless that was always meant to be a later step.

### f3 Minor observation: the domain upgrade checks the modules folders at their default paths but writes under the context's layout
- item: b1025
- where: scripts/upgrades/migrate_upgrade_domain.py:89
`plan` checks the modules folders as `(root / f).is_dir() for f in (spec_modules.FOLDER, spec_modules.OLD)`, both at their default paths. It then writes `lay.spec / spec_modules.OLD_NAME / <area>.md` under the context's layout. In a context whose layout file moves `spec`, the guard never sees an existing modules folder, so the step would write a second model scaffold over a context that already has one. No client sets a non-default spec folder today. Fix: build the guard from `lay.spec / spec_modules.NAME` and `lay.spec / spec_modules.OLD_NAME`.

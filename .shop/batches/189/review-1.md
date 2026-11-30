---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-189/review-1
kind: review
batch: batch-189
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/210
head: ec4495db71ea7b17605d263e6aeaeb9ed5d14e65
range: 700ae202c0b1249c2751918f32ba8634cf4f3fb1..ec4495db71ea7b17605d263e6aeaeb9ed5d14e65
result: fix-now
---

# batch-189 review 1

## Verdict

Both chores are built: the names, grammar files, fixtures, docs and skills say module. One finding to fix: b921 also renamed a keyword of the item file's own format, so an open item written by an earlier release no longer reads, against the item's "No behaviour changes". I read `change.diff` in parts and did not read every hunk. The unread parts are most rows of `docs/reference/modules.md` after its first 100 diff lines, and the entailment and request-4 fixtures' frontmatter hunks.

## Findings

### f1 Important fix now: an open item whose new capability says area, or that retires an area, no longer reads
- item: b921
- where: scripts/backlog_section_render.py:18
`NEW_FIELDS` went from `area` to `module`, and `backlog_retire.py`'s bullet from `- area` to `- module`. Both are the stored format of `.shop/backlog/b<n>.md`, not identifiers. Until this batch `work line --capability ... --module m` wrote `area: m`, and `--retire-module m` wrote the old bullet.

I read `backlog_section.NEW` (line 62), `new` and `capability_line`. `NEW` no longer matches an `area:` line, so it falls through `new` to the later branches and their refusal, and a following `kind: port` is out of order. `backlog_retire.Lines.line` refuses the old bullet.

Every command that reads such an item calls `read` first (`work line` in all its forms, `--remove` included, and the batch's lay). An open item so written can therefore not be readied, laid or repaired through `work`. Two other effects follow from one such open item:
- `backlog_retract.holders` catches the refusal and returns an empty list for the whole backlog.
- `backlog_serves._holder` refuses another item's `--serves`.

The 0.46.0 step (`migrate_upgrade_modules.plan`) rewrites `spec/` and `.shop/modules.toml` only, never `.shop/backlog/`. In this repository only delivered items hold the old lines (b576, b602, b611, b636, b872, b899); those loops skip them by status, but a consumer's open item has no way out. The other readers of the old field kept their fallback through `upgrades/module_field`; these two did not.

Fix: read the old spelling in both places through `upgrades.module_field`'s `OLD` (`NEW` and `new` taking it as `module`, the retirement bullet taking it as the kind `module`), write only `module`, and add a test that reads an item in the old form. The fallback then goes with the others under b927.

### f2 Important observation: the published contract's object key changed from area to module and no page says so
- item: b921
- where: scripts/contract_form.py:21
`spec prepare` and `spec publish` now print `module = "..."` under each `[objects."<object>"]` in place of `area = "..."`, an output other contexts obtain. `problems` now names `area` as "no key of the contract form" in a contract published before. I checked the reach: `problems` is called only by `tests/scripts/test_contract_form.py`, and no script reads an object's key, so obtained contracts still work. No test asserts the key. The check's grep forces the rename, and decision 0097 allows a clean break, but the upgrade text should say it.

### f3 Minor observation: upgrading.md's 0.46 section leaves out the renamed outputs
- item: b922
- where: docs/upgrading.md:910
"From 0.45 to 0.46" lists the rewritten files and the command options. It does not name the item block's `module:` line, the retirement bullet, the contract form's key, or the refusal reasons now worded `module ...` (`module holding a term` and the like, which match `spec/model/tracking.md`). A reader of the section cannot tell that stored items and contracts changed.

### f4 Minor observation: model files in the current fixtures keep a module line the model form does not have
- item: b921
- where: tests/scripts/fixtures/domain-model/spec/model/notes.md:3
Decision 0154 takes the `area:` line out of a model file, and `module_forms.model` describes a frontmatter of id, kind and `imports:`. The fixtures and handler worlds that stand for a current repository were changed word for word to `module: <x>`, still with `id: model/...` and `kind: core` or `supporting`. No release writes that form. `domain_model.py`'s docstring and its module-map row also list `module` among a model file's fields. The item's notes ask only for `module:` in fixtures, so this is recorded, not held.

### f5 Minor observation: the old-field fallbacks lost most of their test coverage
- item: b921
- where: tests/scripts/test_backlog_capability.py:117
The worlds that exercised `backlog_capability._converted`, `backlog_retire_module.FIELD` and the v_m1 and coupling readers with the old field now use `module:`, as the item asks of current fixtures. The fallback code is kept. Outside the upgrade tests, the only test I found that reads it is `test_spec_composition.py`'s capability not yet upgraded. A break of the fallback in `FIELD` (the retire lay taking the old line out) would go unseen until b927 removes it.

### f6 Minor observation: eleven core modules now import from the upgrades package
- item: b921
- where: scripts/upgrades/module_field.py:1
`module_of` moved out of `plumbing/frontmatter.py` into `upgrades/`, the one place under `scripts/` the check's pathspec skips. Eleven specification and tracking Python modules (`domain_model`, `spec_read`, `spec_vocabulary`, `backlog_capability` and others) now import the upgrades package, which imports `spec_composition`, `spec_read` and `backlog_model_module` back. I verified that the model files of specification and tracking import upgrades and that both import contracts are kept. `spec coupling` will count these imports until b927.

### f7 Minor observation: a Python test module is still called a module in building-a-batch
- item: b922
- where: skills/building-a-batch/SKILL.md:25
The edited line says "Python test module" at its start, but its "step 6, shows a whole module" still means a Python file.

### f8 Minor observation: the change is over the size limit
- item: b921
- where: -
181 files, +1106 -1066 against a limit of 1000 changed lines. Nearly all of it is b921's renames in `scripts/`, `tests/` and `docs/reference/modules.md`; b922 is a small part.

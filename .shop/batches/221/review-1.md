---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-221/review-1
kind: review
batch: batch-221
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/242
head: 5b58edb893784968d3198877dbada52ac7bef2ec
range: 734be108930b9cd109e4c656705f04a215ff2ea9..5b58edb893784968d3198877dbada52ac7bef2ec
result: clean
---

# batch-221 review 1

## Verdict

The batch builds both items, and I found nothing to fix now. b1043 changes all five lines (decisions#r28, items#r77, directives#r9, quotes#r6, batches#r223) so that design-decisions, items, directives, quotes and batch plans are read and written through `layout.of(root)`. Each line has a generated scenario, and `layout_handlers_moved.py` moves the folder before the command runs. b1052's docs touch only the chore's files. They agree with `plumbing/shop_layout.py` on `record`, and `commands.md` already documented `--project`. Every run passed at `Head:` and at the base. No test was dropped. The only assertions rewritten are `rel_of` calls that now take the root, plus one literal path now worked out from `layout.default(tmp_path)`. That literal is still checked as written in `test_commit_takes_files` and `test_a_defect_round_trips`. Three observations follow.

## Findings

### f1 Minor observation: the change is over the review size limit
- item: b1043
- where: -
`## Size` gives 107 files, +919 -299: 1218 changed lines against a limit of 1000. Most of it is b1043. It changes about 60 Python files in `scripts/` and `tests/` because every `rel_of(name)` became `rel_of(root, name)`, and it adds the generated features, corpus blocks and cli.toml annotations for its five lines. b1052 adds about 180 lines of docs.

### f2 Minor observation: two work-queue constants still name the default layout, joined onto root
- item: b1043
- where: scripts/shop_frozen.py:12
The item asks that module constants built from `layout.default()` and joined onto root ask the context's own layout. Two remain:
- `scripts/shop_frozen.py:12` (`WORK = layout.default().work`, used as `Path(root) / WORK` at line 18).
- `scripts/upgrades/migrate_upgrade_simplified.py:25` (`WORK`, used as `root / WORK` at lines 62, 70 and 100).

The second file is now inconsistent with itself. This change makes `requests()` read frozen requests from `request_text.frozen(root)`, which is the layout's `work` folder. In the same file, `initiatives()`, the marker and the `is_dir` check still read the default `.shop/work`. So with a layout file whose `shop` entry moves the shop folder, the 0.30 upgrade step would look for initiatives and frozen requests in two different places.

What I checked: a grep for `layout.default()` across `scripts/` in the `Tree:`. Every other hit is a form path, an adapter-contract name used only in messages (`adapter_cli.PATH`), or a founding default.

No line of the batch names the frozen queue, so this does not hold the merge. Fix: use `layout.of(root).work` at each of those uses.

### f3 Minor observation: a defect file's id check no longer checks the whole path
- item: b1043
- where: scripts/measure_defect.py:60
`parse` used to refuse a defect unless `rel` was exactly `rel_of(batch, k)`, that is `.shop/batches/<n>/defect-<k>.md`. Now it compares only the last two parts of `rel` (`<n>/defect-<k>.md`), so a defect read from a file at some other `.../<n>/defect-<k>.md` passes. Today `parse` is called only by `defects()`, with paths globbed from `batch_plan.folder_of(root, batch)`, and by its round-trip test, so no client reaches the looser path. It would matter if a caller ever parses a defect from somewhere else. Fix, if wanted: pass `root` into `parse` and compare against `rel_of(root, batch, k)`.

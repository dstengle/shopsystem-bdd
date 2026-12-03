---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-218/review-1
kind: review
batch: batch-218
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/239
head: 4257f55022fd08a233afd42242a6df4c69d51eb1
range: 9d4a59b05db4c68d08b02d95e251a99182c67f19..4257f55022fd08a233afd42242a6df4c69d51eb1
result: fix-now
---

# batch-218 review 1

## Verdict

The batch builds all four of b1011's lines (shop r18 to r21). One finding needs fixing: the check run fails at Head and passed at the base. Two observations go with it.

## Findings

### f1 Important fix now: `tools check` fails at Head on two unsorted import blocks the batch added
- item: b1011
- where: scripts/shop_locate.py:20
The run of `python3 scripts/tools check --base 9d4a59b05` ends `failed` at Head and `passed` at the base. Ruff reports two errors:
```
scripts/shop_locate.py:20:5: I001 [*] Import block is un-sorted or un-formatted
scripts/work_items.py:39:5: I001 [*] Import block is un-sorted or un-formatted
```
Both lines are imports inside a function that this batch added: `from plumbing import shop_layout    # read when ...` in `located` (commit 1b7a654b4) and `from plumbing import layout     # at use, not at load ...` in `spec_root` (commit dbfcb5b7a). The comment after each import is not formatted the way ruff's isort rule wants. The batch cannot be merged while its own check fails. Fix: run `ruff check --fix` on the two files, or put each comment on its own line above its import. Then rerun `tools check`.

### f2 Minor observation: once a shop root lists contexts, `spec_root` in work_items stops falling back to pytest's root and refuses instead
- item: -
- where: scripts/work_items.py:42
The risk: `layout.located` now calls `shop_layout.refuse_bare` (r20), and `located` has callers beyond `work context paths`. I looked at one, the pytest plugin's `spec_root`. It calls `layout.located(here)` for each folder from where pytest started up to `/`. Before this batch, a folder with no `spec/capabilities/` was passed over. Now a shop folder whose `shop.toml` lists contexts and that holds no `spec/index.md` or `context.toml` raises `Refused` while pytest is configuring. To reproduce: start pytest in the root of a shop whose `shop.toml` lists `shopfloor = "shopfloor"` and has no spec at the root. It stops at configuration instead of using pytest's root. No line asks `spec_root` to refuse, and no client does this today. Hardening: have `spec_root` (and any other caller that walks parent folders) check `holds_context` before calling `located`, or catch the refusal.

### f3 Minor observation: `--project` accepts a folder outside the shop folder
- item: -
- where: scripts/shop_project.py:33
`founded` builds the folder as `top / project` and takes its path relative to the shop folder, so `--project ../x` gives `../x`. `shop_layout._relative` accepts that, because it only rejects absolute and empty values. The keep then writes files outside the repository, and `shop_files.committed` gets paths it cannot commit: git refuses, after the files are already written. r21 says nothing about such a folder. Hardening: refuse a project folder that does not resolve inside the shop folder, naming it, before anything is written.

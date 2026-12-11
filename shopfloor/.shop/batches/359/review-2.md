---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-359/review-2
kind: review
batch: batch-359
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/380
head: dd6ae3cece5e1e5b07d71a6918cd43dd0954cd2d
range: ce8dd2966863d9d1d5bcca9403d9bbb0c963de87..dd6ae3cece5e1e5b07d71a6918cd43dd0954cd2d
result: clean
---

# batch-359 review 2

## Verdict

The fix for f1 is correct. `moved` now sends every subcommand of `features` and `tools` that reads no `--root` to the context folder. `--root` is passed on only to features `generate` and `vocab` and to tools `check` and `size`. I checked this against the parsers in `plugin/scripts/features:225-262` and `plugin/scripts/tools:128-175`. The tests cover the routing with a unit case and an end-to-end run of `shop --root c1 features count`. One observation; nothing to fix now.

## Findings

### f3 Minor observation: relative paths given to a moved tools subcommand are now read from the context folder
- item: i1450
- where: plugin/scripts/shop:83
`shop` now changes into `--root`'s folder before it runs tools `probe`, `install`, `map`, `tests-of`, `untested` and `refs`. So a relative path in their arguments is now read from that folder, not from the folder the person ran `shop` in. This covers `--python .venv/bin/python` and the targets of `tests-of` and `untested`. `tools check`, which still takes `--root`, reads its paths from the current folder, as its contract says (`plugin/scripts/tools:98`). The two kinds of subcommand therefore read relative paths differently.

The risk was a relative interpreter or target that no longer resolves after the change of folder. I verified that `tools_env.interpreter` gets `--python` exactly as given (`plugin/scripts/tools:173`) and that nothing makes it absolute first. No requirement line names either reading.

Reproduction: from the shop's root, run `shop --root shopfloor tools --python shopfloor/.venv/bin/python probe`. The interpreter is looked up as `shopfloor/shopfloor/.venv/bin/python`.

## Earlier findings
- f1: fixed

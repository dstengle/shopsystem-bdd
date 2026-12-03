---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-187/review-1
kind: review
batch: batch-187
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/208
head: 252a39385debe621b99a831d2e8ea6f02ad4aa6d
range: 9f7e51602bc8fdf0f1672b0738036843d0a43db6..252a39385debe621b99a831d2e8ea6f02ad4aa6d
result: clean
---

# batch-187 review 1

## Verdict

The batch builds all 34 requirement lines of b790, and every line in the brief has a matching change. The new lines replace the retired ids applying r5, r18-r25 and r48-r51, batches r192, checking r69, r101, r145-r149 and r166, drafting r69, r72, r78 and r114-r118, and items r64 and r73. Each old id is in its capability's `retired:` list, its scenario is regenerated, its row in `spec/adapters/cli.toml` is moved, and the `Cited by:` line of v_m9 is updated. The model replaces the objects area and `driven port kind of area` with a module object and a driven port object of its own. The attribute kind leaves the model. The drafting service is declared again with `retire module`. The vocabulary entries follow. `work line --area` and `--retire-area` become `--module` and `--retire-module`, as decisions 0097 and 0153 ask, with no shim. Searches in the `Tree:` find no remaining reference to a retired id, to `--area` or to `--retire-area`, outside the CHANGELOG's history and decision 0153's own text. No requirement line still says area. The step bindings follow the new texts. The only handler removed is the one for `the kind of the area a1 is port`, a step no scenario has any more, so no test is weakened. Every run exits 0. The module map rows the change touches say the new options. One observation: the change is over the size limit.

## Findings

### f1 Minor observation: the change is over the review size limit
- item: b790
- where: -
`## Size` gives 46 files, +1311 -1313, against a limit of 1000 changed lines. All of it is b790's, the batch's only item. Most of it is generated or mechanical, in this order:
- the regenerated `features/*.feature` and `grammar/corpus/spec/*.md`;
- the retired and re-worded lines in `spec/capabilities/*.md` and `spec/adapters/cli.toml`;
- the drafting service and its vocabulary entries moved in `spec/model/tracking.md` and `spec/vocabulary/tracking.md`;
- the step handlers renamed from area to module.

The item's notes expected this ("its estimate passes the review limit and it is picked alone"): a term and its synonym cannot live in one layer (v_t20), so the rename and every line that says it go in one batch. This is recorded only and does not hold the merge.

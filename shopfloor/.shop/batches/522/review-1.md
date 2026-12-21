---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-522/review-1
kind: review
batch: batch-522
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/565
head: e44fa967ff5fb18ade33015832d83ee7eaadb881
range: df9a5074c1daeecd3190617ca77caf196beb2d64..e44fa967ff5fb18ade33015832d83ee7eaadb881
result: clean
---

# batch-522 review 1

## Verdict

The batch builds i1779's fourteen lines, and no finding needs fixing before the merge. No test is weakened: the deleted `drafting_handlers_serves.py` served only r71, which was retired before this batch, and r159's case in `drafting_handlers_titled.py` covers the same behaviour. The four observations are the change's size and some leftover wording and wiring.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1779
- where: -
The range changes 43 files, +865 -952, over the limit of 1000 changed lines. i1779 is the batch's only item, so it makes all of it. Much of the count is generated or moved text: `features/*.feature`, `grammar/corpus/spec/*.md` and the retired and re-added requirement lines.

### f2 Minor observation: two vocabulary entries still define a violation's cause by the retired group
- item: i1779
- where: shopfloor/spec/vocabulary/specification.md:588
The change retires the value `group of another item` and adds `requirement of another item`, but two entries beside it keep the old wording. `specification content` still says the violation is "neither an unbound graph node nor a group of another item", which names a value the model no longer has. `cause` (line 586) still says "a requirement group of another item of the batch with no scenario". `plugin/docs/work-structure.md:691` repeats the first. No behaviour depends on this text, but r526 is read through these definitions. Fix: reword both entries to name a requirement of another item on a later item, and let the work structure page follow.

### f3 Minor observation: the CLI contract still gives dedicate's requirement as the second positional
- item: i1779
- where: shopfloor/spec/adapters/cli.toml:1915
Risk checked: whether the contract's parameters match the lines now listed under `drafting.dedicate`. The table still holds these parameters, which this change leaves as they were:

```
requirement = { positional = 2 }
"requirement group" = { option = "--serves" }
```

That fitted the retired r93, where the group was dedicated and the requirement was the line's text. In r165 to r168 the requirement is the thing dedicated, and `work line` takes it from `--serves <cap>#r<n> <job>`. Only the form with `--into` and a line takes it as the positional text. The change did add `requirement = { option = "--graph" }` for `drafting.join graph`, so the two operations now differ. The command itself behaves as the lines say. Fix: map `requirement` to `--serves` on a later item, when the `requirement group` parameter goes.

### f4 Minor observation: the capability file reference still speaks of groups serving a job
- item: i1779
- where: shopfloor/plugin/docs/reference/capability-file.md:125
The edited paragraph now says `--serves <cap>#r<n> <job>`, but its next sentences still say a trace starts from "the groups that serve it", and that `shop spec check` warns of "a job no group serves" and of a capability "none of whose groups serves a job". The example above it is still headed `### [g14]`, a form `shop spec check` now refuses. A reader who copies the example writes a capability file the plugin will not read. Fix: reword the paragraph and its example for requirements on a later item.

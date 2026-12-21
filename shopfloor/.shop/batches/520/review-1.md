---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-520/review-1
kind: review
batch: batch-520
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/563
head: a1de016f6871d51c2f33be95f243008ac4dc4294
range: 72987580042124bb770ad64333b8c71472ddc25f..a1de016f6871d51c2f33be95f243008ac4dc4294
result: clean
---

# batch-520 review 1

## Verdict

The batch builds the requirement lines of i1777. I found nothing to fix before the merge, and I recorded five observations.

I checked four risks and found no fault in them:
- **Renamed group ids:** the deleted `group_ids.json` gives a different number for a few requirements of `context-requests`, `records` and `shop`. The `ADDED` table of `tests/scenarios/requested.py` carries the `context-requests` ones to their new ids (r57 to r60 for `requests`, r61 for `intake`).
- **Dropped mixed-form refusal:** `spec check`, `work ready` and `work batch start` still refuse a capability in groups, through `spec_grouped.refuse`.
- **Removed `Model` attributes and facts:** no reader is left in `plugin/scripts` of `restated_by`, `Model.group_of`, `group_id` or `retired_group`.
- **Replaced tests:** those for groups and mixed forms are replaced by tests of the requirement form, or go with the retired lines.

The brief's `## Runs` holds no run of the test suite, so whether the changed handlers pass is not shown there.

## Findings

### f1 Minor observation: the scenario of items r182 no longer checks that the item's own requirement is named
- item: i1777
- where: shopfloor/plugin/scripts/readiness_graphs.py:41
The line says "name the requirement and the graph declaration", and its title means the readied item's requirement. It also mentions "another requirement", and the generated scenario takes "the requirement" as that other one: its Then is `the backlog service names the requirement r3`, the member the graph declaration holds. No Then names r1, the item's requirement.

The code names both: the reason starts with the item's requirement and adds "(it replies to the request of ...)" for the member. The line is therefore met. But a later change that dropped the item's requirement from the message would still pass this scenario, where r131's scenario checked the item's group. Fix, on a later item: word the line so its Then is on the item's requirement, or assert both in a script test of `unjoined`.

### f2 Minor observation: the readiness bar's new reason for a line in a group has no test
- item: i1777
- where: shopfloor/plugin/scripts/readiness_bar.py:200
With `mixed` removed from the reader, `_laid` gained a reason of its own, "a line of the item is in a requirement group". It covers an item whose block holds a `#### [g<n>]` heading while the live capabilities are all in requirements; `spec_grouped.refuse` in `backlog_moves.ready` reads only the live specification. It fits items r177, so it is not code without a line. A search of `tests/` and the docs for its wording finds only the code itself, and `test_spec_read_ungrouped.py` tests `spec_grouped` alone. Fix: a script test that readies an item with such a block and reads the refusal.

### f3 Minor observation: the plugin's documentation still describes groups the check no longer has
- item: i1777
- where: shopfloor/plugin/docs/reference/design-model.md:17
The change removes the node kind `requirement-group` from `model.lp` and `model_facts.py`, but this page still teaches it outside the changed rows:
- The introduction speaks of a scenario "with no `@g<n>` tag", and the explanation of `v_s1` says a scenario comes "from a group of requirement lines".
- The `shop spec facts` example prints `node("...items#g12", "requirement-group")`, and the table of kinds lists `requirement-group`.
- The row of `v15i` says "A retired `g<n>` is back", which the rule no longer finds.

`plugin/docs/reference/commands.md`, which the change does not touch, also still says `work batch review` refuses "a group, or a requirement no group has, with no scenario". Fix: bring both pages to the requirement form, here or with i1778 and i1779.

### f4 Minor observation: the code map's row of conversation_requests.py cites a retired line
- item: i1777
- where: shopfloor/docs/reference/code-map.md:124
The row was edited for the requirement title but still says "items r113, r114, r116". This batch replaces r113 with r181, as the module's own docstring now says. Fix: cite r181 in the row.

### f5 Minor observation: the change is over the size limit
- item: i1777
- where: -
The range changes 97 files, +2718 -4788, against a limit of 1000 changed lines. i1777 is the batch's only item and makes all of it. Much of the size is mechanical: the deleted `tests/scenarios/group_ids.json` is 1713 lines, and the feature files and `grammar/corpus/spec/` make most of the rest. The hand-written change to `plugin/scripts` is small.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-273/review-1
kind: review
batch: batch-273
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/295
head: 6baaced201159608ed00cd9e02876e391799a3ad
range: 5789e3d7f29dbf6e8ff3c9490ebd7bad3e3a5057..6baaced201159608ed00cd9e02876e391799a3ad
result: fix-now
---

# batch-273 review 1

## Verdict

The batch builds all five lines of b1097 (items r128-r130, batches r244, r245), and every run passes. One finding needs fixing: the batch made the catalogue reader emit item facts for `i<n>` items, but its status read still globs `b*.md` only. As a result the v_c4 check can never fire for an `i<n>` item.

## Findings

### f1 Important fix now: the catalogue's item status read still globs b*.md, so v_c4 never fires for an i<n> item
- item: b1097
- where: plugin/scripts/model_catalogue.py:76
The batch changed `items()` (line 40) and the `entry_item` fact (line 95) so that a catalogue entry's `Since:`/`Changed:` line naming `i<n>` gives `entry_item(E, "item/<owner>/i<n>")`. The loop that gives each item's `item_status` was left as it was:
```
for path in sorted(layout.located(self.root).backlog.glob("b*.md")):
```
No `i<n>.md` file gets an `item_status` fact. `model.lp:498` (`v_c4(E, I) :- entry_item(E, I), item_status(I, S), S != "delivered".`) needs that fact, so a catalogue entry that cites an `i<n>` item that is not delivered passes v_c4 without warning. Before this batch the same entry gave no `entry_item` fact and v_c3 would have flagged it. Now the check gives a wrong answer for every new item, and the batch's own `model_domain.py:146` change shows the intended fix (glob `*.md` and filter on the id form). Fix: glob `*.md` and keep only stems that `backlog_items.is_item`-style `[ib][1-9]\d*` matches. Add a test with an `i<n>` item that is `ready` and named in a catalogue entry, and assert that v_c4 is reported.

### f2 Minor observation: agent guidance still tells implementers to write `Item: b<j>` and branch `batch-<n>-b<j>`
- item: -
- where: plugin/scripts/batch_driver.py:38
The driver brief text (`End every commit message with the line Item: b<j> ... --trailer "Item: b<j>"`), `plugin/agents/batch-implementer.md:18,47`, `plugin/skills/building-a-batch/SKILL.md:21,26,58`, `batch_fix.py:2`, `batch_tasks.py:2`, `README.md:156`, `docs/reference/capability-file.md:392-420`, `docs/working-with-claude.md:82` and `shop_ids.py:1-2` still write the item placeholder as `b<j>`/`b<n>`. The docs this batch changed now say `i<j>`. An implementer of item `i7` that reads the brief literally may write `Item: b7`, and `batch done` would refuse it as uncited. `batch next`'s per-task instruction gives the real id (`citing Item: %s`), which lowers the risk. Fix: write the placeholder as `<item>` or `i<j>`.

### f3 Minor observation: no unit test pins the refusal of malformed i-form file names
- item: -
- where: tests/scripts/test_backlog_items.py:95
The refused-stem cases are still `["b07", "b0", "bx", "notes"]`. Now that `ITEM = r"[ib][1-9]\d*"`, nothing checks that `i07`, `i0` or `ix` are refused rather than read as items. Adding them to the parametrize list is cheap.

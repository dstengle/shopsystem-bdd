---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-272/review-1
kind: review
batch: batch-272
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/294
head: e259396bf087b5e0141ddc0766badd5bc8b590db
range: 068cab8e1371c179bf5dab98fa7924562c995f37..e259396bf087b5e0141ddc0766badd5bc8b590db
result: clean
---

# batch-272 review 1

## Verdict

The batch builds all eight lines of b1210. `work epic flow` returns each item of a started epic that is idea, shaped or ready, with `shape item`, `ready item` or `batch item` as its step (r34-r36), and leaves out every item in no started epic (r33). `work epic follow-up` writes the follow-up as an idea and adds it to the epic that holds the item it follows up (r32). The batch pick now takes the ready items of the started epics first, in the order the epics are ranked, and the other ready items after them (r241-r243). No test was removed or weakened, and the `.feature` files are what `features generate` writes (the `--check` run passed). The code map gains rows for `epic_flow.py` and `batches_handlers_epics.py`, and its `batch_pick.py` row is updated. Every run passed at Head, and the change is 693 added and 16 removed lines, inside the 1000-line limit. Nothing to fix now; three observations.

## Findings

### f1 Minor observation: a follow-up of an item in a closed epic joins no epic, though r32 names no epic status
- item: b1210
- where: shopfloor/plugin/scripts/epic_flow.py:57
r32 reads "While an epic holds an item, when a session notes a follow-up from the item, the epics service shall keep the epic that holds the follow-up". It sets no status on the epic. The code skips a closed holder:
```
if holder is None or holder.status == "closed":
    return item, None
```
This matches the refusal in `epic.join` ("an item joins a draft or started epic"), so the code is sound. But r32, read as written, is broken for a closed epic, and the two lines disagree. Reproduction: close an epic that holds b1, then run `shop work epic follow-up "x" --from b1`. It prints `, in no epic`. A later line should name the epic's status (an epic that is not closed), so r32 and the join refusal agree.

### f2 Minor observation: `work epic flow` is refused when an epic lists an item that has no file
- item: b1210
- where: shopfloor/plugin/scripts/epic_flow.py:24
`flow` calls `backlog_items.find(root, n)` for each item of each started epic. `find` raises `Refused("there is no item ...")` when the item's file is missing (backlog_items.py:211-216). So one stale entry in a started epic's `items:` refuses the whole flow, where the roadmap builds a dict of the items. Not a crash: the refusal is clean. No line names this case today.

### f3 Minor observation: `work batch start` now reads every epic file, so a malformed one refuses the pick
- item: b1210
- where: shopfloor/plugin/scripts/batch_pick.py:44
`by_epic` calls `epic.epics(root)`. That call raises `Refused` on an epic file not named `<n>.md` (epic.py:53-54) and on one whose id does not match its name (epic.py:69-70). Before this change, opening a batch never read `.shop/epics/`. So a bad epic file now stops every batch from opening, even when no epic is started. This is hardening for an input `work` itself does not write.

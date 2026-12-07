---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-269/review-1
kind: review
batch: batch-269
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/291
head: 19d0363daf46c3f79088ef4228fdcb480b5e2b44
range: 4d667cd888814de88ae2327e63b797d985914669..19d0363daf46c3f79088ef4228fdcb480b5e2b44
result: clean
---

# batch-269 review 1

## Verdict

The batch builds both items. b1214's `shop work place`, the `capability:` field, the new `work backlog` column and the `work show` line meet items r122 to r126. b1211's skill meets its chore check. All runs passed at head, as they did at the base. There is nothing to fix now; two observations follow.

## Findings

### f1 Minor observation: a b1211 commit touches a path outside the chore's files
- item: b1211
- where: plugin/docs/index.md:124
The chore says "a commit of the task touches no other path" than its three files: the new skill's `SKILL.md`, brainstorming's `SKILL.md` and `plugin/CHANGELOG.md`. Commit 6e64641d7 also adds a `shopfloor:breaking-down-an-epic` row to the skills table in `plugin/docs/index.md`. I searched `tests/scripts/test_docs*.py` for anything that forces a skill into that table and found nothing, so the row is the implementer's own addition. The row does help users and changes no behaviour, so this does not hold the merge. Next time, name `plugin/docs/index.md` among the chore's files when a skill is added.

### f2 Minor observation: work place's refusals give no reason the model declares
- item: b1214
- where: plugin/scripts/backlog_place.py:386
The model declares `refused: capability that does not exist, item closed` for `backlog.place`. `place` raises `Refused("work place: ...", names=[...])` without `reason=`. The other tracking refusals pass the declared reason: `backlog_moves.py:66`, `backlog_retire_capability.py:56` and `batch_relay.py:111`. The message names the capability and the item, so r123 and r124 hold. But a reader of the envelope's reason, or `--json`, cannot tell the two refusals apart. To fix, pass `reason="capability that does not exist"` or `reason="item closed"`, or both when both hold.

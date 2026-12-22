---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-536/review-1
kind: review
batch: batch-536
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/586
head: 846047a6087c00825a086f5f5e490a3bb2c653e7
range: 1f6e80fc347965c38a0431d0d80b9a8cd1639e79..846047a6087c00825a086f5f5e490a3bb2c653e7
result: fix-now
---

# batch-536 review 1

## Verdict

The batch builds the requirement lines of i1833 and the chore of i1828. For i1838 it builds r44, r45, r47, r552 and r553, but r46 fails when the in-batch item's branch has a new commit on the same file, which is the usual state after a review finding. One finding to fix, two observations. Every check in the brief's runs passed.

## Findings

### f1 Important fix now: a change an in-batch item made alike is lost when its branch has a later fix in the same file
- item: i1838
- where: plugin/scripts/batch_parked.py:105
`_give_back` decides which paths the batch's branch held of an in-batch item by merging the tip of that item's branch into `before`, and keeping only the paths where the result equals `before`:

```
was, clashed = _with(there, batch.forked_from, before, task.branch)
held = paths - clashed - clashes - _differ(there, before, was, paths)
```

`take_off` runs before `_merge_all`, so the tip may hold commits the batch's branch has not merged yet. That is the usual case at a resubmit: a review finding was fixed on the item's branch while another item was parked. A path such a fix touches differs between `before` and `was`, so it is left out of `held` and nothing is given back.

Reproduction, traced through the code and not run:
1. i1 and i2 both make the same change A in `code.py`, i1 also changes line 1, and a submit merges both.
2. i2 commits a fix elsewhere in `code.py`, and i1 is parked.
3. At the next submit the revert of i1's merge takes A out, and `_give_back` skips `code.py`.
4. `_merge_all` merges i2's branch. The merge base is i2's earlier tip, which already holds A, so git reads A as removed on the batch's side and unchanged on i2's. The result holds the fix without A.

The in-batch item's kept change is then silently gone from the workspace, against reviews r46, and only a test that reaches it would show it. When both items added the same new file and the fix changes it, the merge is instead a modify/delete conflict, and the submit is refused although no kept change of the two items conflicts.

`test_a_change_an_in_batch_item_made_alike_is_kept` covers only a branch with no commit after its merge.

Fix: compare against what the batch's branch had merged of the item, not the branch's tip. For example, use the merge base of `before` and `task.branch` in both `_with` calls, and let `_merge_all` bring the later commits. Add a test where b2 commits a further change to the same file, and to the alike new file, after its merge and before `take_off`, followed by the merge of its branch.

### f2 Minor observation: a merge reverted by hand with git's own message is not seen as taken off
- item: i1838
- where: plugin/scripts/batch_parked.py:25
`REVERTS` matches only a line that ends in a full stop right after the sha:

```
REVERTS = re.compile(r"(?m)^This reverts commit ([0-9a-f]{40})\.$")
```

For a merge, `git revert -m 1` writes `This reverts commit <sha>, reversing` and then `changes made to <parent>.`, which does not match. i1838's notes say batch-535 was put right by exactly that command. `merges` would list such a merge as still held, and the next submit would revert it again. That is usually an empty commit, but it can be a conflict, and so a false `conflicting kept change` refusal, when the same lines have changed since. Accepting `[.,]` after the sha would cover both forms.

### f3 Minor observation: the change is over the size limit
- item: -
- where: -
The range changes 43 files, +1551 -160, which is 1711 lines against the limit of 1500. i1838 makes the most of it (`batch_parked.py`, `batches_handlers_parked_merge.py`, `test_batch_parked_merge.py` and the generated batches and reviews files), then i1833 (the measurement lines, their two scenario modules and the generated measurement files). i1828 is small.

---
id: review/missingmass.io/shopsystem/interfaces/batch-7/review-1
kind: review
batch: batch-7
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/585
head: 89c90366bf83a2d84f2d13744e2f599133b7c4cc
range: 7941956a1d0659dcd2b2e6892de291f3d4ab9be7..89c90366bf83a2d84f2d13744e2f599133b7c4cc
result: fix-now
---

# batch-7 review 1

## Verdict

The batch builds i14 and channels#r43 and #r44; channels#r45 is not met where a surface of the page left does not exist or cannot be read. One finding to fix.

## Findings

### f1 Important fix now: a step's operation no surface offers is not named when a surface of the page it leaves is missing or unreadable
- item: i12
- where: interfaces/scripts/flows_command.py:42
channels#r45 asks for the fault, naming the step and the operation, whenever no surface state that applies, of the surface of a place of the page the step leaves, offers the operation. It makes no exception for a page that also has a missing or unreadable surface. The code makes one: `_offers` returns `None` for the whole page as soon as one of its surfaces is unread, throwing away the surfaces it did read, and `_of_step` then skips the operation check:

```python
if step.leaves in pages and offers[step.leaves] is not None and step.operation not in offers[step.leaves]:
```

Read, not run: take a page with two places, one whose surface is kept and one whose surface does not exist, left by a step whose operation the kept surface does not offer. The check names the missing surface only. A surface that does not exist has no surface state, so r45 holds and the step and the operation should be named too. The person learns of the wrong operation only after mending the surface. That is the hiding i12 sets out to end: its title says "a fault beside the others", and its notes say "the other faults, of every flow, are still given".

Fix: have `_offers` always return the operations of the surfaces it could read, with the unread faults beside them, and drop the `None` case from `_of_step` and from the docstrings of `faults` and `_offers`. Add a test in tests/scripts/test_flow_file.py of a page with one kept and one missing surface and an operation neither offers, asserting both faults. If the suppression is wanted, for instance because an unreadable surface may well offer the operation, the line has to say so, under a new id; the code cannot decide it alone.

### f2 Minor observation: a page of a flow with no place, which no step leaves, now passes with no fault
- item: i12
- where: interfaces/scripts/flows_command.py:88
Before the change, a channel with a page that has no places was refused by `channels check flows` as not of the channel form. With `placed=False` it is accepted, which r45's scenario needs for the page a step leaves. It is accepted for every other page as well: read, not run, a done page with no `[[pages.places]]` gives "no fault" and exit 0, while `channels check` and the check of the standing rules still refuse the same file as malformed. No line of the batch says which it should be. A line could say that a page of a flow with no place is a fault.

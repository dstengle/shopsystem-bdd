---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-535/review-2
kind: review
batch: batch-535
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/583
head: 120c0e94ef03c12f552c7e5b3df95f01870b6ab6
range: 7394e6bea6329153e3ae06891a98612614bd79ff..120c0e94ef03c12f552c7e5b3df95f01870b6ab6
result: clean
---

# batch-535 review 2

## Verdict

The range takes i1820 and i1828 out of the batch cleanly. Requirement r332, its routing decision, its scenario handlers and its tests are back, the lines and code of a question on a review finding are gone, and no reference to the removed lines, modules or prompts is left in the code, tests, features or docs searched. i1821 and i1829 keep their changelog entries. The tests this range deletes tested only the parked items' behaviour, and every run in the brief passed. No finding to fix, one observation.

## Findings

### f3 Minor observation: the vocabulary still says a settler answers a question on a review finding
- item: -
- where: -
The risk checked was a term left describing behaviour that went with i1820. In `spec/vocabulary/agents.md` line 24, `settle` reads "A settler answers an open question on a task or a review finding". In `spec/vocabulary/execution.md` line 211, `open question` says that a question on the task or the review finding is given to a settler to settle. With r332 back in force, an open question on a correction parks the item at once and no settler is asked. Both entries read the same in the base checkout, so this range did not cause the mismatch and nothing behaves wrongly because of it. It ends if i1820 is built later from its kept branch; if i1820 is dropped, the two entries should name the task alone.

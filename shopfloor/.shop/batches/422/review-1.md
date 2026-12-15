---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-422/review-1
kind: review
batch: batch-422
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/442
head: 101cbcf7b806bb8325e7777b832ddb9f15ea7c3b
range: 51504fc2e6fe2610b968ac26d6fa3f3959034a60..101cbcf7b806bb8325e7777b832ddb9f15ea7c3b
result: clean
---

# batch-422 review 1

## Verdict

The batch builds all four items: i1516 (batches r463-r465), i1580 (pages r75, retiring r44), and the chores i1572 and i1589, each inside its chore files. Every run passed at `Head:` and the change is under the size limit. I found nothing to fix now. There are three observations.

## Findings

### f1 Minor observation: the r465 guard also takes a breaking scenario test whose file names a touched feature
- item: i1516
- where: shopfloor/plugin/scripts/batch_route_reads.py:28
`reading` sends a breaking test to r465, not r361, when the test's file names any touched file by its base name (`batch_reach.reads`). A capability's scenario test, such as `tests/scenarios/test_batches.py`, names its own feature file. So when a task touches `features/batches.feature` and one of that file's scenarios breaks, the route goes by r465 although r361 is the line that fits. The same base-name match in `_script_tests` also reaches every script test that names a common base name a change touches, such as `plan.md`, `README.md` or `__init__.py`. I checked that `_repairs` gives r361 and r465 the same thing (the count, the batch brief, the scenario and its failure, no file), so the repair itself is not wrong today. Only the line the run records is. A sharper test would leave the item's own feature and scenario test out of `reads`, or match the file's path relative to the test, not only its base name.

### f2 Minor observation: i1572 changes what the search page shows but adds no changelog entry
- item: i1572
- where: shopfloor/plugin/CHANGELOG.md:90
batch_changelog's docstring says that a task whose change a user would notice commits its own entry, and that a chore's commit may touch its task's entry beside the chore files. Commit 04806f69b touches only the three chore files. The gathered changelog has entries for i1516, i1580 and i1589, but none for the search marking a superseded or rejected design-decision, listing it after those in force, and no longer joining `news` with `new` or `evening` with `even`. The fix is to add a `plugin/changelog.d` entry for i1572's task.

### f3 Minor observation: the code map rows of the search modules no longer say what they do
- item: -
- where: -
The rows for `scripts/spec_page_search.py` and `scripts/spec_page_search_words.py` in `docs/reference/code-map.md` (lines 132-133) still say only that retired artifacts are marked, and still describe forms by spelling alone. They do not mention the superseded or rejected design-decision marked with its status (`WITHDRAWN`), or the words of `OWN` that are never joined to another word's forms. The chore's file list did not let the task edit the map. The rows should be updated between batches.

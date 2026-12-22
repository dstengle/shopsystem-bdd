---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-543/review-1
kind: review
batch: batch-543
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/594
head: 1dbe37be584f8a6af601a5072fecc4f8fc12f6aa
range: d146da81d8aea3b774ba8d627c503bb7cb779a45..1dbe37be584f8a6af601a5072fecc4f8fc12f6aa
result: clean
---

# batch-543 review 1

## Verdict

The batch builds both items: r51 to r54 hold in the code as read, the chore ships the licences file and names it, and every run passed at the head. Nothing to fix before the merge; one observation.

## Findings

### f1 Minor observation: a context check cut short by its first failure holds once that failure passes alone, its other tests never run
- item: i1847
- where: plugin/scripts/batch_watched.py:112
The risk: the first run of a context check may not have run every test of the check, and the run alone then decides the whole check. I read this from the code; I ran nothing.

`_run` takes the ids that the first run's summary names and runs only those again. `_broken` then takes the check as holding when that second run holds. Pytest stops before running any test when a file fails to collect (`ERROR <file>`, "Interrupted: 1 error during collection"), and stops early when the check's `tests` gives `-x` or `--maxfail`. In both cases the summary names only what broke first. If that passes alone, for example an import that failed by timing, the submit goes on although the check's remaining tests ran in neither run. The kept test run is also written `passed: true`.

Before this batch, any failure of the check refused the submit, so this gap is new for context checks. The batch's own tests already have it (`batch_rerun.tried_alone`), and no requirement line names the case.

Possible hardening: when the first run was interrupted or stopped early, run the whole check again instead of the named tests alone, or refuse as before.

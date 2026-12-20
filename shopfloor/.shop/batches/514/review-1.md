---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-514/review-1
kind: review
batch: batch-514
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/559
head: 563ea415cf4098e5dc66a9e1d5e4eee8ba151d5b
range: 9a8970434a3f90ffb174679a6e16cfbff65a9f93..563ea415cf4098e5dc66a9e1d5e4eee8ba151d5b
result: clean
---

# batch-514 review 1

## Verdict

The batch builds i1774's one line, upgrades#r87. The "requirement groups" step is now keyed 0.86.0 in `STEPS`, the window `migrate_withheld` kept is gone, and `pending` offers the step to a repository of 0.85.x on a plugin of 0.86.0 or later. That is the step the new r87 scenario's Then reads in the printed `pending upgrade step 0.86.0 "…"` line. The lines r80 and r81 still hold: no 0.85.x plugin offers or runs a step keyed 0.86.0, and no step is now keyed 0.85.0. Their scenarios were moved to match. The model values for 0.86.0 are the ones the item gives, the code map is updated for the deleted module, and all four runs passed, as they did at the base. The change is under the size limit. One minor observation, nothing to fix now.

## Findings

### f1 Minor observation: the counter-example check no longer requires the release it reads to name a step
- item: -
- where: tests/scenarios/migration_tools_handlers_counter.py:85
`step_not_printed` lost its sanity check `assert titles, "no upgrade step of release %s" % release`. The batch had to drop it: r81's Then names release 0.85.0, and no step is keyed 0.85.0 any more. In its place is a stronger check on the output: no `pending upgrade step <release> "` line is printed. That keeps r81's scenario checking what the query prints. The cost is that a scenario whose Given names a release with no step now passes the title check with nothing to compare. Nothing in the batch depends on that. It is noted so the dropped assertion is on record, not as a weakened test of behaviour.

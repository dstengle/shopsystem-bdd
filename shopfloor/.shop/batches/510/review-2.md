---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-510/review-2
kind: review
batch: batch-510
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/555
head: 622f3d704ff1c5b840da433826e1addfafd5b99b
range: 9fe5d7147e2cd5d7f27f2f5def2e297d168d3ce3..622f3d704ff1c5b840da433826e1addfafd5b99b
result: clean
---

# batch-510 review 2

## Verdict

The fix closes f1. `shop migrate status` and a session's start now offer every upgrade step again to a repository before `0.24.0`, or to one with no plugin version file, so upgrades#r10, #r11 and #r66 hold. The query still leaves the `0.85.0` step out for a repository of `0.24.0` or later that has a plugin version file, as upgrades#r81 says. `shop migrate upgrade` still withholds that step from a repository of any release, as upgrades#r80 says.

The shared helper `M.pending` no longer filters by what the code computes. For a query, it gives every step after the repository's release. For an upgrade, it drops only the step r80 names, with r80's own window written out in the test. The g81 scenario is still checked on its own, by `step_not_printed` in `tests/scenarios/migration_tools_handlers_counter.py:66`.

`withheld` no longer takes the unused `here` parameter. All four runs passed, as they did at the base. One new observation.

## Findings

### f2 Minor observation: the code map's row for migrate_withheld.py describes the file as it was before this batch
- item: i1773
- where: -
`docs/reference/code-map.md:475` still says the file covers "upgrades r78, r79". It also says `withheld` is used "so `migrate status` shows it not pending and `migrate upgrade` does not run it".

After this batch the file does more:
- it imports `plumbing.layout`;
- `held` and `unqueried` are new;
- the query and the upgrade now withhold the step under different conditions: the upgrade under r80, the query under r81, and never for the r10 and r11 cases.

CLAUDE.md says to read the code map when placing or reviewing a Python file. A reader who goes by this row will think a query withholds the step from every repository, which is the behaviour f1 fixed. The fix is to restate the row with i1773, upgrades r80 and r81, and `held` and `unqueried`. This does not hold the merge.

## Earlier findings
- f1: fixed

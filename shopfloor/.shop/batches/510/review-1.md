---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-510/review-1
kind: review
batch: batch-510
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/555
head: 9fe5d7147e2cd5d7f27f2f5def2e297d168d3ce3
range: 77f46719b35890331cb53f1e3479fbeb64ce7724..9fe5d7147e2cd5d7f27f2f5def2e297d168d3ce3
result: fix-now
---

# batch-510 review 1

## Verdict

The batch builds r80 and r81: `withheld` no longer reads the repository's release, so `migrate upgrade` keeps a grouped capability, and `migrate status` drops the 0.85.0 step for a repository of 0.24.0 or later on 0.85.x. There is one finding to fix. Dropping the repository-release condition also hides the step from `migrate status` for a repository before 0.24.0 or with no plugin version file. r10 and r11 still say such a query returns every upgrade step. Instead of changing a line, the batch narrowed the shared test helper those scenarios check against, so the conflict goes unseen.

## Findings

### f1 Important fix now: the query now breaks r10 and r11, and their test helper was narrowed to hide it
- item: i1773
- where: tests/scenarios/migration_tools_handlers.py:199
The risk: `migrate_upgrade.pending` serves both `status` (the query) and `upgrade`. Once `withheld` stopped reading `here`, the query withholds the step too. I checked what this does to the query for older repositories.

- The plugin's release is `0.85.1` (`plugin/.claude-plugin/plugin.json:4`).
- `UNRECORDED` is `"0.23.1"`.
- So on this plugin, `shop migrate status` no longer prints `0.85.0 "requirement groups"` for a repository whose `.shop/plugin-version` holds `0.23.1`, or which has none.

Two live lines the batch leaves in force say otherwise. r81 even keeps their cases out on purpose ("has a plugin version file", "not before `0.24.0`").

- upgrades#r10: "While the release of this repository is before `0.24.0`, when the person queries this repository, the upgrades service shall return the release of this repository and every upgrade step".
- upgrades#r11: with no plugin version file, the query "shall return every upgrade step".

Before this batch, `here` = 0.23.1 was below 0.84.0, so the step was offered and r10 and r11 held.

The g10 and g11 scenarios still pass only because of the edit to `M.pending`. Their Then `returns the upgrade step u1` goes through `printed` in `tests/scenarios/migration_tools_handlers_thens.py:226`, which takes `M.pending(step)` as the steps the query must print. This batch added `and not migrate_withheld.withheld(title, there, key)` to `M.pending`. That narrows what "every upgrade step" asserts: the scenario no longer asks for the 0.85.0 step. It is a test rewritten to assert less, chosen to match the code rather than the line.

Fix, on i1773's branch:
- Make the lines agree. Either retire r10 and r11 and replace them with lines that exclude the 0.85.0 step while the plugin's release is in [0.85.1, 0.86.0), or keep the query offering the step to those repositories, as r10 and r11 require.
- Then make the r10/r11 Thens check the full set the new lines name, not a set the code computes. Do not filter the shared `M.pending` helper.

Also note that `withheld` at `plugin/scripts/upgrades/migrate_withheld.py:19` still takes a `here` parameter it no longer reads.

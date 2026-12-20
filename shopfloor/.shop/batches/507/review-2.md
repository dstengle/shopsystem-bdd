---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-507/review-2
kind: review
batch: batch-507
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/552
head: 46b8482e22ad42b3228b1030c336e9d6216f7822
range: 2f20d26c9c8a765a7dc89132b94085dd0ada880c..46b8482e22ad42b3228b1030c336e9d6216f7822
result: clean
---

# batch-507 review 2

## Verdict

The fix does what f1 asked. `untagged` is gone, `plan` no longer writes the feature, and the note that tells the person to run `shop features generate` is kept. The test that asserted the hand edit was replaced by one that checks a rewritten capability's feature is absent from the planned texts and that the note is present. All four runs pass at `Head:`, as they did at the base, and the module's docstring now says a feature is not touched. Removing the feature write leaves nothing unused: `re` and `layout` are still used elsewhere in the module.

## Findings

None.

## Earlier findings
- f1: fixed

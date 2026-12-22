---
id: review/missingmass.io/shopsystem/interfaces/batch-8/review-2
kind: review
batch: batch-8
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/587
head: 25694962adfe75e776b40b3f64f75b893837a4d3
range: 352ec67d80af21b31e9b6b7b9fa190bb956b3c0b..25694962adfe75e776b40b3f64f75b893837a4d3
result: clean
---

# batch-8 review 2

## Verdict

The fix closes f1. Each frame inside a frame the checker cannot run in is now named by its path, whether the holder is not asked or gives no answer, and whatever element the inner frame is. Two parametrized tests cover the cases f1 gave, one level and two levels deep, and no test was removed or weakened. This was read in the code: `## Runs` holds no run of the Python tests, so whether the new ones pass was not seen here. There is one minor observation and nothing to fix before the merge.

## Findings

### f2 Minor observation: two frames with the same path are now given as one finding
- item: i15
- where: interfaces/scripts/axe_checker.py:87
`_not_run_in` keys the findings on the path alone. For an element axe-core does not ask, or an iframe in a frame that axe-core is not in, `SELECTOR` writes only the id, or else the `src` or `data`, so two different frames can have the same path.

Reproduction, from reading the code and not run:

```
<object type="text/html" data="/bad"></object>
<object type="text/html" data="/bad"></object>
```

Both have the path `object[data="/bad"]`. Before the fix this gave two findings with the same text; now it gives one. The path is still named, so r47 holds, but the person is not told that two frames were left unchecked. If this matters, make the selector unique among its siblings, for example with an `:nth-of-type`, and keep the paths given once.

## Earlier findings
- f1: fixed

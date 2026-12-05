---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-233/review-2
kind: review
batch: batch-233
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/255
head: 4118283b10d4126f5ca8422327722a6fd220bb3d
range: 054a3682dfc4ee6a9382d6bcc9a04f60cb9292e3..4118283b10d4126f5ca8422327722a6fd220bb3d
result: clean
---

# batch-233 review 2

## Verdict

Both earlier findings are fixed, and the fixes leave the tests as strong as they were. The size, ruff and features checks pass at `Head:` as they did at the base. One new point is an observation. The fix for f2 adds a code-map row for b1125, but b1125's chore file list does not yet include `docs/reference/code-map.md`.

## Findings

### f5 Minor observation: b1125's chore file list does not name the code map its fix changed
- item: b1125
- where: .shop/backlog/b1125.md:21
Commit 9a7dc27d2 adds the code-map row for `tests/scripts/test_troubleshooting_batch_start.py` in `docs/reference/code-map.md`, and that row is what f2 asked for. f2 also said b1125's file list had to grow to include that file, as b1110's does. The item's `Files:` still lists only `plugin/docs/troubleshooting.md` and `tests/scripts/test_troubleshooting_batch_start.py`, so the item's own record no longer matches the files its commits change. The row itself is correct and the checks pass, so this does not hold the merge. Fix: add `- docs/reference/code-map.md` to b1125's `Files:`.

## Earlier findings
- f1: fixed
- f2: fixed

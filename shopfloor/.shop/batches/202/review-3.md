---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-202/review-3
kind: review
batch: batch-202
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/223
head: 0818211fc82edcdf1f117540e6d85d3a2b9da379
range: 1df9bfec22699f3ab3071c7fbbbaa4ad722a0da1..0818211fc82edcdf1f117540e6d85d3a2b9da379
result: clean
---

# batch-202 review 3

## Verdict

f3 is fixed at the head, and the fix's own change is right. One observation: the rebuild that caused f3 can still write the default table. The new test is what would show it.

## Findings

### f4 Minor observation: a resubmit with no new commit on b677 writes the default reassign table again
- item: b677
- where: scripts/batch_merge.py:137
The risk I checked is the second half of f3's fix, that the next submit's rebuild does not write the default table again. I read the code and ran nothing.

- The cause is still there. My search of .shop/backlog/b677.md found no `### cli adapter` block, so `backlog_adapter_ops.lay` gives `product.reassign` the default table on each apply, and `batch_rebuild.taken` takes cli.toml from it.
- `batch_merge.merge` carries the branch's edit back (`_kept`) only when it makes a merge. It returns early when the branch was merged before:

```
    if not _merging(tree):
        if done.returncode == 0:
            return              # merged before: nothing to merge
```

- 0818211fc carried the edit this time because eef88c476 gave b677's branch a new commit. After a `fix now` on another item alone, `batch_review` would rebuild cli.toml to the default and merge nothing of b677, as happened before f3.

It does not hold the merge, since cli.toml at this head is right. The new test fails on the default table, and `batch_review` runs `tests_pass` after the rebuild and before the push. I did not check which tests that run collects. To prevent the case rather than have a test show it, the item can hold the table (`shop work line b677 --expose '<tables>'`), or the early return in `merge` can be kept from skipping `_kept`, which is another item's work.

## Earlier findings
- f3: fixed

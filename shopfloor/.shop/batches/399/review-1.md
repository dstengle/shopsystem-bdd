---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-399/review-1
kind: review
batch: batch-399
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/420
head: 5f2e15d60024e41cb35cca5fa20d1172dd7e5a31
range: b4a7e6ea3b84288316d15f2980b868f9198d166d..5f2e15d60024e41cb35cca5fa20d1172dd7e5a31
result: fix-now
---

# batch-399 review 1

## Verdict

The batch builds the five lines of i1573 in the default layout. One finding to fix: in a context whose layout file puts the shop folder outside the context folder, the front page gives no merge date and orders the merged batches by number. No test was removed or weakened. The generated files, the code map, the judgement decisions and the size raise nothing, and every check in the brief passed.

## Findings

### f1 Important fix now: no merge date, and the wrong order, where the shop folder is outside the context folder
- item: i1573
- where: shopfloor/plugin/scripts/spec_batch_merges.py:22
`merges` runs `git log ... --relative ... -- ":(glob)<batches>/*/plan.md"` in the context folder. Git's `--relative` leaves out every change outside the folder it runs in.

A layout file may put the shop folder outside the context folder:
- `plumbing/layout.py` accepts any relative path for `shop`.
- `Layout.relative` documents a shop folder shared above the context, `../x/plugin-version` (b1045).
- `tests/scripts/test_layout.py:129` writes `shop = "../x"`.

There the batches are at `../x/batches/<n>/plan.md`. The pathspec names them, but `--relative` drops them, so `merges` returns an empty mapping.

`last` then treats every merged batch as one whose merge is not committed yet. Each gets the date None and they are ordered by number alone. That breaks pages#r44, as no merge date is returned. It can also break pages#r44, r45 and r46 together, as the five batches with the highest numbers stand in for the five merged last.

I read this from the code and from what git documents of `--relative`; I did not run it.

Fix: leave out `--relative`, so git prints paths from the top of the repository, and look each plan up by that path. The prefix is already in `shop.history.commit()[1]`; normalise the `..` when joining it to `lay.relative(...)`. Add a case to `tests/scripts/test_spec_page_front.py` with `shop = "../x"` in the layout file that expects the dates and order of `F.RECENT`.

### f2 Minor observation: the merge date is the day the merge was recorded, not the day of the merge
- item: i1573
- where: shopfloor/plugin/scripts/spec_batch_merges.py:8
The vocabulary says a merge date is the day on which a batch was merged, and that a batch precedes another when it was merged before it. The code takes both from the commit that wrote `status: merged` in the plan.

That commit is made by `shop work batch merged` (`merged` in `plugin/scripts/batch_close.py`), which runs after the person has merged the pull request on the host. It refuses until the merge commit has been pulled, so it can run a day or more later.

Reproduction, from reading: merge a pull request on one day and run `shop work batch merged` the next. The front page says "merged on" the second day. Two batches recorded in the other order than they were merged also stand in the wrong order.

The item's note lets the date be read from the repository's history, and the two days are the same when the command follows the merge at once, so this does not hold the merge. A later item could have `work batch merged` keep the merge commit it already reads (`oid`) and take the date from that.

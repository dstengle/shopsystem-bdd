---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-209/review-2
kind: review
batch: batch-209
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/230
head: 05faf2bca2219c04b86b1834582a44e96cb54658
range: be83c46eed4c63a92d2f553f6fbd46ef8e285bd2..05faf2bca2219c04b86b1834582a44e96cb54658
result: clean
---

# batch-209 review 2

## Verdict

f1 is fixed. The fix's own change is right against r64, and this re-review finds nothing new to fix.

I read `migrate_upgrade.open_batch` with the helpers it now uses (`batch_plan.is_batch`, `batch_plan.number`, `shop_files.frontmatter`) to check these risks:

- **Crash on a plan's text:** bytes that are not UTF-8 are replaced, and the frontmatter reader raises nothing on malformed text. A `status:` that is a list, empty or absent is in no set of open statuses, so it is no bar.
- **Folder names:** one that is not a positive number without leading zeros is left out, as `.shop/batches/x/plan.md` now is.
- **Order and wording:** plans are still taken by number, and the messages are the same as before for each open status.
- **Tests:** the removed test pinned the refusal f1 asked to be taken out. Its `asleep` case is kept as a batch that is no bar. The new tests cover a malformed closed batch, one beside an open batch, a malformed open batch in each status, and a folder that is no number.
- **Text:** the code map row and the docstring no longer say a batch file that does not read is refused.

Every run in the brief passed at the head and at the base, and the change is within the size limit.

## Findings

None.

## Earlier findings
- f1: fixed

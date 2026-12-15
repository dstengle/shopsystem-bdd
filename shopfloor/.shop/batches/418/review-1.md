---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-418/review-1
kind: review
batch: batch-418
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/438
head: 7f216afafa63134b0e88e30e81b600ca7aa7c266
range: b3a299165397981091326629e08e2fe4ed6086bd..7f216afafa63134b0e88e30e81b600ca7aa7c266
result: clean
---

# batch-418 review 1

## Verdict

The batch builds both items. i1623's six lines (pages#r57 to pages#r62) are built by `spec_page_work.py`, reached through `shop work open --work` and `/?work`. Its scenarios check each line against the whole page, including that no batch merged before the last three is linked. i1595's chore is built: one shared stylesheet, the left menu and the search box at the top. Every caller of the changed `shell()` signature is updated, and no test is weakened: the moved style assertions now read `spec_page_style.CSS`. Every run passed. The change is within the size limit, and no rule or judgement decision is broken. Only observations follow.

## Findings

### f1 Minor observation: the menu's Work entry does not lead to the work page this batch adds
- item: i1595
- where: shopfloor/plugin/scripts/spec_page_shell.py:24
In `MENU`, the entry `Work` points at `/#in-flight`, the front page's in-flight section. In the same batch, i1623 adds the work page at `/?work` (`spec_page_work.ADDRESS`). So on every page, the entry named Work skips the page that shows the work. Each item was built on its own branch, so neither branch had both. Fix when convenient: point the entry at `spec_page_work.ADDRESS`, or at its literal value, so that `spec_page_shell` does not have to import `spec_page_work`. Also add `/?work` to `PATHS` in `tests/scripts/test_spec_page_look.py`, so the look test covers the new page too.

### f2 Minor observation: the work page copies the batch page's item table instead of sharing it
- item: i1623
- where: shopfloor/plugin/scripts/spec_page_work.py:48
Five parts of `spec_page_work` repeat `spec_page_batch` line for line:
- `row`;
- the lookup of the batch's items (`found` / `items`);
- the dict made for each item;
- the table header;
- the fallback `It holds no item.`

Compare `plugin/scripts/spec_page_batch.py` lines 51 to 82. If the batch page's item columns change, the work page will drift away from it unless someone changes both by hand. One possible fix: move the item resolution and the table into one function of `spec_page_batch` and call it from both pages.

### f3 Minor observation: the chore's commit writes a changelog fragment outside its listed files
- item: i1595
- where: -
The chore's list says a commit of the task touches no other path. Commit d9a12c634 also adds `plugin/changelog.d/batch-418-t2.md`, which is not on that list. The workflow seems to expect this fragment, since every task writes one, but the item's list does not name it. Either name `plugin/changelog.d` among a chore's files or let the check allow it.

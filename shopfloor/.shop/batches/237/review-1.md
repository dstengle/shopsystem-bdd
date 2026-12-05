---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-237/review-1
kind: review
batch: batch-237
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/259
head: a87698ad7e07efc98278d8230c6d2f4fc3ab4d6e
range: 5632dd63a18f381ced0d7eadf714bbc4b8760b0e..a87698ad7e07efc98278d8230c6d2f4fc3ab4d6e
result: clean
---

# batch-237 review 1

## Verdict

The batch builds all five lines of b1094 (items r84 to r88). I found nothing to fix now and record two observations.

- **r84:** `shop work link report` puts the report's issue URL in the item's `reports:` and commits it in one commit of the item. It also posts a marked comment on the issue that names the item.
- **r85:** `backlog_items.find` refuses an item that has no file before the issue is read, and the refusal names it: `there is no item b<n> in .shop/backlog/`.
- **r86:** `shop work show` prints `reports:`, and `--json` gives `reports` through `as_dict`.
- **r87 and r88:** `shop work unlink` posts an `unlinked` mark on the issue and takes the URL out of the item's `reports:`.

Retiring r12 for r86 follows requirements-retired-never-edited. The r12 scenario was taken out by `features generate`, and the `--check` run passed.

Other checks:
- The new concern `scripts/backlog_reports.py` and the new handler file `tests/scenarios/backlog_handlers_reports.py` each have a row in the code map.
- The reports are kept as GitHub issues through `request_gh`, the issue host port, as decision 0175 says, and no requirement line names GitHub.
- No test was removed or weakened.
- The change is within the size limit, and every run passed at `Head:`.
- The `## Runs` hold no pytest run, so this review did not see the new scenarios pass. I checked by reading that `tests/scenarios/vocab.py` picks the handler file up through its `*_handlers*.py` glob.

## Findings

### f1 Minor observation: whether a report names an item is read from any account's comment, not only the plugin's own
- item: b1094
- where: plugin/scripts/backlog_reports.py:367
`refers` reads the marks from `request_gh.view`, which returns every comment on the issue. A report's issue is public, so any user can post a comment containing `<!-- shop: unlinked item/... -->` or `<!-- shop: linked item/... -->` and change what `link` and `unlink` believe the report says. Possible results:
- `link` posts a second mark;
- `unlink` posts no `unlinked` mark and leaves the plugin's real `linked` comment as the last word that is its own.

I checked `request_gh.py`: it already has `authored(root, url, command)`, which keeps only the comments with `viewerDidAuthor`, the plugin's own posts. Reading the marks through it would close this. The scenario's Given comment already sets `viewerDidAuthor: True`, so the tests would still fit.

### f2 Minor observation: link posts the comment on the report before the item's commit
- item: b1094
- where: plugin/scripts/backlog_reports.py:385
`link` comments on the issue first and commits the item second, and `unlink` does the same in reverse. If the commit is refused after the comment went out, the report names the item but the item does not name the report. Running the command again repairs this, because each side is left alone when it already holds. I did not reproduce a refused commit; this comes from reading the order of the two steps.

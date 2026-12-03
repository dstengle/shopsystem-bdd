---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-197/review-2
kind: review
batch: batch-197
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/218
head: 9a513ff106a744b4387bc0c5c33e978a4cc5e30b
range: c9a380c630d47679d3f5c30da41c96b61aaa4535..9a513ff106a744b4387bc0c5c33e978a4cc5e30b
result: clean
---

# batch-197 review 2

## Verdict

Both fixes hold and neither introduces a fault. Three minor observations, nothing to fix before the merge. No test was removed or weakened, and every run passed at the head and at the base.

## Findings

### f6 Minor observation: a few relative link forms are still not seen
- item: b964
- where: scripts/upgrades/migrate_upgrade_modules_folder.py:28
From reading `LINK` (nothing run), these forms to the old folder match neither `LINK` nor `MENTION`, so the file is not returned and an index file holding only one is unchanged:

```
> [it]: ../model/cart.md
[it](<../my dir/../model/cart.md>)
<a href=../model/cart.md>
[it](../%6Dodel/cart.md)
```

`mentions()` also reads line by line, so a target on the line after `](` is missed there, while `index()` reads the whole text and sees it. Inline links, plain definitions and quoted `href` or `src` are covered. I searched the Tree's `spec/` for an inline link whose target ends in `model/` or `model` and found none. This is hardening for b965.

### f7 Minor observation: the step's plan text still says only the prose of the index file is written
- item: b964
- where: scripts/upgrades/migrate_upgrade.py:71
The step's description says "write the new path in the prose of spec/index.md". The step now also writes the frontmatter where the prose holds no mention to write. The code map and the step's docstring were updated and this text was not. Fix: add the frontmatter case to the description.

### f8 Minor observation: b965's note says the index file edge is open
- item: -
- where: .shop/backlog/b965.md:16
The note says an index file that mentions the old folder only in its frontmatter, or without the trailing slash, is not changed by the step. It is changed now. The title's "sees relative links" is also mostly built here. What is left of b965 is paths joined in code, the emptied nested folder and the link forms above.

## Earlier findings
- f1: fixed
- f2: fixed

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-401/review-1
kind: review
batch: batch-401
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/422
head: 1a0cd8f2c1c79d1f43ab7f35f68c24a075947a79
range: 464940d82035f386d8b86a7e98fcbdd47054a461..1a0cd8f2c1c79d1f43ab7f35f68c24a075947a79
result: fix-now
---

# batch-401 review 1

## Verdict

Four of the item's five points are built: the epic's items stand once, the plural is batches, code scrolls in its own box, and the unused arguments are renamed. The rule that no id in a table is broken over two lines holds only for ids of up to 32 characters; one finding to fix.

## Findings

### f1 Important fix now: an id of over 32 characters in a table is still broken over two lines
- item: i1579
- where: plugin/scripts/spec_page_shell.py:18
The item's note (2) says: "In a table, an id and a status are never broken over two lines, at 1200 or 420 wide". `whole` leaves any id of over `WHOLE = 32` characters unwrapped, so it keeps the cell's `overflow-wrap:anywhere` and may break.

Read in the code, not seen in a browser:

- The `id:` row of the frontmatter table. `Writer.fields` shows it on every page whose file has frontmatter, and its value is the full id. `item/missingmass.io/shopsystem/shopsystem-bdd/i1579` is about 50 characters and gets no `whole` span. At 420 wide, beside its `th` column, it does not fit on one line and wraps.
- A link whose text is over 32 characters, such as `design-decision/requests-only-propose` (37). The `link` branch of `PIECE` does not match it, and its words are over the limit too. In a Markdown table it can break at 1200 wide as well, when a neighbouring column is wide.

The docstring's reason for the limit is that a narrow page could not hold a longer id. That no longer applies: this same change gives `table` `display:block;overflow-x:auto`, so a long id scrolls in the table's own box. The test `test_only_short_words_are_kept_whole` asserts the exception, and the changelog entry states it ("no id of up to 32 characters"), but the item allows none.

Fix: keep an id whole at any length, at least a link to an artifact and a word in the form of an id. If a limit is wanted for long words that are not ids, such as paths, apply it to those only. Change the test to assert that a full id and a long `design-decision/...` link are kept whole, and correct the changelog entry.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-421/review-1
kind: review
batch: batch-421
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/441
head: 6509d1a033d6a845742475314cae5e84ac19b751
range: 356bb7f3c437abb3d78338c66af5cf5458d2def6..6509d1a033d6a845742475314cae5e84ac19b751
result: fix-now
---

# batch-421 review 1

## Verdict

The batch builds items r147 to r149 and most of pages r72 to r74. All runs pass, as they did at the base. The size (+638 −29) is under the limit. The two new Python files each have a row in the code map. One finding to fix: two pages that link an item still put its long title beside the link in their HTML.

## Findings

### f1 Important fix now: the requirement page and the code page still show an item's long title beside its link
- item: i1621
- where: -
The batch moves the item links on the work, batch, epic, product feature, front, search and links-back pages to `Artifact.shown`. Two pages that link an item were left out, and neither file is in the change:

- `plugin/scripts/spec_page_why.py:30` (a requirement page's "Brought by"):

  ```
  brought = "Brought by %s %s" % (writer.link(item.name, item), html.escape(item.title))
  ```

- `plugin/scripts/spec_page_code.py:33`, where each item linked beside a passage of a Python file gets `html.escape(item.title)` as its tooltip.

Their JSON `links` entries carry the plain title, because `Writer.link` now adds `spec_page_header.titled`. But the HTML the person reads gives only the item's name and its long title. So for an item that has a plain title, a requirement page linking it holds the long title and not the plain title. That breaks pages r72 ("a page that holds the plain title of the item"). It also breaks the item's promise that the pages show the plain title "in place of its long title", and the CHANGELOG entry's claim that every page that links an item shows it.

`tests/scenarios/pages_handlers_plain.py` opens no requirement page and no code page, and it checks only the JSON, so it misses both.

Fix: use `item.shown` in both places. Add a requirement page, one whose requirement an item with a plain title brought, to the pages the r72 scenario opens, and check its HTML as well as its JSON.

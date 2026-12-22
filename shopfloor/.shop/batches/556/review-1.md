---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-556/review-1
kind: review
batch: batch-556
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/610
head: 88c82faf3aed6bc99b1f54115bed4eeb9c7298cc
range: 005acfa7e3e69ae45599f30511f4e370ec01ecec..88c82faf3aed6bc99b1f54115bed4eeb9c7298cc
result: clean
---

# batch-556 review 1

## Verdict

The batch builds both requirement lines, and nothing needs fixing before the merge. There are four minor observations.

## Findings

### f1 Minor observation: the refusal names a renumbered id, which may not be the one the item's file holds
- item: i1359
- where: plugin/scripts/backlog_moves.py:191
The risk checked was whether the requirement r246 names is one the person can find in the item. `check` runs the scratch copy on `renumbered`, whose ids are moved past those the capability already holds, while the item keeps its own ids. If a merged batch has taken the item's `items#r5`, the refusal and its `names` say `items#r6`, for example, and the item's file has no such line. The scenario's title is named beside it, so the line can still be found. The bar's own reasons are made from the same renumbered copy, so this follows what is there already. Possible hardening: keep the pairs `backlog_lines.renumber` returns and carry each id back to the item's own in the refusal.

### f2 Minor observation: no test holds the graph declaration condition of r246
- item: i1359
- where: plugin/scripts/backlog_scratch.py:62
The line leaves out a requirement that a graph declaration holds. The code does this by passing `taken` to `batch_laid.passing` and dropping its notes when `taken` is filled. I read this and it is right. However, neither `test_backlog_scratch.py` nor `items_handlers_scratch.py` readies an item with a `graph:` line whose scenario passes. If the `taken` argument were lost, such an item would be refused and none of the tests added here would fail. Possible hardening: one test that readies such an item and expects `ready`.

### f3 Minor observation: the questions of a waiting item can be folded away on the page of a batch of seven items
- item: i1846
- where: web/src/ArtifactLinks.tsx:132
The questions are drawn inside the item's card, and `Cards` draws only the first six cards of a kind (`UNFOLDED`) until its button is pressed. `batch_size` in `.shop/delivery.toml` is 7. If the seventh item of a batch waits on the person, the page says `Waits on the person: i<n>` but its questions stay behind `1 more`. The page Python drew showed every question at once. The data and `shop work open --json` still give them all, so pages r55 holds. Possible hardening: put the items that wait first, or leave them out of the fold.

### f4 Minor observation: an artifact named in a question is no longer a link on the page of a batch
- item: i1846
- where: web/src/ArtifactLinks.tsx:136
The removed `waiting` in `spec_page_batch.py` wrote each question through `writer.inline`, so a quote or an item named in it was a link. The app draws `question` as a plain string, and the `questions` of a connection carry no mentions. `spec_page_batch.tell` still notes those links, so `shop work open batch-<n> --json` can list a link the page does not show. The new test that compares the two sets of links opens only the first batch of `PAGES`, and does not compare links on a batch with a waiting item. No requirement line asks for a link there, and the item's own page is one step away. Possible hardening: give the mentions of each question in the data, as is done for the artifact's text.

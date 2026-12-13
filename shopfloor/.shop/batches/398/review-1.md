---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-398/review-1
kind: review
batch: batch-398
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/419
head: 8b6b6a19199ec5eec066b45538fe44c8760cb3e6
range: 2e204b135659f2c923d71980462fdb060f642b6a..8b6b6a19199ec5eec066b45538fe44c8760cb3e6
result: clean
---

# batch-398 review 1

## Verdict

The batch builds the lines of its three items, and no test is removed or weakened. There is nothing to fix before the merge. Two observations: an item renumbered twice still links a number that was only ever a draft, and `tools check` now fails on an older line of a file the batch touched.

## Findings

### f1 Important observation: an item renumbered twice still links its first new number, which is another requirement now
- item: i1577
- where: plugin/scripts/spec_pages.py:273
Risk checked: an item whose notes hold two notes of a renumbering. `candidates` leaves out only the numbers left of an arrow, at the place they stand. In such an item, the number right of the arrow in the first note is left of the arrow in the second, so it was a draft too.

I read this in the backlog and ran nothing. `i1557`, which i1577's own notes name as having the fault, holds both of these:

```
renumbered by work batch start: ... pages#r13 -> pages#r19 ...
renumbered by work batch start: pages#g19 -> pages#g26, pages#r19 -> pages#r26 ...
```

The `pages#r19` of the first note is still a candidate. The page of `i1557` therefore links `pages#r19` to to the requirement that has that number today, and that requirement's page still lists `i1557` under "Named by". `i1557` now holds r26 to r31. `i1399` (`batches#r352`) and `i1284` (`graphs#r60`, `graphs#r61`) have the same form.

This is not a `fix now`. The vocabulary entry of `old number` and i1577's notes say the number right of the arrow stays an artifact mention, and r42 exempts an item that holds such a mention. The code does what the lines say, but the reader is still led to an unrelated requirement.

Fix, as an item of its own: treat a number right of an arrow as old when a later note of the same item has it on the left. The definition of `old number` needs to say so too. No test covers two notes in one item.

### f2 Minor observation: tools check fails at the head on an unused argument the batch did not write
- item: i1574
- where: plugin/scripts/spec_page_server.py:34
`tools check --base` passed at the base and fails at the head, on one line of its output:

```
plugin/scripts/spec_page_server.py:56: unused variable 'args' (100% confidence)
```

The argument is that of `log_message(self, *args)`. The batch's only hunk in this file is the call of `spec_page_search.missing`, so line 56 is older. It is reported now because the check reads only changed files, and i1574 changed this one. Ruff, the size rule, the layout rule and the import contracts all pass.

It changes no behaviour and goes against no line, so it does not hold the merge. It will fail the same check for every later batch that touches the file. Fix: name the argument `*_args`, which vulture does not report. `plugin/scripts/request_forward.py` line 98 has the same form.

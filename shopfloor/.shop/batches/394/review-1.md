---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-394/review-1
kind: review
batch: batch-394
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/415
head: e5e45fcd0577e0d9ed94c0fc3ddbf352800d7653
range: b93a97533d3ba517aaa339ed176c9fdc23712733..e5e45fcd0577e0d9ed94c0fc3ddbf352800d7653
result: clean
---

# batch-394 review 1

## Verdict

The batch builds all six lines of i1557 (pages r26 to r31). No finding needs a fix before the merge; one observation is recorded.

The checks in the brief's `## Runs` all passed at the head and at the base. The size is within the limit. No test was removed. `kitchen#r1` now opens the retired requirement instead of its capability, as the item's notes ask, and `kitchen#r9` keeps the old case, where the words are lost.

## Findings

### f1 Minor observation: a link to a replaced requirement whose words are lost opens the plain capability page
- item: i1557
- where: shopfloor/plugin/scripts/spec_page_requirement.py:21
The risk I checked was whether r29's link still leads to the replaced requirement when its words are found neither in an item nor in git.

- **What happens:** `Shop.find` then gives the capability. `others` calls `writer.link(name, to)`, and `Writer.link` in `spec_page_html.py` makes the address from `artifact.name`. The link reads `kitchen#r1` but its address is `/kitchen`.
- **Why it matters:** `below` says "kitchen#r1 is retired. In its place: ..." only when the page is opened by the requirement's own name, `/kitchen%23r1`. Someone who follows "It replaced kitchen#r1" lands on the capability page without that sentence. It appears only when the name is typed in the address or given to `shop work open`.
- **How to reproduce:** I read this in the code and did not run it. In the shop of `pages_testing` with no git repository, open `kitchen#r2` and read the address of the link after "It replaced".
- **Why it does not hold the merge:** the line is met for every requirement whose words are found, and no line says what the link opens when they are lost.
- **Possible fix:** address the link by the requirement's name when the artifact it identifies is the capability that retires it.

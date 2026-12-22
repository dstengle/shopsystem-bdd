---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-545/review-1
kind: review
batch: batch-545
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/597
head: cbefb37f79fdab6139594ffd528514caec39267f
range: 9ec743e0671cb3cf64514667ee482779a608dd15..cbefb37f79fdab6139594ffd528514caec39267f
result: clean
---

# batch-545 review 1

## Verdict

The batch builds i1852: prioritized chips are coloured by what their status means with the word kept, the other two columns keep their chips, and Being built comes first where the columns stack. Nothing to fix before the merge; one observation. I read the built bundle and it holds the change. The chore's own check (`tests/web`) is not among the brief's runs, so I saw no result of it.

## Findings

### f1 Minor observation: on a narrow screen the keyboard and reading order no longer follow what is seen
- item: i1852
- where: shopfloor/web/src/WorkColumns.tsx:26
Being built is moved first by the CSS `order` property alone (`{ xs: -1, lg: 0 }`), while the document keeps Prioritized work first. Below 1200 pixels, which includes a zoomed desktop window as well as a phone, a person using Tab or a screen reader goes through every prioritized item and Up next before reaching the column shown at the top, so focus starts partway down the page and later jumps back up. I read this in the code and did not run it in a browser. Decision 0234 speaks of what the page shows, and that is met; the item's notes also say the order of the links is kept on purpose, because `tests/web/test_work_page_app.py` holds it to that of the data. A later fix could render the columns in the stacked order under that width, with that test adjusted to match.

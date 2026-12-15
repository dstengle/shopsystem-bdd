---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-420/review-1
kind: review
batch: batch-420
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/440
head: 9a59902e5ab5b071cc297366377b0ca55595a914
range: b3fc1acb7a3c0045c583034f9b5773d40bf59e2c..9a59902e5ab5b071cc297366377b0ca55595a914
result: clean
---

# batch-420 review 1

## Verdict

The batch builds all six of i1626's lines, pages r66-r71. `spec_page_feature.placed` returns these:

- the product feature, with how many items it has and how many of them are delivered (r66);
- each job it serves with the statement the product file holds for that job (r67);
- its query names (r68) and its use case names (r71);
- each item placed under it as a link, with its title and its status (r69);
- a refusal naming a product feature the product does not hold, through `product_show_feature.show` (r70).

There is a scenario handler for each line. `features generate --check`, `tools check` and `tools size` pass at `Head:` and at the base. I found nothing to fix now; two observations follow.

## Findings

### f1 Minor observation: the items are grouped under headings that no line names, including a "Refused or withdrawn" heading the item does not ask for
- item: i1626
- where: plugin/scripts/spec_page_feature.py:22
The HTML page now sorts each item under one of four headings from `GROUPS`: Delivered, In a batch, Not started, and Refused or withdrawn. The item's title asks for "delivered, in a batch and not started". No line, r69 included, names any grouping, and nothing asks for a fourth heading. The grouping is only HTML layout: the `--json` content still returns the item list unchanged, so no outcome a line checks is affected. Two consequences follow:
- The order of the headings is checked only by `tests/scripts/test_spec_page_feature.py`, never by a scenario.
- Any status other than the four named ones (for example `ready` or `needs-input`) falls under "Not started" without notice.

If the grouping is meant to be kept, write a line for it so a scenario checks it.

### f2 Minor observation: the module docstring lists three groups and the code has four
- item: -
- where: plugin/scripts/spec_page_feature.py:5
The docstring says the items are shown "under the delivered, those in a batch and those not started (`GROUPS`)". `GROUPS` also holds "Refused or withdrawn", and the code-map row lists all four. Fix: name the fourth group in the docstring.

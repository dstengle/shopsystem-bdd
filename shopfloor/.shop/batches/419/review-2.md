---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-419/review-2
kind: review
batch: batch-419
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/439
head: 2be2afeffde157e65f7bb5a0568026bf2ceafa97
range: 20b0bce3f1011a59c7547b694b94af0371a3118f..2be2afeffde157e65f7bb5a0568026bf2ceafa97
result: clean
---

# batch-419 review 2

## Verdict

The fix answers f1. The Up next now links each product feature to `/?feature=<id>`. The server and `work open --feature` serve that page, with the feature's items and how many are delivered. A product feature the product does not hold gets a 404. A test opens each link the Up next gives and checks the page it returns. I found nothing to fix; there is one observation.

## Findings

### f4 Minor observation: the feature page recounts its items instead of using `spec show feature`
- item: i1624
- where: shopfloor/plugin/scripts/spec_page_feature.py:47
`placed` calls `product_show_feature.show` only to get its refusal. It then rebuilds the item list itself from `artifacts(shop, "item", shop.layout.backlog)` and each item's `fields.get("feature")`. `show` builds it from `backlog_items.items(root)` and `i.feature`. The page's docstring says the page gives "what `spec show feature` gives". That holds only while the two readers find the same items in the backlog and read `feature:` the same way.

I named the risk that the page and `spec show feature` could give different counts, and checked `product_show_feature.py:12-20`. Today both keep items whose feature matches and count those `delivered`. The test checks the page against the fixture, not against `show`'s output.

Suggested hardening: take the counts from `show(...)` and use `artifacts` only to draw the links. Alternatively, add a test that compares the page with `show`'s output.

## Earlier findings
- f1: fixed

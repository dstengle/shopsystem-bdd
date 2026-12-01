---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-199/d3
kind: defect
batch: batch-199
item: b930
date: 2026-12-01
---

# batch-199 d3

spec check refuses a side file with frontmatter as a file of a numbered form whose folder it is in: .shop/quotes/README.md, .shop/directives/x.md, .shop/backlog/b1-notes.md, .shop/batches/1/review-notes.md and .shop/batches/x/plan.md, each with the frontmatter 'title: How', are named with no kind:, no id: and each missing field; 0.47.0 named none of them.

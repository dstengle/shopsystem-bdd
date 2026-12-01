---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-201/d1
kind: defect
batch: batch-201
item: b678
date: 2026-12-01
---

# batch-201 d1

Since toml_edit writes inf, work settings set accepts a model price of inf and commits it, against batches#r86: shop work settings set prices.x '{ input = inf, output = 1.0, cache_read = 1.0 }' writes [prices] x with input = inf in .shop/delivery.toml. Before, the read-back of Infinity refused it. nan is refused.

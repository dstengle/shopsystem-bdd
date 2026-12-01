---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-110/d1
kind: defect
batch: batch-110
item: b673
date: 2026-12-01
---

# batch-110 d1

A product detail holding inf or nan is not kept: with v = inf in .shop/product/product.toml, spec actor "the reader" rewrites it as v = Infinity (plumbing/toml_edit.literal writes floats through json.dumps), and every later product command refuses the file (Invalid value). A detail whose text holds a character outside the Basic Multilingual Plane is written as a surrogate pair (\ud83d\ude00), refused likewise.

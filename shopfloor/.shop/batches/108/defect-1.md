---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-108/d1
kind: defect
batch: batch-108
item: b602
date: 2026-12-01
---

# batch-108 d1

A purpose or a job statement holding a character outside the Basic Multilingual Plane makes the product file unreadable: spec product example.org/notes --purpose "Keep notes 😀." is kept as \ud83d\ude00, and the next spec actor is refused: Escaped character is not a Unicode scalar value (plumbing/toml_edit.literal, json.dumps).

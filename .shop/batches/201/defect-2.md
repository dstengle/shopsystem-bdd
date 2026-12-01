---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-201/d2
kind: defect
batch: batch-201
item: b621
date: 2026-12-01
---

# batch-201 d2

spec check of an adapter spec ends in IndexError on a held contract out of the contract form, against checking#r182: a contract.toml with relations = ["carries"] in an objects table and the term 'carries (verb, state): Frame: <from> carries <to>.' passes contract_form.problems, and adapter_provider._frame splits the relation on its arrow (outcome: broken).

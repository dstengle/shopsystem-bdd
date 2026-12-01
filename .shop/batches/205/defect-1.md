---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-205/d1
kind: defect
batch: batch-205
item: b842
date: 2026-12-01
---

# batch-205 d1

Since b842 a job a bounded context holds but the product does not declare (a product file kept before b809, or merged by hand) cannot be unassigned, and one whose id is out of the job id form cannot be cleared by any command. Reproduce: under a declared bounded context of .shop/product/product.toml write jobs = ["Take_Repair"] with no such job; spec unassign Take_Repair --from <context> is refused as a job outside the product (before b842 it took the job out), spec drop context <context> is refused telling the person to unassign it first, spec drop job and spec reassign are refused as outside the product, and spec job Take_Repair as out of the job id form.

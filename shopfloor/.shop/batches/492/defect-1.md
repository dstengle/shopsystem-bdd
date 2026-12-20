---
id: defect/missingmass.io/shopsystem/shopsystem-bdd/batch-492/d1
kind: defect
batch: batch-492
item: i1745
date: 2026-12-20
---

# batch-492 d1

spec slots lists the refusal reason slot as optional, but spec compose refuses a form without it ('the form slot refusal reason holds nothing'), so a refusal with no reason, the shape of nearly every refusal line in the spec ('shall refuse the request and name the epic'), cannot be written as a form. Reproduce: shop spec compose with condition thing epic, condition attribute status, condition value closed, trigger actor the person, trigger verb close, trigger object epic, response service the epics service, refusal object epic.

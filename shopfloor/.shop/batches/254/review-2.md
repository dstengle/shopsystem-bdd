---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-254/review-2
kind: review
batch: batch-254
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/276
head: 49776e4677925fde76412b24ebea8063adc6494c
range: 7d4f2a319d03d72999366608966754c75b0acd0f..49776e4677925fde76412b24ebea8063adc6494c
result: clean
---

# batch-254 review 2

## Verdict

Both fixes are correct. f1 removes the unused `import re`, and `tools check` now passes at Head. f2 builds r111 within the line's scope: a peer or product item that is not fully rated ranks just ahead of the state's best rated own item, and a rated item of any provenance ranks by its score. No new findings.

## Findings

None.

## Earlier findings
- f1: fixed
- f2: fixed

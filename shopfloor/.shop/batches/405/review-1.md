---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-405/review-1
kind: review
batch: batch-405
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/426
head: 82ba2b1727ae62a302d376e7e0d54e9dc507b497
range: 5ee9e49ce88096d25a09344565014ca8e4676175..82ba2b1727ae62a302d376e7e0d54e9dc507b497
result: clean
---

# batch-405 review 1

## Verdict

The batch builds i1594. `texts()` now skips files under a `__pycache__` folder and nothing else, as the item's note asks. No assertion is loosened, the only file changed is the one the chore names, and every check in the brief's runs passed. The brief gives no run of the chore's own check, so that result was not seen here. Nothing to fix.

## Findings

None.

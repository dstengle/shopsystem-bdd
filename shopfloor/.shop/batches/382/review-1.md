---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-382/review-1
kind: review
batch: batch-382
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/403
head: 24afadf5617655c4e51f0027c2275a2fb34ff728
range: 1d775e0e56fd194892c40b1242a3cbb54c2783f7..24afadf5617655c4e51f0027c2275a2fb34ff728
result: clean
---

# batch-382 review 1

## Verdict

The change builds i1535. A brave solve sets the domain heuristic to prefer the shown atoms and to try them true, and both settings are put back in a `finally` once the solve handle is closed. The normal solve for a pair's witness on the same control therefore runs under the original heuristic. The brave enumeration still runs to exhaustion, or to the limit, so the finding atoms of a finished solve are the same. Only `plugin/scripts/spec_solve.py` is touched, as the chore allows, with no test changed and the size within its limit. Every check in the brief's runs passed. The chore's own check is not among those runs, so this review read the code for it and did not see it pass.

## Findings

None.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-549/review-2
kind: review
batch: batch-549
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/601
head: 39866b4596c76fe1488da6dac3adb7ab92230816
range: 55cb287464f1e4d89771bf66ab6c40fafe4a041c..39866b4596c76fe1488da6dac3adb7ab92230816
result: clean
---

# batch-549 review 2

## Verdict

The fix closes f1: `table_path` now takes a list's first element before it tests whether anything is left. An array-of-tables header, in a contract or in the name asked for, therefore ends the loop instead of crashing. The new tests cover each case the finding asked for, none was removed or weakened, and no run got worse than at the base. One observation, which does not hold the merge.

## Findings

### f4 Minor observation: a table held only under a later element of an array of tables is refused
- item: i1866
- where: -
In `table` of `shopfloor/plugin/scripts/spec_reading.py`, the inner function `opens` follows a list through its first element only (`found = found[0] if isinstance(found, list) and found else found`). A subtable that only a later element holds is not found there, so its header does not open a part. The risk I checked was whether contracts with arrays of tables, now read without a crash, are read rightly. This comes from reading the code; I ran nothing. With this contract:

```
[[notes]]
title = "one"

[[notes]]
title = "two"

[notes.extra]
x = 1
```

`table(contract, "notes.extra")` looks for `extra` in the first `notes`, finds none, and returns `None`. The command then refuses a table the contract holds, against r16. Reading `notes` still gives all of the text.

No contract under `spec/adapters/` has a line that starts with `[[`, so nothing meets this today. The fix's own change did not bring it in. Fix, if wanted: have `opens` look for the key in every element of a list, not only the first.

## Earlier findings
- f1: fixed

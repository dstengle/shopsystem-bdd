---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-459/review-2
kind: review
batch: batch-459
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/497
head: 550ab5ae0f459139db2ab5589f5b4afede5f9381
range: a54791b0e49356c62c3a85edd4d1fdaa8fddfa43..550ab5ae0f459139db2ab5589f5b4afede5f9381
result: clean
---

# batch-459 review 2

## Verdict

f1 is fixed. `declare_slice` now writes `unmarked` every time a slice is declared, which is what product#r122 asks. The docstring, the `commands.md` entry and the code-map row of `product_slice.py` now say this too. A new test declares a marked slice again and checks that it comes back `unmarked`. All the runs passed at `Head:`, as they did at the base. The one new finding is an observation and does not hold the merge.

## Findings

### f7 Minor observation: the new test file has no code-map row
- item: i1687
- where: tests/scripts/test_product_slice.py:1
The fix adds `tests/scripts/test_product_slice.py`, but `docs/reference/code-map.md` has no row for it. `CLAUDE.md` says the code map covers each Python file of `shopfloor/tests/`, and that a new concern gets a new file and a row. I checked how strictly this is followed. The map does list many `tests/scripts/test_*.py` files (around its lines 735–756). It lists none of the other `tests/scripts/test_product_*.py` files (`test_product_map.py`, `test_product_store.py`, `test_product_drop.py` and others), so the practice for test files is mixed. A fix that is cheap: add a row saying the file tests `declare_slice` against product r122, both on a first declaration and on declaring a marked slice again.

## Earlier findings
- f1: fixed

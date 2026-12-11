---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-357/review-1
kind: review
batch: batch-357
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/378
head: a8b3602859620359b3d512953c931f7054154f88
range: 41ef0700bc215272d80fc0b119ce710ef07af456..a8b3602859620359b3d512953c931f7054154f88
result: clean
---

# batch-357 review 1

## Verdict

The batch does what b205 asks. Both weak assertions now pin what they are meant to check. The changes stay inside the item's two chore files, and every run passed at `Head:`. No findings.

- `tests/scripts/test_work_items.py:80-81`: the inner test used to check `'tree' in spec_read.__file__`. Now it checks that `os.path.dirname(spec_read.__file__)` equals the tree's own `scripts/` folder, which it finds with `tree.glob('*/spec_read.py')`. A pytest tmp path that happens to contain "tree" no longer makes it pass.
- `tests/scripts/test_model_spec_terms.py:56-58`: the test used to check `"write" in out`. Now it reads the rows of the `v_t13` block and requires a row whose term ends in `/write` and says `does not read at "agent"`. That message is written by `spec_frames.py:184-190`.
- No test was removed or loosened, no skip was added and no `.feature` file changed. Both files stay under 300 lines, and no Python file was added, moved or split. The change is 2 files, +5 -2.
- No judgement decision bears on a change confined to tests.

## Findings

None.

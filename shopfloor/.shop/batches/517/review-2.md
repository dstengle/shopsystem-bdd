---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-517/review-2
kind: review
batch: batch-517
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/561
head: 55ce46375ee121f516b03cf9bf75a55da62f7efa
range: 891d19d2f8f14f7f8a3efaf4a62a52600ac0fc96..55ce46375ee121f516b03cf9bf75a55da62f7efa
result: clean
---

# batch-517 review 2

## Verdict

Both earlier findings are fixed, and the fixes introduce nothing wrong; one stray formatting slip is noted and dropped.

## Findings

### f5 Minor drop: a space lost in an untouched test's parametrize line
- item: i1776
- where: tests/scripts/test_docs_lines.py:168
The fix for f1 also changed the decorator of `test_a_sketch_context_s_features_are_current`, which it had no reason to touch: the space after the comma is gone. The cases are the same, so nothing is weakened.

```python
@pytest.mark.parametrize("fixture",["docs-shop", "docs-labels"])
```

Fix, if the file is touched again: put the space back.

## Earlier findings
- f1: fixed
- f2: fixed

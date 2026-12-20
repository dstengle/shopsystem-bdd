---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-499/review-1
kind: review
batch: batch-499
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/544
head: 20ad68fc04e28f59f77a057bd06472b31cb97d76
range: c4598b3c4aeee739f939b8db1e55cb2bc486b094..20ad68fc04e28f59f77a057bd06472b31cb97d76
result: clean
---

# batch-499 review 1

## Verdict

The batch builds r34, r35, r37 and r38, and nothing in the change needs fixing before the merge. There are two observations: the change is just over the size limit, and the construct catalogue does not recognise the commonest form of `value-compare`.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1752
- where: -
The brief gives 26 files, +859 -144, which is 1003 changed lines against a limit of 1000. All of it is i1752, the batch's only item. The largest parts are the new `tests/scripts/test_spec_compose_compared.py` (257 lines), `plugin/scripts/spec_compose_compared.py` (152 lines) and `plugin/scripts/spec_compose_ordered.py` (76 lines). The comparison slot (r34, r38) and the order slot (r35, r37) are separate enough to have been two items.

### f2 Minor observation: the catalogue's test of value-compare misses a comparison within one attribute entry
- item: i1752
- where: shopfloor/tests/scenarios/composition_handlers.py:105
The risk I checked was whether g34's requirement uses `value-compare` as the construct catalogue tells it. `model_constructs.uses` reads an entry's `uses` pattern in place of its `funs` when it has one. The pattern for `value-compare` in `plugin/scripts/model_constructs_table.py` matches only a comparison over two entries of the attribute word:

```
r"%s_CmpT_%s" % (T, T)
```

"The size of an item is after the size of another item" composes to `t_size_<n>_CmpT`, with no second entry, so `uses` is false for it. The entry's own `funs` pattern does admit that form. The scenario handler gets round this by replacing the pattern with `C.COMPARED`. The script test `test_a_slot_uses_its_construct` compares an item only with an epic, which is the two-entry form.

The composed line itself is right, and the pattern was there before this batch, so this does not hold the merge. A later change could widen the catalogue's `uses` to both forms, if its example's check allows it, and drop the override in the handler.

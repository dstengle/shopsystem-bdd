---
id: review/missingmass.io/shopsystem/interfaces/batch-1/review-1
kind: review
batch: batch-1
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/572
head: dcf1090f2ae5496eb73cacd4c7d6c9e417386dda
range: 9e6724b081916915f8a1c6168f205bf76a9668d3..dcf1090f2ae5496eb73cacd4c7d6c9e417386dda
result: fix-now
---

# batch-1 review 1

## Verdict

The batch builds all ten lines of i1, and the work page passes with each planted fault found. There is one finding to fix: the check fails a surface for the operation a state `concerns`, which no line asks for. Four observations do not hold the merge. The brief's `## Runs` holds no run of the tests, so I read them but have no result for them.

## Findings

### f1 Minor fix now: an operation a state concerns is a fault no line asks for
- item: i1
- where: interfaces/scripts/surface_check.py:32
r4 makes a fault of an operation that a surface state `offers` and the domain model does not hold. This line also adds the operation a state `concerns`:

```python
named += [("operation", n, model.operations) for n in (*state.offers, *filter(None, [state.concerns]))]
```

Take a surface with its `filled` and `empty` states said, every offered operation held, and a `refused` state whose `concerns` names an operation the model does not hold. It has no fault under r2 to r8, yet the check exits 1. No line gives that failure, and r1 says the request completes. No test covers it either: the scenarios and `test_work_page.py` plant an absent operation only in `offers`.

A mistyped `concerns` for an offered operation that can be refused is still found without this code, by r7.

Fix: check `state.offers` alone here. If the fault is wanted, give it a requirement line of its own, with its scenario, before the code.

### f2 Minor observation: an attribute the model declares and the vocabulary does not name is reported as absent
- item: i1
- where: interfaces/scripts/shop_models.py:85
The attributes come from the `linearises` facts, which the shop program prints for vocabulary entries, not for the model's own `attributes:` lines. `_attributes` in `shopfloor/plugin/scripts/spec_vocabulary_terms.py` builds them from the entries, and `model_facts` in `model_domain_lines.py` prints no fact for a plain attribute. The name used is also the entry's word and its noun's kind key, not the model's `<object>.<attribute>`.

Reproduction, by reading: take the `**status**` entry out of the test world's `VOCABULARY` and leave `MODULE` as it is. `note.status` is still declared in the model, but it is no longer among the attributes read, so a surface that shows it fails with "the attribute `note.status` is not in the domain model". r3 makes a fault only of an attribute the model does not hold.

The vocabulary checks v_t18 to v_t22 do not report an attribute with no entry. Comparing the `attributes:` lines of shopfloor, messaging and evals with their vocabularies, I found none missing today, so no current surface is affected.

Fix: have the shop program print a fact for each declared attribute and read that. Until then, state the limit in the adapter's docstring.

### f3 Minor observation: the change is over the size limit
- item: i1
- where: -
The range changes 18 files, +1065 -0, against a limit of 1000 changed lines. i1 is the batch's only item and makes all of it. About 450 of the lines are tests and 136 are the generated feature.

### f4 Minor observation: the decisions index check fails, as it did at the base
- item: -
- where: -
`shop spec decisions --check` says `spec/decisions/index.md` is not what `shop spec decisions` writes. Its outcome is failed at the head and at the base, so the batch did not cause it. Running `shop spec decisions` in `interfaces/` should settle it.

### f5 Minor observation: a state said not to apply is still read for what it offers
- item: i1
- where: interfaces/scripts/surface_check.py:22
`_unsaid` collects the offered operations from every state, those with `applies = false` among them. A `filled` state said not to apply, with its reason, that still lists `offers = ["notes.remove"]` therefore requires a `refused` state for an operation the surface never offers. r7 as written does not exclude such a state, so this is not against the line. The form could refuse `shows` and `offers` on a state that does not apply, or a later line could say which reading is meant.

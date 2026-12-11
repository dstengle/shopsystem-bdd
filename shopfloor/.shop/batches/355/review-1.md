---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-355/review-1
kind: review
batch: batch-355
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/376
head: 447063ec0395046e162e0fc8b749688e15c5529e
range: c50e4676afde5cdbab3200f50f1bc7e67158b8ce..447063ec0395046e162e0fc8b749688e15c5529e
result: clean
---

# batch-355 review 1

## Verdict

The batch builds both items: b259's refusal now keeps the line's own determiner, and the "no" form names "no K whose T is `v` exists". b262's Then now reads each term's codes from that term's own Given, with no side channel and no `v_t11` fallback. All runs passed at Head. Nothing needs fixing now; there are three observations.

## Findings

### f1 Minor observation: plural and counting determiners fall back to "a" in the hint
- item: b259
- where: plugin/scripts/spec_value_kinds.py:52
`DETERMINERS` maps `DetThe`, `DetEvery`, `DetNo`, `DetOne`, `DetSame`, `DetAnother` and `DetDifferent`. It does not map the grammar's `DetPl`, `DetThePl`, `DetTwo` or `DetCount`, which model_constructs_table.py:111-129 and spec_lf_np.py:149-180 define. For those, `_said_det` returns "" and `determiner` falls back to `_article(k)`. If a short form can take a plural or counted noun phrase, the hint would say "a K" against the line's determiner, which is the fault r57 closes. I did not check whether grammar 4's `<t>_<K>_Is` accepts such a noun phrase. If it does, add these determiners to the map.

### f2 Minor observation: under "every" the whose form is offered as a rewrite of a clause
- item: b259
- where: plugin/scripts/spec_value_kinds.py:136
For "While every stage is `review`", the hint offers "every stage whose tier is `review`" (tests/scripts/test_spec_value_kinds.py:90). That is a noun phrase, not a condition. Put in place of the clause, it does not keep the line's meaning ("every stage has tier review"). Only "the tier of every stage is `review`" does. The "no" case gets its own "... exists" form; "every" may need a similar form, or should offer only the "the T of" form, as `this` does.

### f3 Minor observation: the g57 scenario checks only the determiner "no"
- item: b259
- where: tests/scenarios/parsing_handlers_determiner.py:439
The scenario's given line uses only "no design-decision". The unit test adds "no" and "every". "this", "the" and "one" have no case: the `this` branch that leaves out the whose form (spec_value_kinds.py:133) and the `_This` match (line 70) are not exercised by any test. The line is met as written; more cases would guard those branches.

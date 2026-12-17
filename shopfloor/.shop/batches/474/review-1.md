---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-474/review-1
kind: review
batch: batch-474
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/516
head: 793e996144fa64cf5adb63d4a7d64c75bbd81a46
range: 258ac621482e7537fa9e428e8223db7616493e26..793e996144fa64cf5adb63d4a7d64c75bbd81a46
result: clean
---

# batch-474 review 1

## Verdict

The batch builds items#r176 for i1713. The readiness bar now leaves `v_graph_unbound` out of its violations, and still names every other new violation by its rule and violation detail. r175 is retired, with g175 and r175 added to the capability's `retired:`. The batch's finish check (batch_violations, batches r505) is separate and still refuses an unbound node: it does not read readiness_bar's `SKIPPED_RULES`. batch_warm's earlier state is computed through the same `_violations`, so the two agree. There are no findings to fix; two minor observations follow.

## Findings

### f1 Minor observation: the scenario's cause Given asserts constants and records a value nothing reads
- item: i1713
- where: tests/scenarios/readiness_handlers_violated.py:49
`given_cause` checks that the step's value is `unbound graph node` and that `RULE` is not `v_graph_unbound`. Both are constants of the handler module, so the check can never fail. The handler then writes `_world(step)["cause"]`, which no Then reads. Only the unit test `tests/scripts/test_readiness_unbound.py` shows that a `v_graph_unbound` violation is left out. No scenario lays an item whose only new violation is `v_graph_unbound` and shows that it is readied. The line does not require one, since it only states the refusal for other causes, so this does not hold the merge.

### f2 Minor drop: `mine`'s docstring still names r175
- item: i1713
- where: tests/scenarios/readiness_handlers_violated.py:24
The docstring still says "the step is of items' scenario of r175", but the function now matches the `r176` tag. It should say r176.

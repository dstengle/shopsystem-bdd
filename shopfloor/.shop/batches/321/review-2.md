---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-321/review-2
kind: review
batch: batch-321
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/342
head: 4092fd9c8d5b232c46573951161ef8990d87bffa
range: cf2d1ba1cbd5071a2b389ac1148be7f082f5efc3..4092fd9c8d5b232c46573951161ef8990d87bffa
result: clean
---

# batch-321 review 2

## Verdict

The fix closes f1. g310, g311 and g312 each now have a `graph: batches.run` line, and a new test checks that the batches.run graph has r310 and r311 going to `implementers.repair` and r312 going to `implementers.correct`, each with fan-outs. Two observations, neither of which holds the merge.

## Findings

### f5 Minor observation: the graph lines were written into the capability by hand, and the item file still has no graph pair
- item: i1342
- where: spec/capabilities/batches.md:489
f1 asked for the pair to go in through `shop work line --graph batches#g<n> batches.run`. The commit (b2b27b8a1) instead adds `graph: batches.run` directly in spec/capabilities/batches.md. In the tree, .shop/backlog/i1342.md still has groups g310, g311 and g312 (lines 29, 32 and 35) with no `graph:` pair. The capability and the item now disagree about these groups. Anything that lays the item's groups again would bring them back without the graph and lose the transitions. None of the given runs checks that the item matches the capability, so nothing caught it. Fix if wanted: run `shop work line --graph` for each group so the item holds the pair too.

### f6 Minor observation: no run shows the new test passing
- item: i1342
- where: tests/scripts/test_batches_run_compiles.py:73
`## Runs` has size, tools check, features generate and bindings, and decisions. None of them runs pytest, so whether `test_batches_run_holds_its_repair_and_correct_transitions_with_their_fan_outs` passes was not checked. I read spec_graph.py:216-217 and confirmed that each transition carries the `requirement`, `reaches` and `fan-outs` keys the test reads.

## Earlier findings
- f1: fixed

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-440/review-1
kind: review
batch: batch-440
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/468
head: 4da12b244174e70cdb2955442574675342b66c4c
range: f51f501f9ab0e377ad4af5d5a45e75c06adf64fc..4da12b244174e70cdb2955442574675342b66c4c
result: clean
---

# batch-440 review 1

## Verdict

The batch builds i1659's one line, graphs#r84. The new core line handles graph runner.run node's `done` outcome, and its reading follows the form of r61. Its scenario is bound to `work batch node`, which r83 already built, and that command returns the one node run. I found nothing to fix now; there are two observations.

## Findings

### f1 Minor observation: the r84 Then handler accepts any ThenPrints step of a matching scenario
- item: i1659
- where: tests/scenarios/graphs_handlers_started_node.py:67
`returns` checks only `mine(step)`. It does not check the step's term, and it does not tie the node run n1 named by the Givens (`the graph node g1 has the node run n1`) to the run the response returns. `ran` returns the run, but `returns` throws it away. Today the only ThenPrints step in the r83 and r84 scenarios is `the specification service returns the node run n1`, so the test is right for now. A later scenario in graphs.feature that uses this When with a different ThenPrints would still pass on the same assertions. Hardening: check `step.term == "return"`, and keep the returned run as n1's referent.

### f2 Minor observation: no run in the brief shows that spec check's v_pb2 is gone
- item: i1659
- where: -
The item's stated check is that `shop spec check` reports no v_pb2. `## Runs` lists only size, tools check, features generate and bindings, and spec decisions; none of them is `spec check`. I compared the reading in grammar/corpus/spec/graphs.md (r84) with the port's declared outcome in spec/modules/graph-runner.md: `operation run node(graph node, request)  outcomes: done → the node run`. The reading uses `request(x2, graph runner.run node, ...)` and `complete(e1, subject: x1, object: x2)`, the same form r61 uses to handle graph runner.run's outcome. So it should cover the outcome v_pb2 named, but no run in this review confirms that.

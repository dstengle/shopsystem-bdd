---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-539/review-1
kind: review
batch: batch-539
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/591
head: 0a284d33e2a9df4e3a6de741e8079d050e47c37b
range: 34fffd079e9fa938052f910a35402e81d60e1adb..0a284d33e2a9df4e3a6de741e8079d050e47c37b
result: clean
---

# batch-539 review 1

## Verdict

The batch builds both items' lines; I found nothing to fix before the merge. There are two minor observations: the size, and a run ending the check never questions.

## Findings

### f1 Minor observation: the change is over the size limit
- item: i1843
- where: -
The brief's Size section gives +1381 -154, 1535 changed lines against a limit of 1500. i1843 makes most of it: the data module, the contract `spec/adapters/pages.toml`, the test shop, the handlers and the script test, plus its generated scenarios and corpus. The generated files (features, corpus, work structure page) are 535 of the added lines.

### f2 Minor observation: a run ending that names no declared reason, or one a routing decision takes, passes the check
- item: i1841
- where: shopfloor/plugin/scripts/model.lp:616
The risk checked was a run ending that no longer matches the model. `run_ending(B, R)` is read by two rules only: `ends_run`, which silences `v_graph_reason_unrouted`, and `v_graph_ending_unexplained`, which asks only for a why. Neither joins it to `op_reason(O, R)` or to `graph_routes`. So an ending with a why, for a reason the operation does not declare, passes in silence. So does one for a reason that a line added later routes, although the vocabulary defines a run ending as a reason "no routing decision taking it".

A mistyped reason is still caught, because the real reason is then unrouted. What is left is a stale entry in `spec/adapters/graph.toml`, and one that would hide the loss of the routing line if that line were later retired. No line of the batch asks for this check. A later rule could fail an ending whose reason is not declared by the operation or is routed in every graph that runs it.

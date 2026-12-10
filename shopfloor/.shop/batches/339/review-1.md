---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-339/review-1
kind: review
batch: batch-339
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/360
head: d554adf1f652a8d1e43d53554e9fb7cf69d7627b
range: 08a01236ef9609c561b3923cd55814ba1923d96b..d554adf1f652a8d1e43d53554e9fb7cf69d7627b
result: clean
---

# batch-339 review 1

## Verdict

The batch builds both items. i1413: `spec check` now holds `spec/adapters/graph.toml` to the model in both directions through v_graph_unbound (r201), v_graph_binding_no_operation (r202) and v_graph_binding_unrequested (r203). Each rule has a scenario and a handler, and the contract is checked in with the bindings and grants the harness used to write. i1414: the adapter spec retires r4 and r5 in favour of r20-r22, realises graph-runner r18-r23, drops the evaluator words and takes "program" out of adapter decisions 0002 and 0003. No test is removed or weakened. The code-map rows are updated, every run passed at Head, and the change is under the size limit. Nothing needs fixing now; there is one observation.

## Findings

### f1 Minor observation: a graph.toml out of its form turns into v_graph_unbound rows for every requested operation, never naming the bad line
- item: i1413
- where: plugin/scripts/model_graphs.py:642
`binding_facts` catches `Refused` from `langgraph_target.contract` and returns no facts:
```python
    try:
        nodes = langgraph_target.contract(root)["nodes"]
    except Refused:
        return []
```
With a malformed contract, `node_bound(O)` holds for no operation, so `spec check` lists every operation that batches.run's member lines request as unbound (v_graph_unbound). It never names the line that is out of form. Only `spec compile --target langgraph` reports that line. The batch's lines do not cover this case, but the message points away from the real fault.

Reproduction: put a stray `[nodes."batches.resume"]` with no `command` or `agent` into `spec/adapters/graph.toml` and run `shop spec check`. Every requested operation is reported under v_graph_unbound, and the malformed line is not named.

A possible hardening: report the contract's refusal reason as a fact (for example `adapter_problem`, as v_a1-v_a4 do for cli.toml) instead of dropping it.

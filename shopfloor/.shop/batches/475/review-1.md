---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-475/review-1
kind: review
batch: batch-475
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/517
head: 28ec92b222dad9c1a873a8ed57d2e8f2cba251dd
range: a7d4b58effe3d5099ff03de23fd0f2daed6de0cf..28ec92b222dad9c1a873a8ed57d2e8f2cba251dd
result: fix-now
---

# batch-475 review 1

## Verdict

The batch builds the three lines of i1711: `work converse` runs the shop agent on the message and its handoff (r1), returns its answer (r2), and fails with the conversation message named when the agent fails (r3). No test was removed or weakened, and every run passes as it did at the base. The size is within the limit. One finding must be fixed: the shop agent's node in the graph adapter contract is given unrestricted permissions, which goes against decision 0201.

## Findings

### f1 Important fix now: the shop agent's node is bound with bypassPermissions and no allowed tools, against decision 0201
- item: i1711
- where: shopfloor/spec/adapters/graph.toml:143
The new binding is:

```
[nodes."shop agent.answer"]
agent = "shop-agent"
permission_mode = "bypassPermissions"
role = "judge"
```

`shop_converse.PLUGINS` uses the same default when graph.toml binds nothing (shopfloor/plugin/scripts/shop_converse.py:20).

Decision 0201 (judgement tier, accepted) limits the tools of every agent node in spec/adapters/graph.toml:
- Every node holds `Bash(grep:*)`, `Bash(sed -n:*)` and `Bash(head:*)` beside Read, Glob and Grep.
- Only the nodes that build, repair, correct or look at a task also hold Edit, Write, `Bash(python3:*)` and `Bash(git:*)`.
- No node gets any other tool that writes, moves or deletes a file, or reaches the network.

Every other agent node in graph.toml follows it: each is `dontAsk` with an `allowed_tools` list (designers.design and shapers.shape included). This node instead grants every tool unchecked, network and arbitrary shell included. It is also the one node driven by text from outside the shop: the message comes in through messaging's shop agent port.

The graph.toml comment's reason, "as every session of the shop runs", is not a decision in force. No line of shop-conversations asks for unrestricted grants.

Fix, either:
- bind the node `dontAsk` with an `allowed_tools` list that 0201 permits (the lookups plus what the shop agent needs to run `shop work ...`, such as `Bash(python3:*)` and `Bash(git:*)`, with Edit and Write only if it must have them), and make `PLUGINS` match; or
- write a design-decision with `work decision` that supersedes 0201 for this node, giving its reason.

### f2 Minor observation: shop.converse's graph is a plain function call, not a run by the graph runner
- item: -
- where: shopfloor/plugin/scripts/shop_converse.py:55
The capability's Purpose says the conversation graph is the one "which the graph runner runs". `converse` simply calls the agent adapter in-process, and no compiled wiring for `graph shop.converse` is written. This matches how context_run.run and product.run are built today (the module docstring says so), and no line of r1-r3 names the graph runner, so it holds no merge. Once a later node is added, compiling the graph (decision 0193) should take its place.

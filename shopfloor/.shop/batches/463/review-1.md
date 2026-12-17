---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-463/review-1
kind: review
batch: batch-463
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/501
head: c495576c031366a218d0013fe0cfec4fb7dbd03c
range: cd1b04eb2242f4c26f778759dbe4c0bc0d234616..c495576c031366a218d0013fe0cfec4fb7dbd03c
result: fix-now
---

# batch-463 review 1

## Verdict

The batch builds the lines of i1688. Over the stand-in ports, `context_run` runs the transaction through answer, design, shape, batch open and run, the loop and delivery, with each refusal naming what the line says. `transactions_port` builds transactions r3-r8. One finding to fix: the default shapers adapter hands the request to an agent whose brief forbids what is asked, so a real run cannot get past shaping. Its observations are a batch loop that cannot deliver in practice, regenerated batches Givens that name the wrong actor, odd graph.toml bindings, an ordering edge between r5 and r6, and the size.

## Findings

### f1 Important fix now: the default shapers adapter dispatches item-shaper, whose brief forbids shaping a transaction's items
- item: i1688
- where: shopfloor/plugin/scripts/context_ports.py:72
`context_ports.shape` sends this prompt to the agent graph.toml binds to `shapers.shape`, which is `item-shaper`:

```
Shape and ready the items that serve the transaction %s ... End your reply with the line `items: <item>, ...`.
```

I read `plugin/agents/item-shaper.md`, and that agent cannot do what this prompt asks:
- Its brief is a wave's brief naming one refined item `b<n>`.
- It starts with `shop work shape b<n>` and refuses an item that is not `refined`.
- Its rules say "Touch your own item only ... Never edit another item".

At this point no item serving the transaction exists: the designer only writes a design-decision. So the agent has no item to shape, may not write one or set its `serves:`, and never ends its reply with an `items:` line. `dispatched` then always raises `shapers.shape failed`, and every real context run ends refused at r7.

The vocabulary says the shapers service "writes and readies ... the items that serve the transaction, each naming it", and the default adapter cannot do that. The scenarios pass only because they use stand-in ports. `test_context_ports` stubs the reply too, so nothing tests the real binding.

Fix: either bind `shapers.shape` to an agent whose brief lets it write and ready the items for a transaction, each with `serves: <transaction>` (as `transaction-designer` was added for design), or give item-shaper a brief section for this dispatch. Then test that the prompt and the agent's brief agree.

### f2 Important observation: a done batch run leaves its items undelivered, so the next batch opening is refused and the run never delivers
- item: i1688
- where: shopfloor/plugin/scripts/context_run.py:69
The risk was that the r10 loop could never reach r11 with the default adapters. I verified it:
- `batch_graph_run.driven` ends a batch run `done` at `awaiting-merge` (`stopped`, r354).
- An item becomes `delivered` only once the batch is merged.
- The loop then calls `context_ports.open_batch`, which is `batch_start.start`. That refuses with "one batch is open at a time" while the batch awaits its merge.

So after the first batch the run ends refused through r9, and never delivers unless a merge happens between two steps of the run.

This follows the lines as written: r10 says to open a batch whenever an item is not delivered. Under decision 0194 the fix belongs in the core lines: for example a node that waits for the merge, or a While on the batch's status. It should be raised as an item.

### f3 Minor observation: regenerated batches.feature Givens now say the context service runs the batch
- item: i1688
- where: shopfloor/features/batches.feature:1504
`features generate` rewrote six Givens of batches scenarios from "the person runs the batch b1" to "the context service runs the batch b1". This happened because context-runs r8 makes the context service a requester of batches.run. These scenarios (an abandoned batch, a failed build, a breaking scenario) are about the person's run, not a context run.

The batches handlers I read are keyed on the verb `run` (`@first("GivenDoes", "run")`), so they still bind. No pytest run is in `## Runs`, though, so the scenarios were not seen passing. The generator's choice of requester for a Given may need a rule.

### f4 Minor observation: transactions.answer and transactions.deliver are bound to the command `work batch run`
- item: i1688
- where: shopfloor/spec/adapters/graph.toml:49
The comment says these steps run in context_run's own process, around the batch runs. Binding them to `work batch run` names a command that never answers or delivers a transaction. That misleads anyone who reads the contract to find which command performs these operations. Nothing reads the binding for behaviour today.

### f5 Minor observation: a counter without a reason on a transaction that is not open is refused naming the status, not the reason
- item: -
- where: shopfloor/plugin/scripts/transactions_port.py:49
`answer` checks `_standing` (r6) before the missing reason (r5). r5 has no While, so on a non-open transaction both r5 and r6 apply, and only the transaction and status are named.

Reproduction: answer an `accepted` transaction with `countered` and no reason. The refusal names `transaction:` and `status:accepted`, not `reason`. No client sends this today.

### f6 Minor observation: the change is over the size limit
- item: -
- where: -
`## Size` gives 31 files, +1381 -26, over the 1000-line limit. All of it is i1688, the batch's only item, which its notes rate large. Most of it is the generated features and grammar corpus, the spec files, `context_ports.py`, `context_run.py` and the two scenario handler files.

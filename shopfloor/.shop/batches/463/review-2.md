---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-463/review-2
kind: review
batch: batch-463
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/501
head: b72da0abd038042b1a82592900480cb8300cf356
range: c495576c031366a218d0013fe0cfec4fb7dbd03c..b72da0abd038042b1a82592900480cb8300cf356
result: clean
---

# batch-463 review 2

## Verdict

The fix for f1 works. `shapers.shape` is now bound to a new `transaction-shaper` agent. Its brief has it write, refine, shape and ready the transaction's items. Every command it names exists with the options it uses: `work idea --note`, `work refine --note`, `work shape`, `work ready`, `work send-back --question`. The port then writes `serves:` on each item the agent names, and a test checks that the bound agent's brief agrees with the prompt. All runs passed. One hardening observation, nothing to fix now.

## Findings

### f7 Minor observation: the shaper's send-back covers only items that have not reached ready yet
- item: i1688
- where: shopfloor/plugin/agents/transaction-shaper.md:22
The brief says that when the agent cannot ready the items without the person, it sends back "each item you wrote" with `shop work send-back`. I read `backlog_moves.send_back`: it moves only a `refined` or `shaped` item, and its docstring says it refuses any other. So if some of the transaction's items already passed `shop work ready` before another one stuck, the agent cannot send the ready ones back. They are left ready, with no `serves:`, because the run ends refused before the port writes it. A related point: `context_ports.shape` writes and commits `serves:` one item at a time. If `backlog_items.find` refuses a later name, the earlier items have already been committed as serving the transaction. Either way the run ends refused naming the transaction, so nothing is built wrongly. The brief could say what to do with an item that is already ready.

## Earlier findings
- f1: fixed

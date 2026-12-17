---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-464/review-1
kind: review
batch: batch-464
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/502
head: 3cc172c7f65034ad9e19d30409e101e4da226b4f
range: 2bdb01a7bae0689112e0a18b231123f064af6a47..3cc172c7f65034ad9e19d30409e101e4da226b4f
result: fix-now
---

# batch-464 review 1

## Verdict

The batch builds context-runs r16 to r24 of i1692: the find node, the scatter, the read loop, redesign on a counter and the gather before shaping. One finding must be fixed: `tools check` passed at the base and fails at Head. There are also four observations.

## Findings

### f1 Important fix now: `tools check` fails at Head because vulture flags an unused variable in the changed test file
- item: i1692
- where: -
`python3 plugin/scripts/tools check --base 2bdb01a7b` gives `failed` at Head and gave `passed` at the base. Its output shows why:

```
== vulture ==
tests/scripts/test_context_ports.py:70: unused variable 'message' (100% confidence)
```

The check runs vulture only on changed Python files. The batch changed `tests/scripts/test_context_ports.py` (new test at lines 115-131, new `layout` import), so vulture now reads the whole file. Line 70 is outside the batch's hunks: `monkeypatch.setattr(backlog_items, "commit", lambda root, item, message: kept.append((item.name, item.serves)))`. A machine check the batch is gated on now fails. Fix: rename the lambda's unused parameter to `_message`, as commit 6f5a694bf did for the stand-in's unused arguments, so that `tools check` passes.

### f2 Minor observation: a `withdrawn` upstream transaction refuses the run, and no line asks for that
- item: i1692
- where: plugin/scripts/context_run.py:96
`_gathered` raises a refusal naming the upstream transaction when one is read `withdrawn`. No line of context-runs gives that response, and the item's notes say on purpose that it has no line ("only the asker withdraws"). This run never withdraws what it opened, so today no client reaches this branch. Without it the loop would read a withdrawn transaction forever, so the refusal is a reasonable guard. It is still observable behaviour that only the module docstring states. If an upstream can ever withdraw, it needs a line, like `product.run`'s line for `withdrawn`.

### f3 Minor observation: after a counter, the upstream transactions already opened stay live and are opened again
- item: i1692
- where: plugin/scripts/context_run.py:117
At the first upstream read `countered`, `_gathered` returns False. `_designed` then designs again, finds again and opens every needed transaction again through `_opened`. The other upstream transactions from the earlier round, possibly `accepted` with an upstream context run already building them, are neither withdrawn nor reused. Each counter therefore leaves duplicate transactions in the upstream contexts' mailboxes, and their deliveries are never gathered. A redesign that names the same countered use case again is countered again with no limit; decision 0186 leaves round caps to the execution context. I found this by reading `_designed` and `_gathered`. No line names what happens to the siblings of a countered transaction, so this is hardening for a later item (withdraw the earlier round, or keep its live transactions).

### f4 Minor observation: the poll interval is fixed at 60 seconds, while product.run's can be set
- item: i1692
- where: plugin/scripts/context_run.py:29
`POLL = 60` and `defaults` sleep `time.sleep(POLL)`. According to the code map, `product_run`'s `poll` reads `SHOPSYSTEM_TRANSACTION_POLL` and falls back to a minute. A context run waiting on upstream transactions cannot be tuned the same way, which matters for a person who runs the cascade end to end. No line asks for either behaviour. Reading the same setting would keep the two runs consistent.

### f5 Minor observation: the regenerated product scenarios now say the context service reads the transaction in their Givens
- item: -
- where: features/product.feature:958
`shop features generate` rewrote five product.run Givens from `the product service reads the state of the transaction t1` to `the context service reads the state of the transaction t1`. These scenarios are about the product service's own reads (product r125-r133). The change is generated (`features generate --check` passed) and the scenarios still bind. It is because context-runs r20-r22 now also respond with a read, and the generator picks the newest response. The Givens now name the wrong actor for product.run, which a reader of product.feature will find misleading.

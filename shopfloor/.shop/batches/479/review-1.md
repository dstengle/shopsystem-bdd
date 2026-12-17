---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-479/review-1
kind: review
batch: batch-479
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/522
head: 0cf82a6727bffeb29203d35c73ab8c6e4cd2d16c
range: 924d2410c7e34912b2d62dc974df6ac0728be854..0cf82a6727bffeb29203d35c73ab8c6e4cd2d16c
result: fix-now
---

# batch-479 review 1

## Verdict

The batch builds r42–r45, but the context run never reads the mode it now records. r46's condition `the transaction is delegated` is never checked, so an `involved` transaction is designed by the designers exactly as a delegated one is. One finding to fix.

## Findings

### f1 Important fix now: an involved transaction is designed by the system; r46's While on the mode is not built
- item: i1716
- where: plugin/scripts/context_run.py:4
r46 lets the context service design a transaction only while it is `accepted` and `delegated`. It retires r2, which designed every accepted transaction. The batch's own vocabulary defines `involved` as a transaction whose context run waits for the person for its technical design. The code doesn't do this.

`run` in `plugin/scripts/context_run.py` (around line 195) still calls `_designed(root, transaction, ports, said)` straight after the answer, for every transaction. Nothing in `run` or `_designed` reads `context_runs.mode`. The new docstring says the design happens "(r46, a delegated transaction's)", but that isn't true of the code.

So a transaction received `with the mode \`involved\`` (r43), or changed to `involved` by the person (r44), still has its design made by the designers port and kept as a design-decision. No live line asks for that behaviour. The mode the batch records changes nothing in the run.

The r46 scenario passes only because the design is unconditional, and no test shows that an involved transaction is not designed. The product side already gates this: `plugin/scripts/product_run.py` line 89 designs only `if entry.get("mode", DELEGATED) == DELEGATED`, and its docstring says "an `involved` one is not designed here, that call the person's".

Fix: gate the design step in `run` on `context_runs.mode(root, ident) == context_runs.DELEGATED`, as `product_run` does. Add a test that an involved transaction's run makes no designers request. What an involved run does in place of the design (waits for the person's design-decision) has no line yet. Write it as a line through the backlog (`shop work idea`) rather than leaving the delegated behaviour running for involved transactions.

### f2 Minor observation: the mode of a transaction the context never received can be set
- item: -
- where: plugin/scripts/product_mark_cli.py:33
`shop spec mode transaction <t> --mode involved` calls `context_runs.set_mode` for any id, received or not. It writes `context-runs/<t>.json` with a mode and no status, and prints `the transaction <t> is involved`. A misspelt id is therefore accepted silently.

No line names a refusal here; r44 and r45 speak of a transaction the person changes the mode of. So this is hardening, not a wrong answer. The record is harmless to `kept`, which still returns None.

Reproduction: in a context with no context runs, run `shop spec mode transaction nosuch --mode involved`. It reports success and creates the scratch file.

### f3 Minor observation: the scenario tests were not among the runs
- item: -
- where: -
`## Runs` gives size, the tools check, `features generate --check`, `features bindings --unbound` and `spec decisions --check`. It gives no run of the scenario tests, `tests/scenarios/test_context_runs.py`, which binds the new r42–r46 scenarios through `context_runs_handlers_mode.py`. So whether those scenarios pass at `Head:` was not checked in this review.

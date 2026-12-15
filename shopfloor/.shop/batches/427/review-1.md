---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-427/review-1
kind: review
batch: batch-427
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/446
head: 7b316578cf38d1c24d8ae414d1f6c048f4d0ddad
range: 3bf97143762bf1bec390e523c5e973f4c91ce0f9..7b316578cf38d1c24d8ae414d1f6c048f4d0ddad
result: clean
---

# batch-427 review 1

## Verdict

The batch builds all three lines of i1638. The command refuses an operation the service does not declare and names the model line (drafting r146). It keeps the retirement in the item (drafting r145). When the item is applied, the operation line comes out of its service and its tables come out of each adapter contract, `[unexposed]` included (applying r74). Each line has a generated scenario, and every run passed at Head as at the base. The change adds a new Python file with its own code-map row. It stays inside the size limit and weakens no test: the domain-model `operation` Then still goes to `_restated` for every group but g74. One observation follows.

## Findings

### f1 Minor observation: the vocabulary entry of a retired operation is taken out, but no test checks it
- item: i1638
- where: plugin/CHANGELOG.md:98
The changelog entry, and the docstring of `backlog_retire_operation`, say the operation's terms leave the vocabulary once the item is applied. The code does this: `backlog_retire_lay.lay` uses the `_layers(into)` path, and `backlog_module_move.means("operation notes.pin", "operation notes.pin")` is true. The g74 world in `tests/scenarios/applying_handlers_model.py` writes the entry `- **pin** (verb, action) → operation notes.pin. ...` into notes' layer. But no Then checks that the entry is gone: `_no_operation` and `_no_table` read only the model and the contract. If this behaviour broke, no test would catch it. Hardening: in the g74 Then, assert that `PINNED[1]` is not in `kept(step, M.NOTES)`.

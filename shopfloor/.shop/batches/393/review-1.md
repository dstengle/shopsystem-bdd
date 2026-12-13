---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-393/review-1
kind: review
batch: batch-393
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/414
head: 562e3dc162bb34a8c6724847788e229cdb74d89f
range: 14b653554b8f1fd766f6a460b916a53d09c422d4..562e3dc162bb34a8c6724847788e229cdb74d89f
result: clean
---

# batch-393 review 1

## Verdict

The batch builds i1567, with nothing to fix. The names a scenario gives a kept directive now live in that scenario's own `talk`, not in the handler module's `KEPT` dictionary. Another scenario's `d2` can therefore no longer be read as directive 1.

- **Callers:** every caller of `number` and `rel` passes its step, including the one in `conversation_handlers_record.py`.
- **Paths:** the files and quote paths `prepare` writes are the same as before.
- **Tests:** no test or assertion was removed or loosened.
- **Same slip elsewhere:** no other `conversation_handlers` file has a module dictionary that a step writes.
- **Scope and runs:** the only file changed is under `tests/scenarios`, and every check in the brief's `## Runs` passed. Those runs do not include the item's own chore check, and I did not run it.

## Findings

None.

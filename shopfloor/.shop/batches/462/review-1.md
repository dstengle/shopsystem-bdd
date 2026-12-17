---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-462/review-1
kind: review
batch: batch-462
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/500
head: b261a2c975587d90b0a3e436d8c9bea58303a1ed
range: e7da91c989c8433f3a1f5117edbd47b87359ebea..b261a2c975587d90b0a3e436d8c9bea58303a1ed
result: clean
---

# batch-462 review 1

## Verdict

The batch builds both lines of i1691. With an accepted transaction it serves, or with its own go-ahead, a ready item is cleared. Without either it is left out and named. The r499 scenario is now one of `batches_handlers_applied`'s groups, and every check in the brief passed, at the base as well. I found nothing to fix now and give one hardening observation.

## Findings

### f1 Minor observation: a `serves:` that names a transaction no adapter keeps is reported as not accepted
- item: i1691
- where: shopfloor/plugin/scripts/batch_go_ahead.py:18
`accepted` catches the port's `Refused` ("transaction not kept") and returns `False`. The item is then left out with the reason "the transaction <id> it serves is not accepted". That is right under r498, since a transaction nobody keeps is not one whose status is `accepted`. But the person is pointed at the wrong problem when the id is mistyped or the mailbox has lost the transaction. I read `transactions_port.read_state` (lines 18-23 of `plugin/scripts/transactions_port.py`): it refuses only when the adapter's `read` gives `None`, so "not kept" and "kept but not accepted" are two different states, and they collapse here into one message. Hardening: when the port refuses, give a reason that names the id as not kept. No line asks for this today.

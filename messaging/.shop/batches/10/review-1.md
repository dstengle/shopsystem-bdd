---
id: review/missingmass.io/shopsystem/messaging/batch-10/review-1
kind: review
batch: batch-10
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/488
head: 1447004dcaf9f138027b4a3f958fd52c82682ca9
range: 40e82835c12bb9fbcb52ad11482492e0d38ad8bc..1447004dcaf9f138027b4a3f958fd52c82682ca9
result: fix-now
---

# batch-10 review 1

## Verdict

The batch builds all thirteen of i10's lines. The store and the CLI do what each line says in the state it names, the mail client shows a transaction's messages under their types with the state under the subject, and the three checks pass. One finding is to fix: the store refuses four requests that no line and no model outcome asks it to refuse. The size is 999 changed lines, under the limit of 1000. No Python file goes over 300 lines. The judgement decision holds: each transaction serves one work and is seen as a conversation.

## Findings

### f1 Minor fix now: the store refuses four requests that no line and no model outcome asks for
- item: i10
- where: messaging/scripts/transaction_store.py:112
The store refuses four requests that no line of i10 asks it to refuse, and nothing in the spec says it should:

- `accept` when the transaction is not `open` or `countered` (line 112)
- `counter` when the transaction is not `open` (line 119)
- `open` with an empty `--work` (line 89)
- `open` with a recipient of more than one word (line 96)

Each one exits 1 and prints a message on stderr. The lines only cover the refusals in r4 (no recipient) and r9 (deliver when not `accepted`). The model in `spec/modules/conversations.md` agrees with the lines: it gives `accept` and `counter` the outcome `done` only, and `open` the refusal `no recipient` only. So the code goes against its own model as well as adding refusals nothing asks for.

The guards themselves are right. Without the first one, a `delivered` or `withdrawn` transaction could be accepted again, so removing them is not the fix. The fix is to write requirement lines for i10 in `spec/capabilities/transactions.md`, for example:

```
While a transaction is not `open` and not `countered`, if a context accepts the transaction, then the transactions service shall refuse the request and name the transaction.
```

Then add the matching refusals to the module's operations, regenerate the scenarios with `shop features generate` and bind them. For the empty work and the multi-word recipient, either give each a line too or drop the check.

### f2 Minor observation: no check that the recipient is the one who accepts, counters or delivers
- item: -
- where: messaging/scripts/transaction_store.py:112
r5, r7 and r8 say the recipient of the transaction accepts, counters or delivers it. The CLI takes no actor, so any context can do these steps. The step binding in `tests/scenarios/test_transactions.py` reads the actor's name (`a`, `r`) and does nothing with it. The lines do not forbid another context from doing these steps, so this is not a wrong answer. But the transaction never records who made each step, so no later line can tell the asker from the recipient (for example, to limit withdrawal to the asker, as the Purpose says).

### f3 Minor observation: a work or key containing a newline is saved cut off
- item: -
- where: messaging/scripts/transaction_store.py:56
`_keep` writes each field as one `<name> <value>` line, and `fields` reads it back line by line. A `--work` value of `"w1\nx"` is therefore read back as `w1`, and the text after the newline becomes a stray field named `x`. After that, `list --work "w1\nx"` and `cancel --work "w1\nx"` find nothing. A `--key` with a newline is cut off the same way, so retrying the open opens a second transaction. No client sends values like this today. I found this by reading `_keep` and `fields`; I did not run it.

### f4 Minor observation: the person can write into a transaction's conversation, and the agent answers there
- item: -
- where: messaging/scripts/mail_client.py:189
The mail client opens a transaction's conversation like any other, and `write` (`mail_client.py:207-224`, outside the change) still works on it. It saves a `person` message and starts the agent's answer in the transaction's conversation. The transaction then holds messages that are not transaction messages, and the recipient is notified of them. No line says what writing in a transaction's conversation should do. A new idea should decide whether to refuse it or to treat it as a question to the person that belongs to the work, as decision 0001 says.

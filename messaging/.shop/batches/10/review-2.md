---
id: review/missingmass.io/shopsystem/messaging/batch-10/review-2
kind: review
batch: batch-10
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/488
head: 68d56847f1dde9533f8fda52834c184831809613
range: 1447004dcaf9f138027b4a3f958fd52c82682ca9..68d56847f1dde9533f8fda52834c184831809613
result: clean
---

# batch-10 review 2

## Verdict

The fix answers f1. Lines r14 and r15 now give `accept` and `counter` their refusals in the capability, the model and the CLI contract, with generated scenarios bound to them. The two refusals that no line asked for are gone. There is no new finding to fix now; one observation is recorded.

## Findings

### f5 Minor observation: a recipient of several words now opens a mailbox whose folder name has a space in it
- item: i10
- where: messaging/scripts/transaction_store.py:94
Risk: removing the one-word check lets `transactions open --recipient "a b"` go through. I checked `mailboxes.mailbox` in `messaging/scripts/mailboxes.py:17-22`. It refuses only an empty name, a name with outer whitespace, a name with a slash, and `.` or `..`. So `a b` passes, and the transaction is kept for a recipient whose mailbox folder is `a b`. Yet that function's own message says a participant's name is one word. No line asks for this case either way, and the finding asked for exactly this choice (drop the check or give it a line), so the fix is right. If one-word names are meant, they belong in a line about participants' names, and `mailboxes.mailbox` would then check for inner whitespace too. A slash or an empty name still fails as a refusal, not a crash: `messaging/scripts/transactions.py:74` catches `ValueError`.

## Earlier findings
- f1: fixed

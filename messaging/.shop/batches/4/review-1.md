---
id: review/missingmass.io/shopsystem/messaging/batch-4/review-1
kind: review
batch: batch-4
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/459
head: 4ebac5268a3e7b3c0d85339e343ab5ccc41ed00a
range: 6307235c444b8e3520236fb038472f6395f5b8f5..4ebac5268a3e7b3c0d85339e343ab5ccc41ed00a
result: clean
---

# batch-4 review 1

## Verdict

The batch builds all four lines of i3. Starting the client lists each conversation with its subject, its last message and its status (r6). An answer that lands in another conversation is kept there and marks that conversation `unread` (r7). An answer in the conversation on screen is kept and shown (r8). Opening an `unread` conversation marks it `read` (r9). `r1` is retired, and `r6` replaces it and checks everything `r1` checked. No test is weakened, and no file goes over 300 lines. Nothing needs fixing now; there are two observations.

## Findings

### f1 Minor observation: concurrent answers in one conversation can collide or land out of order
- item: i3
- where: messaging/scripts/mail_client.py:157
`answer` used to run as `@work(thread=True, exclusive=True)` and now runs as `@work(thread=True)`, so several answer workers can run at once. Dropping `exclusive` is what lets an answer finish after the person moves to another conversation (r7), so the change is justified.

The risk is what happens when the person writes twice in the same conversation before the first answer arrives. Each worker calls `store.add`, which numbers the new file by counting the messages already kept (`conversation_store.py`, `add`). Two answers that finish together can get the same number and write the same `<nnn>-agent.txt`, so one answer is lost. An answer can also be numbered after the person's later message, so it no longer directly follows the message it answers, which r8 asks for.

I checked whether this is new. `exclusive` cancels the earlier worker but cannot stop a thread that is already running, so the same race was partly there at the base. No line names a second message written before the first answer, so this is hardening.

Reproduction: with the stand-in agent's gate closed, write two messages in one conversation, then open the gate. Both workers call `store.add` with the same message count.

### f2 Minor observation: the spec decisions check fails at Head and at the base
- item: -
- where: -
`shop spec decisions --check` reports `spec/decisions/index.md is not what shop spec decisions writes` and is `failed` at Head and at the base. The batch did not cause this, but the run checked nothing about the decisions index for this batch.

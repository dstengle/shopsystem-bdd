---
id: review/missingmass.io/shopsystem/messaging/batch-12/review-1
kind: review
batch: batch-12
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/491
head: d910ebb8398e4106ed25a5215b65529b034031ad
range: 8e8af2bd586904cd6426c13bb9d28e2a44ca7bd3..d910ebb8398e4106ed25a5215b65529b034031ad
result: fix-now
---

# batch-12 review 1

## Verdict

The batch builds questions#r1, r2 and r4–r7 for i11, and the runs all pass. One finding must be fixed before merge: r3 is built only for the `conversations write` program. A person who writes in the mail client, the client that r2 shows the question in, does not answer the question. The size is within the limit, and no test was removed or weakened.

## Findings

### f1 Important fix now: a message written in the mail client does not answer the waiting question
- item: i11
- where: -
questions#r3 says that when a participant writes a message in a conversation that holds a `waiting` question, the question is answered. The answer is kept with the participant and its date, the question becomes `answered`, the conversation becomes `taking-turns`, and no run is kept on the conversation. The batch puts this branch only in `write` in `messaging/scripts/conversations.py`, at line 39.

The person writes in the mail client, which r2 has just shown the question and the `needs-input` state in. That path is `MailClient.write` in `messaging/scripts/mail_client.py`, lines 210–227, which the change does not touch. It still calls `store.add(self.root, self.shown, "person", text)`, delivers the message, sets the progress to `answering` and starts `answering.started`, so the agent takes a turn. The question stays `waiting` and the conversation stays `needs-input`.

What I checked: I read `mail_client.py` lines 205–235 at Head. They contain no call into `question_store`. The only new use of `question_store` in the mail client is the `shown` line at line 195.

This matters because the item's own title says the answer comes "from the person". Today the person can only answer through the CLI, and an answer typed in the mail client starts an agent turn that the line forbids.

Fix: in `MailClient.write`, when `questions.waiting(self.root, self.shown)` returns any question, keep the message and call `questions.answer(self.root, self.shown, "person", text)`. Skip `answering.started` and the `answering` progress, and refresh the shown state. Add a scenario binding or a test that covers the mail-client path.

### f2 Minor observation: a resumed run's state exists only in the process that started it
- item: i11
- where: messaging/scripts/runs.py:187
`resume` reads the state from `_STATES`, a dict in module memory that only `start` fills, in the same process. A watcher in any other process gets `Resumed.state = None` for a run that is `running` elsewhere. A run that is `lost` also gets `None`, which is consistent with runs#r8 and the module's docstring ("held in memory, written nowhere").

The r4 test passes only because `start` and `resume` run in the same pytest process. No watcher exists yet ("this module holds no watcher"), so this is not a wrong answer today. When a watcher is built, `resume` will need a way to get the state from the run's host.

Separately, nothing ever removes entries from `_STATES`: `finish` does not, so a long-lived host keeps every run's state it has ever started.

### f3 Minor observation: a question asked without MESSAGING_RUN is held by no run
- item: i11
- where: messaging/scripts/questions.py:27
`questions ask` passes `run=os.environ.get(RUN) or None`. With the variable unset, the question is kept `waiting` in the conversation but no run holds it, and the command exits 0. Nothing can resume on such a question.

r1 names only "a node of a run", so this is hardening and not a wrong answer. The command could refuse when no run is named.

Reproduction: run `python3 scripts/questions.py --root <ctx> ask --conversation 1 --question "x"` with no MESSAGING_RUN set. It prints the question's id, and no `questions.txt` is written.

### f4 Minor observation: MESSAGING_PARTICIPANT also changes who writes an ordinary turn
- item: i11
- where: messaging/scripts/conversations.py:38
The participant read from the environment is also used on the path where no question is waiting: `store.add(..., participant, ...)` at line 45. With the variable set, an ordinary turn is now stored under that name and not `person`, so the agent's transcript changes.

conversations#r3 names "the person", and no line of this batch asks for the change. Today it happens only when the variable is set. Using the participant only on the question branch would keep the ordinary path exactly as it was.

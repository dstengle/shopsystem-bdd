---
id: review/missingmass.io/shopsystem/messaging/batch-3/review-1
kind: review
batch: batch-3
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/456
head: eda8901d8d2fcd74e75222030b4313e9b5964f93
range: 3f1d42a7c9a162cf0023a1f121f9fe538eeb87af..eda8901d8d2fcd74e75222030b4313e9b5964f93
result: clean
---

# batch-3 review 1

## Verdict

The batch builds all five lines of i2 (mail-client#r1–r5): the Textual mail client lists the kept conversations by subject on start, keeps and shows a conversation started with a subject, refuses one started without a subject and says a subject is needed, keeps a message written in the conversation shown with the agent's answer after it, and shows an opened conversation whole. No test was removed or weakened. The feature file is generated (`features generate --check` passed), both new Python files are under 300 lines, and there are no judgement decisions to check. Nothing needs fixing now. There are four observations: two concurrency edges in the answer worker, the scenarios not being among the runs, and a decisions check that was already failing at the base.

## Findings

### f1 Minor observation: a second message written before the first answer arrives races the first answer into the store
- item: i2
- where: messaging/scripts/mail_client.py:128
`answer` is a thread worker with `exclusive=True`. Textual can't stop a thread that is already running, so starting a second worker doesn't stop the first: it still runs `store.add(self.root, conversation, "agent", answer)`. `conversation_store.add` counts the messages and then writes `%03d-<author>.txt`, and that step isn't atomic. The person's next message is added on the UI thread while the earlier agent thread adds its answer, so both can take the same number (for example `004-person.txt` and `004-agent.txt`). `messages` then sorts them by number only, so their order is undefined. The two answers can also land in either order, each answering a different transcript.

To reproduce: start the mail client with a slow agent (`MESSAGING_AGENT` pointing at a script that sleeps 2 s), write a message, then write another within 2 s. Then list the conversation's folder.

No line names this case (r4 covers one message and its answer). Possible fix: refuse a write while an answer is pending, or serialise the adds.

### f2 Minor observation: an answer can be shown twice when its conversation is reopened while the answer is arriving
- item: i2
- where: messaging/scripts/mail_client.py:137
The worker keeps the answer (line 136) before it posts `shown_answer` to the UI thread (line 137). Suppose the person reopens the same conversation from the list between those two steps. `show` mounts every kept message, the answer included. Then `shown_answer` sees `self.shown == conversation` and mounts the answer a second time. Only the screen is wrong; the store keeps the answer once.

Possible fix: have `shown_answer` re-render the conversation with `show(conversation)` instead of appending to it.

### f3 Minor observation: none of the runs ran the batch's scenarios
- item: -
- where: -
`## Runs` has only `features generate --check`, `features bindings --unbound` and `spec decisions --check`. None runs pytest on `messaging/tests/scenarios/test_mail_client.py`, and nothing shows that the new `textual>=8.2` dependency in `messaging/requirements.txt` is installed where the tests run. So nothing in the brief shows that the five Textual-pilot scenarios pass. I checked the step bindings against the feature and against `conversation_store.py`/`agent.py` by reading them, not by running them.

### f4 Minor observation: `spec decisions --check` fails, and it failed at the base too
- item: -
- where: -
The check reports `spec/decisions/index.md is not what shop spec decisions writes`, both at the base and at the head. The batch doesn't change `spec/decisions/`, so the failure isn't the batch's; I'm recording it so it gets regenerated separately.

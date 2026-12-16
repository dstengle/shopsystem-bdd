---
id: review/missingmass.io/shopsystem/messaging/batch-1/review-1
kind: review
batch: batch-1
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/455
head: 3425ce54c4208feac7b7357f76c22fde9d3211a6
range: b80ac3a0c4fe0b00e093f8522a02aa32c60ae95c..3425ce54c4208feac7b7357f76c22fde9d3211a6
result: clean
---

# batch-1 review 1

## Verdict

The batch builds all five requirement lines of i1. Nothing needs fixing before the merge. There are four hardening observations, and one observation about a check that also fails at the base.

## Findings

### f1 Minor observation: a failed agent leaves the person's message kept with no answer
- item: i1
- where: messaging/scripts/conversations.py:31
`write` keeps the person's message (`store.add(..., "person", ...)`) before it calls the agent. When the agent fails to start or exits non-zero, `agent.AgentError` is caught in `main` and the command exits 1, but the message stays kept and no answer follows it. The next `write` in that conversation then sends the agent a transcript with two person messages in a row. No line covers an agent that fails, so this is hardening, not a wrong answer against r3. Reproduction: set `MESSAGING_AGENT=false`, run `conversations write --conversation 1 --message hi`, then `conversations open --conversation 1`. It shows `person:\nhi` with no `agent:` message after it. Possible fix: get the answer from the transcript plus the new message first, then keep both, or say plainly that the message is kept unanswered.

### f2 Minor observation: the agent is run with no timeout
- item: i1
- where: messaging/scripts/agent.py:26
`subprocess.run(line, input=conversation, capture_output=True, text=True)` has no `timeout`. An agent that hangs, such as `claude -p` waiting on a login prompt, blocks `conversations write` forever, after the person's message is already kept. A timeout that raises `AgentError` would turn the hang into the refusal `main` already handles.

### f3 Minor observation: a subject with a line break breaks the list and open output
- item: i1
- where: messaging/scripts/conversation_store.py:38
`start` strips the subject only at its ends. A subject given with an inner newline, such as `--subject $'a\nb'`, is kept as two lines. `conversations list` then prints a line with no conversation id, so the one-line-per-conversation form that r4's reader (`returned_subjects` in the test) relies on no longer holds. No client sends this today. Possible fix: refuse such a subject, or join its lines.

### f4 Minor observation: two starts at once can crash instead of keeping both
- item: i1
- where: messaging/scripts/conversation_store.py:37
`start` picks the next id from the folders already there, then calls `folder.mkdir(parents=True)` without `exist_ok`. If two `conversations start` runs happen at the same moment, they pick the same id, and the second one crashes with an uncaught `FileExistsError` traceback. That is a crash where a refusal or a retry belongs. Only one person uses the CLI today, so this is hardening.

### f5 Minor observation: the decisions index check fails, as it does at the base
- item: -
- where: -
`shop spec decisions --check` is `failed` at `Head:` and at the base, with `spec/decisions/index.md is not what shop spec decisions writes`. It is not the batch's doing: the batch does not touch `spec/decisions/`. The mismatch stays until someone runs `shop spec decisions` on the base.

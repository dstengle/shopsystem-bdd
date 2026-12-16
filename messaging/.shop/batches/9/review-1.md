---
id: review/missingmass.io/shopsystem/messaging/batch-9/review-1
kind: review
batch: batch-9
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/487
head: b4cc7275fab90c12fd47b5041af2c091322d0302
range: d012e87ef9eb09fbd19f927a9d10cb5f545c60c5..b4cc7275fab90c12fd47b5041af2c091322d0302
result: fix-now
---

# batch-9 review 1

## Verdict

The batch builds all eight of i9's lines at the service level, and its three checks pass at `Head:` as they did at the base. Two pieces of code no line asks for need fixing. The first is the watcher's own loop and command. As built, it answers a message that the mail client's answering process is already answering, so one message gets two answers. The second is the shop's agent being run in the shop's repository with the live directives put in front of its prompt. There are also four observations: one on the change's size and three on hardening.

## Findings

### f1 Important fix now: the watcher's loop and command are code no line asks for, and they answer a message twice
- item: i9
- where: messaging/scripts/runs.py:242
`unanswered`, `take_forward`, `watch` and `main` (runs.py:228-259) add a watcher you can run: it picks conversations, runs the agent and prints refusals to stderr. No line of i9 asks for this. The lines r2-r7 only name the watcher as an actor that calls `runs.start`, and runs.md has no Implementation section that would give it.

As built, it also breaks g3's "a message is answered once". `MailClient.write` (mail_client.py, the hunk at 205) still calls `answering.started`, which answers outside any run and takes no claim. `unanswered` only checks that the last message's author is `person`. It never checks the conversation's progress (`answering`). So when the watcher runs while answering.py is still working, the same message gets two agent answers: the plain agent's and the run's.

What I checked: answering.py:16-27 calls `agent.answer` and `store.add` directly, and runs.py:228-230 filters only on `store.last`.

Fix: take the watcher loop and its command out of this batch and leave them for an item whose lines say what the watcher picks and how it shares the work with the mail client's answer. Or, if it stays, make the mail client's answer go through `runs.start`, so that one claim covers both paths.

### f2 Important fix now: the shop's agent is run in the shop's repository with the live directives put in front of its prompt, which no line asks for
- item: i9
- where: messaging/scripts/runs.py:214
`runs.answer` adds `The person's live directive …` lines in front of the transcript and runs the agent with `folder=repository` (runs.py:212-218, and agent.py:30, where `answer` gains `folder`). The agent then runs inside the shop's repository, where that repository's CLAUDE.md, hooks and settings reach it. This reverses the agent adapter's stated rule that the agent answers from the conversation alone, outside any repository.

r7 asks only that `start` keep the run in the shop's repository and *return* the skills and live directives. No line asks what the agent is told or where its process runs. The idea is in i9's Notes, but Notes are not lines.

Fix: drop the prompt prefix and the `folder` change. Or add a line in a later item that says what the shop's node is given and where it runs, and build it there.

### f3 Minor observation: the change is over the size limit
- item: i9
- where: -
`## Size` gives 15 files, +1132 -9, against a limit of 1000 changed lines. All of it is i9's: runs.py at 259 lines, the scenario steps and world at 498 lines, and the generated feature at 121 lines make up most of it. Every Python file stays at 300 lines or fewer; the largest touched is test_mail_client.py at 280, which this change does not touch.

### f4 Minor observation: a mailbox holds only conversation ids, not a folder per conversation as its term says
- item: i9
- where: messaging/scripts/mailboxes.py:47
spec/vocabulary/conversations.md defines **mailbox** as "Where the conversations of one participant are kept, a folder for each conversation and a file for each message". `deliver` only appends the conversation's id to `mailboxes/<participant>/conversations.txt`, and the messages stay under `conversations/`. r1's "keep the conversation in the mailbox" is met in the sense that the mailbox refers to the conversation, but the term's definition is not.

Reproduction: write a message in the mail client to a conversation with a participant. `mailboxes/<participant>/` then holds only `conversations.txt` and `notices.txt`.

### f5 Minor observation: a run counts as `running` while any process holds its host's pid, and a leftover lock crashes the watcher
- item: i9
- where: messaging/scripts/runs.py:106
`status` asks only whether pid `host.txt` is alive (runs.py:96-108). If the host dies and the OS reuses its pid, the run stays `running` and every later `start` on that conversation is refused (r3) instead of being recovered as `lost` (r6).

Separately, `_claimed` (runs.py:79-93) raises `TimeoutError` after 5 seconds when `runs.txt.lock` is left behind by a killed holder. `watch` catches only `Refused` and `AgentError`, so the watcher process crashes when it should refuse.

Neither case is one a client produces today.

### f6 Minor observation: a conversation with the shop whose repository was never registered runs in the context's folder without skills or directives
- item: i9
- where: messaging/scripts/runs.py:156
`_repository` falls back to the context's folder when no participant has a `repository.txt`. `start` then returns no skills and no directives and does not refuse, even though `shop` is a participant. r7 says the run is kept in the shop's repository. With none registered, the line cannot be met, and the service says nothing about it.

Reproduction: `set_participants(root, c, ["shop"])` without `mailboxes.register`, then `runs.start(root, c)`. It returns a run under `<root>/runs/` with `skills == []`.

---
id: review/missingmass.io/shopsystem/messaging/batch-5/review-1
kind: review
batch: batch-5
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/461
head: c8b6156b73641a2d36b194873a62c56a831747bb
range: 40d834757a43f86f79b1930706b726d4e6228821..c8b6156b73641a2d36b194873a62c56a831747bb
result: fix-now
---

# batch-5 review 1

## Verdict

The batch builds i4's lines while a mail client is running. One line fails when the person has quit: if the agent program fails on a message after the person quits, the failure is saved to disk but no mail client ever shows it, so r14 does not name the agent program. That is one finding to fix. The rest are hardening observations. Every Python file stays under 300 lines, and the change is within the size limit.

## Findings

### f1 Important fix now: a failure that happens after the person quits is never shown
- item: i4
- where: messaging/scripts/mail_client.py:102
r14 says that when the agent program fails on a message, the mail client service names the agent program. It sets no condition on a mail client being open at the time. The item's notes set the case up: the answer now runs in a process of its own (`answering.py`) so that it outlives the person quitting.

When that process fails, `store.fail` writes the reason to `failed.txt`. Only `landed` ever reads it (`mail_client.py:205`, `store.failure`), and `landed` runs only when `look` sees a conversation go from `answering` to `idle` while the client is running.

When the mail client starts again, `listing` (line 102) reads every conversation's progress from disk into `self.progress`. So a conversation that failed while the client was closed is already `idle` there, `look` never sees it change, and nothing in `on_mount`, `listing` or `show` reads `store.failure`.

The person then sees their message with no answer and no reason. That is the exact symptom the item was opened for ("conversation 1 kept two messages and no answer").

I checked this with a grep: `store.failure` is called only from `landed`.

Fix: show a saved failure when the client starts, or when the conversation is opened (for example, put `store.failure` on the status line in `show`, or in `listing` for any failed conversation). Add a scenario where the agent program fails after the person quits and the restarted client names it.

### f2 Important observation: two processes writing the same state files at once can lose each other's change
- item: i4
- where: messaging/scripts/conversation_store.py:109
`_keep_line` (and `set_status` for `unread.txt`) reads the whole file, changes one line and writes the whole file back, with no lock and no atomic replace. Since this batch, several separate processes write these files at the same moment: one `answering.py` per message written, plus the mail client itself (`set_progress` in `write`, `set_status` in `show`).

Reproduction: write in conversation A and then in B, and let both answers land together. Each process reads `answering.txt` with both ids and writes it back without its own. If the writes interleave, one id survives, and that conversation shows `answering…` forever, which breaks r13. The same race on `unread.txt` can lose an `unread` (r7, r15).

Before this batch, the threads in one process made the window narrow. Separate processes widen it. Fix: take a lock file, or write to a temp file and `os.replace` it under a lock.

### f3 Important observation: an answer process that dies without an AgentError leaves the conversation stuck in `answering`
- item: i4
- where: messaging/scripts/answering.py:19
`answering.answer` catches only `agent.AgentError`. Any other way the answer process can stop leaves `answering.txt` unchanged, with nothing logged because stderr goes to `DEVNULL`. Examples:
- a `UnicodeDecodeError` from `subprocess.run(..., text=True)` when the agent writes bytes that are not valid UTF-8;
- `Unknown` from the store;
- the process being killed, or the machine restarting, while the agent works.

The conversation then shows `answering…` forever, and only another message from the person clears it. The same happens if `answering.started`'s `Popen` raises after `write` has already set `answering`.

Fix: catch every exception in `answering.answer` and pass it to `store.fail`. Consider treating an `answering` line whose process is gone as stale.

### f4 Minor observation: the agent's empty working folder is required by no requirement line
- item: -
- where: messaging/scripts/agent.py:37
The agent program now runs with `cwd` set to a new temporary folder. The item's notes ask for this, and `tests/test_agent.py` checks it. But no requirement line of mail-client asks for it, and the capability file has no Implementation section that records it, so nothing in the spec stands behind this behaviour or the test.

User-level Claude Code settings and hooks under the home folder (`~/.claude`) still reach `claude -p`. Only the repository's project-level settings, hooks and CLAUDE.md are kept out.

Suggest recording the adapter choice in an Implementation section, or as a design-decision.

### f5 Minor observation: `spec decisions --check` fails, and failed at the base too
- item: -
- where: -
`## Runs` shows `spec/decisions/index.md is not what shop spec decisions writes`, with outcome `failed` at both `Head:` and the base. It is not this batch's doing, but the decisions index was not checked.

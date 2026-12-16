---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-16-t3-code-weighed-against-messaging-epic-1
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-16
---

# T3 Code weighed against messaging epic-1

# T3 Code (t3.dev) weighed against messaging epic-1

Asked by the person before messaging epic-1 (i9-i14) goes further: is anything at t3.dev applicable.

## What T3 Code is

t3.dev redirects to t3.codes: T3 Code, an MIT-licensed (trademark reserved) TypeScript/Effect/Electron "control plane"
for coding agents (Claude Code, Codex, OpenCode, any ACP agent). A server on the code's host owns provider processes,
git, checkpoints and durable state; web, desktop and mobile clients drive it over authenticated RPC. Sources read:
the site, the README, docs/internals 00 (glossary), 01 (architecture), 03 (providers), 09 (connection runtime), and
the docs pages portable-handoffs, subagents, outside-agents and workflows. Not read: the wire protocol (05_remote,
04_environment-auth); no event, command or RPC names were found.

Its model: a **thread** is the durable conversation and work history of a project and survives provider exits; a
**session** is the provider runtime attached to a thread, stopped and resumed without losing it; a **turn/run** is
one user-to-agent cycle, `completed` when the provider turn ends and `waiting` while it waits on input. Orchestration
is event-sourced: commands decide events, events, projections, command receipts and outbox effects commit in one
transaction, an effect worker runs effects after commit. A command's acknowledgement is intent committed, not work done.

## What applies to epic-1

1. **The thread / session / run split confirms i9.** T3 keeps the conversation durable and the runtime disposable, as
   i9 does with the thread and the graph run. Unlike i9, T3 resumes by carrying history into a new session, not by
   reconstructing from the branch. Its rule that effects tied to a lost process are **retired on recovery, never
   replayed** is i9's "never load kept node responses" said for side effects: worth stating in i9.

2. **Portable handoff answers a question i9 leaves open: what a new run reads of a long thread.** T3 carries a
   budgeted selection (default 16k tokens, 1k-64k): the original request, the most recent user and assistant turns,
   partial work of an interrupted turn and key command outcomes; reasoning, raw tool state and attachments are not
   carried; omitted history is referenced and fetchable with a thread-reading tool. i9's reconstructing agent needs
   the same rule (what it reads first, its budget, the rest on demand), or a long thread overflows it.

3. **A question waiting is its own state, and an answer is not a new message (i11).** `t3 thread list` shows a thread
   waiting on a question as `needs input`; `t3 thread send` to it answers the question instead of queuing a turn;
   `--wait` exits 2 when the thread waits on the person. Workflows' `ask(id, {title, choices})` opens a question
   under a "Needs you" list, answered by a signal, withdrawable (ask returns none), the answer kept with `answeredAt`
   and `answeredBy`; a signal sent before the wait is buffered (7 days). i11 should say the same: a thread's waiting
   state, an answer resuming the asker, a question withdrawn, and an answer arriving before the wait.

4. **Delegation is a child thread, not messages in the parent's thread (i10, i12).** `delegate_task` opens a child
   thread linked to its parent, with its own approvals; a child never exceeds its parent's permission mode; stopping
   the parent stops its children; a child's completion never closes the parent's run; the child wakes the parent
   when done. i10 and i12 put request and response in one thread. Which is right is a design choice for the person:
   one thread keeps the exchange readable in one place; a child thread keeps each context's work, its branch and its
   reconstruction separate, and gives the stop and permission rules a place.

5. **A typed result submitted by tool, not read from a reply (i12, and shopfloor's batch nodes).** A workflow agent
   step with `returns` tells the agent to end its turn and call `t3_submit_output`; `quiet` prompts it after idling.
   Shopfloor today reads a reviewer's findings from its transcript because a subagent cannot write the findings file,
   and unescapes what the relay escaped. A submit-output tool for a node's result would remove that.

6. **Notices are subscriptions to milestones (i12).** Outside agents subscribe (poll, stream or HTTPS webhook) to turn,
   approval, PR-watch and workflow events; the last 1000 milestones are buffered. i12's notices to the person's
   mailbox are the same, and an `alwaysOn: false` host (a laptop) is skipped by waits, which matters when a context's
   agent runs on the person's machine.

7. **Finding threads across mailboxes (i14)** is T3's `t3_thread_list` (all projects), `t3_thread_read`, and its
   shelf and search queries; nothing beyond what i14 says.

8. **Idempotent starts and command receipts.** `workflow start --key` deduplicates a retried start; a command receipt
   makes retries idempotent. A mailbox notice that can arrive twice needs the same: the receiving run started once.

9. **Checkpoints on hidden git refs** snapshot the workspace without commits on the user's branch. A graph run could
   mark where it stands on the branch the same way, giving i9's reconstruction a marker without a commit.

## Adopt rather than build?

T3 exposes over MCP (`/mcp`, OAuth) `t3_thread_launch`, `t3_thread_wait`, `t3_thread_read`, `t3_thread_list` and
`t3_thread_configure`, and a host CLI `t3 thread start|send|show|list --json`. That covers much of i11, i13 and i14's
surface for a person talking to agents. It does not fit as the core: its threads are long provider sessions, where
epic-1 retires the long session for graph runs reconstructed from thread and branch (messaging quote-3..6), and its
workflows are TypeScript on its server, where shopfloor's graphs are compiled from requirement lines and run by
LangGraph. It could be a later channel (an adapter of the messaging port) for the person's side, as the mail client
is now. Not applicable: its multi-provider UI, mobile apps, terminal, browser and device tools.

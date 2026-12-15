---
id: record/missingmass.io/shopsystem/shopsystem-bdd/2026-12-15-existing-tools-for-agent-mailboxes-and-graph-driven-threads-i1644
kind: analysis
about: bounded-context/missingmass.io/shopsystem/shopsystem-bdd
date: 2026-12-15
---

# Existing tools for agent mailboxes and graph-driven threads (i1644)

# Existing tools for agent mailboxes and graph-driven threads (i1644)

Date: 2026-12-15. Item: i1644 (quote-348).

Question: what tools, protocols, frameworks or services, hosted or local, in any language, already implement
(1) messaging between the agents of several bounded contexts: typed messages (request/response, question/answer,
dispatch/result, notice) in mailboxes, in threads ordered by replies, with send returning a receipt at once, reply,
list, search, read and a notice on arrival that can wake an agent (the port of decision 0162); and (2) a person's
interactive session as a thread whose every new message a graph takes forward (answers, shapes work, starts a build,
or asks the person)?

The survey places no constraint on the solution space (per the person's direction during this research): it does
not filter by language, local or hosted, storage, licence or agent CLI. Each candidate is described by what it
covers, its maturity and licence, and what adopting it would take. A separate section at the end says what would
change if the shop later chose to stay with Python, LangGraph and files in git.

Short answer: no single tool covers both points. For point 1, the most complete products are MCP Agent Mail (a
mail server for coding agents), Gas Town's `gt mail`, agent-inbox and the hosted AgentMail; A2A is the standard wire
but holds no mailbox. For point 2, LangGraph (open source, or hosted as LangSmith Deployment), Temporal and
Microsoft Agent Framework workflows each implement "a durable thread a graph takes forward, pausing to ask a person".

## Point 1: agent mailboxes

### MCP Agent Mail (Python, deprecated) and its Rust rewrite

- What: a mail-like coordination layer for coding agents, served as an MCP server (default 127.0.0.1:8765). Agents
  get names and inboxes; messages have subject, To/Cc/Bcc, `thread_id`, importance, `ack_required`, attachments;
  also file reservations ("leases") enforced by git pre-commit guards, and a web UI.
  [Python repo](https://github.com/Dicklesworthstone/mcp_agent_mail), [Rust repo](https://github.com/Dicklesworthstone/mcp_agent_mail_rust)
- Storage: Markdown with JSON frontmatter in a git archive (per-recipient inbox/outbox copies), SQLite FTS5 index.
  [Python repo](https://github.com/Dicklesworthstone/mcp_agent_mail)
- Covers: send, reply (`reply_message`), list (`fetch_inbox`), search (`search_messages`), read, acknowledge,
  threads; the Rust one has 47 tools incl. `fetch_topic`, `summarize_thread` and `fetch_inbox_events`, a cursor feed
  for monitors to poll. No push that wakes an agent; no typed kinds beyond subject/body/importance/ack.
  [Rust repo](https://github.com/Dicklesworthstone/mcp_agent_mail_rust)
- Agents: Claude Code, Codex CLI, Gemini CLI, Copilot CLI, any MCP client. Point 2: none.
- Maturity: Python repo 2.3k stars, marked deprecated, "superseded by mcp_agent_mail_rust"; Rust v0.3.41, ~320 stars.
- Licence: "MIT License (with OpenAI/Anthropic Rider)": OpenAI, Anthropic, their affiliates and anyone acting on
  their behalf get no rights; the software may not be made available to them; "use" includes analysing and
  indexing. [LICENSE](https://raw.githubusercontent.com/Dicklesworthstone/mcp_agent_mail/main/LICENSE)
- Adopting it: install the binary, register each agent's MCP config, map our kinds onto subject/headers; add wake
  ourselves. Low effort technically; the rider bars use by or for Anthropic and OpenAI, whose agents (Claude Code,
  Codex) are the shop's agents, so adoption needs the author's written permission.

### Gas Town `gt mail` (Steve Yegge)

- What: a Go workspace manager that orchestrates many coding agents (Claude Code by default; presets for Codex,
  Copilot, Gemini, Cursor, OpenCode, others) with built-in mailboxes, identities and handoffs. Mail is beads (issues
  of type message) in Dolt, a versioned database; direct addresses, groups, channels (pub/sub with retention) and
  queues; "nudges" for ephemeral messages; Claude hooks inject mail, other runtimes run `gt mail check --inject` at
  start. [README](https://raw.githubusercontent.com/gastownhall/gastown/main/README.md),
  [beads-native messaging](https://docs.gastownhall.ai/beads-native-messaging),
  [communication](https://docs.gastownhall.ai/usage/communication/)
- Covers: most of point 1 as part of a whole orchestration system with its own roles (Mayor, polecats, Refinery);
  its docs warn agents overuse mail, making permanent beads and Dolt commits for chatter. Point 2: its own role
  workflow, not a graph per thread.
- Maturity: open-sourced 1 Jan 2026, active, MIT. Needs Go, Dolt, tmux 3.0+, beads.
  [README](https://raw.githubusercontent.com/gastownhall/gastown/main/README.md)
- Adopting it: adopting Gas Town's orchestration (roles, Dolt, tmux) in place of the shop's batches and graph
  runner; `gt mail` is not offered as a separate library.

### agent-inbox (Sal Fadhley)

- What: a mailbox hub for coding agents on one machine or LAN: one SQLite file; CLI (`send`, `reply`, `inbox`,
  `read`, ...) and a stdio MCP server (`check_inbox`, `check_threads`, `send_message`, `reply_message`,
  `read_thread`); ActivityStreams-shaped messages threaded by `inReplyTo`; addresses for one agent, a group or
  everyone; mail expires after 14 days of thread inactivity by default.
  [PyPI](https://pypi.org/project/agent-inbox/), [repo](https://github.com/salimfadhley/agent-inbox)
- Wake: `install-hook` checks mail at Claude Code session start and between prompts; `--rewake` waits on an idle
  session; hooks also for OpenCode, omp and Codex; nothing interrupts a running turn.
- Covers: send, reply, list, read, threads, wake by hooks; search and typed kinds not named. Point 2: none.
- Maturity: 1.8.2 (12 Nov 2026), single author; Python 3.14+; GPL-3.0-or-later. [PyPI](https://pypi.org/project/agent-inbox/)
- Adopting it: `pip install`, install hooks per CLI; GPL-3 terms apply to what is distributed with it.

### AgentMail (hosted)

- What: an API-first email provider for AI agents: an inbox per agent by one API call, real email threading,
  list/search/get threads across or within inboxes, webhooks and websockets for events, Python and TypeScript SDKs,
  an MCP server. [docs](https://www.agentmail.to/docs/introduction), [llms.txt](https://agentmail.to/llms.txt),
  [YC launch](https://www.ycombinator.com/launches/NvQ-agentmail-the-api-first-email-provider-for-ai-agents)
- Covers: send, reply, list, search, read, threads, and arrival events (a webhook can start or wake an agent);
  typed kinds would be headers or labels. Messages are email, so a person can read and answer them in any mail
  client. Point 2: none.
- Maturity: YC company, commercial; free tier and paid plans (figures conflict between sources).
  [pricing](https://agentmail.to/pricing?view=full)
- Adopting it: an account, an inbox per context's agent, a webhook receiver that wakes the agent; messages live on
  the provider.

### Claude Code agent teams and cross-session messaging

- Agent teams: a lead session and teammates, each with a JSON mailbox file
  (`~/.claude/teams/{team}/inboxes/{agent}.json`), structured messages (plan approval, shutdown), a shared task list.
  Experimental, off by default, one team per session, removed when the lead exits, no teammates under `claude -p`.
  [docs](https://code.claude.com/docs/en/agent-teams)
- Cross-session messaging: `SendMessage`/`ListAgents` between a user's sessions; on one machine over a per-session
  Unix socket; read between tool calls in a running turn, and an idle session starts a turn with it; `claude -p`
  binds the socket and takes messages unattended with `crossSessionInbound: accept`; the socket path and a token
  are exported (`CLAUDE_CODE_MESSAGING_SOCKET`, `CLAUDE_CODE_MESSAGING_TOKEN`) so a script can post into a session;
  `notify_when_idle` gives one notice when another session goes idle; across machines through Remote Control.
  Plain text, ~1M-character cap, 50 queued, nothing kept. [docs](https://code.claude.com/docs/en/cross-session-messaging)
- Covers: transport and wake for Claude Code sessions; no threads, store or search. Point 2: none.
- Adopting it: nothing to install; it is a wake path for Claude Code agents under any mailbox.

### A2A (Agent2Agent), with IBM's ACP merged into it

- What: an open protocol under the Linux Foundation, 150+ organisations: `Message`, `Task` (submitted, working,
  input-required, auth-required, completed, failed, canceled, rejected), `Artifact`, `contextId` grouping a
  conversation; SendMessage, SendStreamingMessage, GetTask, ListTasks, CancelTask, SubscribeToTask, push
  notifications by webhook; JSON-RPC, gRPC, HTTP+JSON; spec 1.0.0. It defines no mailbox or store and says messages
  are not a reliable delivery mechanism. [spec](https://a2a-protocol.org/latest/specification/),
  [LF](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)
- ACP: IBM ended ACP and contributed it to A2A; BeeAI moved to A2A.
  [IBM Research](https://research.ibm.com/projects/agent-communication-protocol), [IBM](https://www.ibm.com/think/topics/agent-communication-protocol)
- SDKs: Python `a2a-sdk` 1.4.1 (8 Dec 2026, Apache-2.0, FastAPI/Starlette, SQL task stores), also JS, Java, Go, .NET.
  [PyPI](https://pypi.org/project/a2a-sdk/), [org](https://github.com/a2aproject)
- Hosted runtimes: Amazon Bedrock AgentCore Runtime proxies A2A servers with session isolation
  ([AgentCore A2A](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-a2a.html)); Google's ADK and
  Agent Engine keep sessions of events ([Agent Engine Sessions](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/agent-engine/sessions/overview)).
- Covers: the wire and a vocabulary for request/result and question/answer (input-required) between agents served
  over HTTP; no mailbox, list across agents or search. Point 2: none in the protocol.
- Adopting it: an A2A server in front of each context's agent (a CLI agent is not one), plus a store.

### Agent Protocol (LangChain)

- What: an MIT OpenAPI spec of threads (state history), runs (background, wait, stream, cancel, with a policy for a
  run arriving on a busy thread: interrupt, enqueue, rollback) and a store; implemented by LangGraph Platform.
  [repo](https://github.com/langchain-ai/agent-protocol)
- Covers: point 2's API shape; no mailboxes between agents.

### Agent frameworks with in-process messaging

- Letta: agents on a Letta server message each other with built-in tools, including an async send that returns at
  once with a receipt naming the sender; shared memory blocks; Apache-2.0; development moved to letta-code.
  [multi-agent](https://docs.letta.com/guides/agents/multi-agent), [async](https://docs.letta.com/tutorials/multi-agent-async),
  [repo](https://github.com/letta-ai/letta)
- AutoGen: maintenance mode, succeeded by Microsoft Agent Framework 1.0 (April 2026).
  [repo](https://github.com/microsoft/autogen), [VentureBeat](https://venturebeat.com/ai/microsoft-retires-autogen-and-debuts-agent-framework-to-unify-and-govern)
- CrewAI, OpenAI Agents SDK (handoffs), Claude Agent SDK: agents as calls inside one program.
  [CrewAI](https://docs.crewai.com/), [handoffs](https://openai.github.io/openai-agents-python/handoffs/),
  [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview)
- Covers: messaging among agents the framework itself hosts; not between separately running CLI agents.

### Plain transports

- NATS JetStream and Redis Streams: durable streams, consumer groups, push delivery; a server to run.
  [JetStream](https://docs.nats.io/nats-concepts/jetstream), [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/)
- Maildir: a file per message, written to `tmp/` and renamed into `new/`, moved to `cur/` once seen; no locks.
  [maildir](https://cr.yp.to/proto/maildir.html)
- Email itself (IMAP/SMTP, or AgentMail above): threads by `In-Reply-To`/`References`, readable by any person.
- Covers: transport and storage; threads, kinds and the port are ours to add.

## Point 2: a session as a thread a graph takes forward

### LangGraph (open source)

- `interrupt()` pauses a node and saves state through a checkpointer keyed by `thread_id`; `Command(resume=...)`
  resumes it in any later process with the same checkpointer; parallel interrupts resumed by id; `SqliteSaver`,
  Postgres and others. [interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts),
  [checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers)
- Covers point 2 as a library: a thread id per conversation, the graph asks the person by interrupting, the
  person's answer resumes it. Arrival of a message and running the graph is ours to wire. MIT; the shop runs 1.3.0.

### LangGraph Agent Server / LangSmith Deployment (hosted or self-hosted)

- Threads, runs, assistants, crons and a store over HTTP (Agent Protocol superset), with interrupts, streaming and
  a policy for messages arriving on a busy thread; storage in PostgreSQL.
  [Agent Server](https://docs.langchain.com/langsmith/agent-server)
- Licence and price: `langgraph-api` reported as Elastic License 2.0; self-hosted production needs a licence key or
  a Plus LangSmith key; hosted on LangSmith plans (Plus $39/seat with one free small deployment, usage after).
  [CLI](https://docs.langchain.com/langgraph-platform/cli), [INVALID_LICENSE](https://langchain-ai.github.io/langgraph/troubleshooting/errors/INVALID_LICENSE),
  [licence write-up](https://rvernica.github.io/2026/03/langchain-license), [pricing](https://www.langchain.com/pricing)
- Agent Inbox, LangChain's UI to answer interrupts, was archived 20 Sep 2026. [repo](https://github.com/langchain-ai/agent-inbox)
- Covers point 2 fully as a service (each thread durable, a new message is a run, the person answers an interrupt);
  not point 1 between separately running CLI agents.
- Adopting it: deploy the existing graphs, post each new message as a run on its thread.

### Temporal

- Durable workflows in several languages; a workflow waits on Signals for days with no compute and keeps a full
  audit history; Temporal publishes a human-in-the-loop agent cookbook. MIT server; Temporal Cloud hosted.
  [cookbook](https://docs.temporal.io/ai/cookbook/human-in-the-loop-python),
  [always-on agents](https://temporal.io/blog/the-durable-execution-behind-always-on-agents.md)
- Covers point 2 (a workflow per thread, each message a Signal, the person's answer a Signal) with stronger
  durability and retries than a checkpointer; and, by Signals between workflows, a form of point 1 inside one
  Temporal cluster. Not a mailbox a person reads; the event history is the record.
- Adopting it: a Temporal server (or Cloud), workers, and rewriting graphs as workflows or calling LangGraph from
  activities.

### Microsoft Agent Framework workflows

- Graph-based workflows with type-based routing, checkpointing, and request/response for human-in-the-loop:
  `ctx.request_info()` raises a request, `@response_handler` takes the reply, pending requests are saved in the
  checkpoint; Python and .NET; MIT. [overview](https://learn.microsoft.com/agent-framework/overview/agent-framework-overview),
  [HITL](https://learn.microsoft.com/agent-framework/workflows/human-in-the-loop)
- Covers point 2 like LangGraph; point 1 none.
- Adopting it: rewriting the graphs and the runner on another framework.

## Coverage at a glance

| Candidate | Point 1 | Point 2 | Form | Maturity | Licence |
|---|---|---|---|---|---|
| MCP Agent Mail (Rust) | most; no wake | no | local MCP server, git + SQLite | active, v0.3.41 | MIT + rider excluding Anthropic, OpenAI |
| Gas Town `gt mail` | most, inside its orchestration | own roles | Go, Dolt, tmux | active since Jan 2026 | MIT |
| agent-inbox | most; wake by hooks | no | Python 3.14, SQLite | 1.8.2, one author | GPL-3 |
| AgentMail | most, as email; webhooks | no | hosted API | commercial, YC | proprietary service |
| Claude Code cross-session | wake and transport | no | built into Claude Code | GA feature | Claude Code |
| A2A (+ACP) | wire and vocabulary | no | protocol, SDKs, AgentCore/Vertex | 1.0, LF, wide adoption | Apache-2.0 |
| LangGraph OSS | no | yes, as library | Python/JS | mature | MIT |
| LangSmith Deployment | no | yes, as service | hosted or licensed self-host | mature | commercial / ELv2 |
| Temporal | within a cluster | yes | server or Cloud | mature | MIT / commercial cloud |
| MS Agent Framework | no | yes | Python/.NET | 1.0 Apr 2026 | MIT |
| Letta, AutoGen, CrewAI, agent SDKs | in-process | partly | frameworks | mixed | mixed |

## Comparison of the strongest candidates and recommendation

Point 1. MCP Agent Mail is the closest implementation of the concept (named inboxes, threads, reply, search, ack,
a git archive a person can read, any MCP agent), but its licence rider withholds every right from Anthropic,
OpenAI and anyone acting for them, which in practice covers Claude Code and Codex agents. Gas Town's mail is as
complete but comes only with Gas Town's whole orchestration. AgentMail is the most polished hosted option, with
threads, search and webhooks that can wake an agent, at the cost of keeping the shop's messages in an outside email
service. agent-inbox is a working local hub, GPL-3 and single-author. A2A is the standard every large vendor now
backs, but it is a wire between HTTP-served agents, not a mailbox. None has typed kinds such as question/answer or
dispatch/result as first-class.

Point 2. LangGraph's interrupt-and-resume on a checkpointed thread is exactly the concept and is what the shop
already runs; LangSmith Deployment adds the threads-and-runs service around it at a price and a licence. Temporal
is the strongest durable engine and the only one that also gives a form of point 1 (Signals between workflows),
but it means rewriting graphs as workflows. Microsoft Agent Framework matches LangGraph's capability on another
stack.

Recommendation: adopt for part and build the rest.
- Point 2: keep LangGraph (open source) as the engine: a mailbox thread is a `thread_id`, asking the person is an
  `interrupt()` that sends a question, the person's reply is `Command(resume=...)`. Consider LangSmith Deployment
  only if a hosted threads-and-runs service is wanted; consider Temporal only if durability across crashes and long
  waits outgrows the checkpointer.
- Point 1: build the shop's own mailbox port and first adapter (decision 0162's folder-per-thread,
  file-per-message), since no available product combines typed kinds, cross-CLI agents and usable terms; shape its
  model on A2A's terms (thread = contextId, dispatch states incl. input-required) so an A2A adapter, or a hosted one
  such as AgentMail, can be added behind the same port.
- Borrow: from MCP Agent Mail (design only), Markdown-with-frontmatter messages in git plus a rebuildable FTS index,
  and `ack_required`; from Maildir, write-then-rename and a new/cur split for unread; from Claude Code
  cross-session messaging and agent-inbox, wake per CLI (post to `CLAUDE_CODE_MESSAGING_SOCKET` for Claude Code,
  hooks at session start and between prompts for Codex and OpenCode, polling as the floor); from Agent Protocol,
  the policy names for a message arriving on a busy thread (enqueue, interrupt, rollback); from Gas Town, keeping
  ephemeral nudges out of durable mail.

## If the shop later stays with Python, LangGraph and files in git

The survey is unchanged; the field narrows to: LangGraph OSS for point 2; the own file adapter for point 1, with
Claude Code's inbox socket and per-CLI hooks for wake; A2A's Python SDK only for a later interop adapter. AgentMail,
LangSmith Deployment, Temporal, Gas Town and Microsoft Agent Framework drop out on form; MCP Agent Mail and
agent-inbox drop out on licence and Python version.

## Decisions this asks of the person

1. Whether hosted services are acceptable for the core (AgentMail for mail, LangSmith Deployment for threads), or
   only as optional adapters.
2. Build the mailbox (recommended), or ask MCP Agent Mail's author for written permission and adopt it, or adopt
   Gas Town's orchestration with its mail.
3. Whether the message model follows A2A's terms now, and whether an A2A adapter is wanted.
4. The graph engine for threads: LangGraph (recommended), Temporal, or Microsoft Agent Framework.
5. Search in the first adapter: a scan over files, or a rebuildable FTS index kept out of git.
6. Wake per agent CLI (Claude Code's socket, hooks, polling), and whether Claude Code's cross-session messaging,
   needing `crossSessionInbound: accept` per worker, is the first wake adapter.
7. Where a thread's graph checkpoints live: a local SQLite file out of git, or committed with the messages.

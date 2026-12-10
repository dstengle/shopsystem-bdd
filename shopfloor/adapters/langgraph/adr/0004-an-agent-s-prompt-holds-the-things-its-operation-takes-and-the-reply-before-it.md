# 0004. An agent's prompt holds the things its operation takes and the reply of the node before it

Status: superseded by adapter decision 0009 (i1384). Scope: this adapter only.

## Context

An agent run headless through `claude -p` (adapter decision 0003) knows only its prompt: no dispatch, no transcript
of the run so far. Its operation takes things of the domain model (a task, a review finding), and the graph
transition that reaches its node is taken on the outcome of the node it leaves.

## Decision

The prompt of an agent's node is its own operation's, never one prompt over the run's inputs: the operation, each
referent the operation takes (each parameter naming an object of the domain model) with the object the run binds it
to, and the reply of each node whose transition reaches it, its operation and the outcome the transition is taken on,
with what that node returned. The source the langgraph target writes holds each node's prompt
(`spec_program_prompt`), and the node writes its words from the run's state when it runs.

## Alternatives

- One prompt of the whole run given to every agent: each agent would have to find its own part, and a fan-out's
  node runs could not each be given their own thing.
- The agent reading the run's state from a file: a second channel beside the prompt, and the CLI's isolation would
  have to grant it.

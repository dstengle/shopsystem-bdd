# 0015. An agent is started with its session id, kept in the run log when no final result names one

Status: accepted. Scope: this adapter only. Amends adapter decision 0014.

## Context

Adapter decision 0014 reads an agent's session off its final result, so an agent that timed out or printed no final
result had a null `session` in the run log. Its transcript was then named by no log entry: a batch's measurement, which
gives each agent its role by the session its log entry names (i1474), counted up to an hour of a build as a digression,
in no role.

## Decision

Each agent's node run makes a session id, a UUID, and starts its agent with it, `claude -p --session-id <uuid>`
(`run_agent`). The log entry's `session` is the final result's `session_id`, and the id the agent was started with when
no final result names one. So the `session` of an agent's entry is never null, and a null `session` is a script
command's or the entry node's alone.

This replaces adapter decision 0014's statement that an agent that timed out or printed no final result has a null
`session`; its `tokens` and `permission denials` are null still, and its `cost` 0. The Claude CLI's contract says it
runs the agent in the session given as print#r7, run against the installed claude by its contract.feature.

## Alternatives

- The session found afterwards, by the newest transcript in the context folder's project directory: agents run side by
  side, so it could be another's.
- The output streamed (`stream-json`), whose first event names the session: every reply read another way for one id.

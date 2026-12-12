# 0017. A reply is mended by resuming the session the run log names

Status: accepted. Scope: this adapter only. Amends adapter decision 0015.

## Context

A review's reply that slips from the findings form was asked for again from a fresh reviewer, which pays for the whole
reading again. The batch's lines now have the review mended first: the dispatch that gave the reply replies again in one
turn, told every slip (`reviews.mend`, i1494).

## Decision

The `reviews.mend` node starts `claude -p --resume <session>` in place of `--session-id` (`mended`, `run_agent`), the
session the one the run's log names of its last review node run (`last_session`), its prompt the slips alone. The node
is bound in graph.toml as `reviews.review` is, the same agent, agent tools and agent role, so that what comes before the
new turn is what the session's prompt cache holds. A node setting of `reviews.review` alone is not the mend's: one that
gives the review another agent model is given to `reviews.mend` too.

A mend that ends any other way than done, with no session to resume, an error, no reply or its time over, is failed,
never broken, so that the batch's line has the change reviewed afresh. With no session no agent is started, so the
`session` of that entry is null, where adapter decision 0015 says an agent's never is. The Claude CLI's contract says it
goes on in the session given as print#r10, for its contract.feature to run against the installed claude.

## Alternatives

- The session id handed on in the reviews' replies and next requests: the route, which decides by the lines, would carry
  an id of this adapter's.
- A forked session (`--fork-session`): another id to keep for one transcript.

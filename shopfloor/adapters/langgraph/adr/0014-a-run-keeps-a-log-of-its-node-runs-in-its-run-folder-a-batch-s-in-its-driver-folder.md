# 0014. A run keeps a log of its node runs in its run folder, a batch's run in the batch's driver folder

Status: accepted. Scope: this adapter only. Amends adapter decision 0008.

## Context

A run's final state names each node run with its outcome and cost, but it is printed only when the run ends: a run
killed leaves nothing, a session cannot follow one under way, and no figure says how long a node run took, what
tokens it used or which of its calls were denied. The measurement of a batch run by this adapter (i1474) needs
those by node run. What a run records in the core's own lines is i1386's, undecided; until then the log is this
adapter's.

## Decision

A run appends an entry to `node-runs.jsonl` in its run folder for each node run, one JSON object a line, flushed when
the node run's reply is read and before it is routed (`langgraph_log.log_node_run`, r26-r32), so a run refused, broken
or killed later keeps every node run that ended. Node runs end side by side in threads, so each append is under one
lock. A second run in the same folder appends to the log.

The run folder is `--run-folder`'s; else, for a run whose inputs name a batch, the batch's driver folder
(`<worktrees>/<batch>-driver/`, beside its brief, never committed; `<worktrees>` as the delivery settings name it when
the graph is compiled); else a new temporary folder.

Every entry holds each of these fields:

- `run`: the node run's id, the stem of its reply's file.
- `operation`: the operation, as `implementers.build`.
- `task`: the task its next request names, as `t1`, else null.
- `start`: when it started, in UTC, ISO 8601 with milliseconds.
- `duration`: the seconds from its start until its reply was read, a number, its routing left out.
- `outcome`: as its reply gives it; null for the entry node, which runs nothing.
- `reason`: the first reason its reply gives, else null.
- `cost`: in dollars, a number, 0 for a script command.
- `tokens`: `{"input", "output", "cache read", "cache creation"}`, numbers, the final result's `usage`; null for a
  script command.
- `permission denials`: the final result's `permission_denials`, each `{"tool", "input"}`, `[]` when none; null for a
  script command.
- `session`: the final result's `session_id`, which names the agent's transcript; null for a script command.

An agent that timed out or printed no final result has null `tokens`, `permission denials` and `session`; one whose
final result is an error keeps all three and its cost. The Claude CLI's contract says its final result has them as
print#r6, run against the installed claude by its contract.feature.

## Alternatives

- The final state alone: nothing of a killed run, and nothing to follow while it runs.
- An entry written after the routing: the node run a route refuses, or a kill during the routing, would be lost.
- A log committed with the batch: the entries are this adapter's, not the shop's record, until i1386 is decided.

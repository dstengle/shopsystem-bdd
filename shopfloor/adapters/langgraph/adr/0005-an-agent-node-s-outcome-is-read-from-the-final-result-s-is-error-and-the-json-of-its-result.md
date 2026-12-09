# 0005. An agent node's outcome is read from the final result's is_error and the JSON of its result

Status: accepted. Scope: this adapter only. Supersedes adapter decision 0003.

## Context

Adapter decision 0003 runs an agent's node through `claude -p`, isolated, with the grants graph.toml gives, and reads
the node run's outcome from the last JSON object holding `outcome` in the final result's `result`. It never read the
final result's `is_error`: a run that ended in an error, its `result` the CLI's own message, was `broken` only by
holding no such object, as "no JSON reply", and one whose text happened to hold such an object was taken on it. The
Claude CLI's contract, held at `provider/missingmass.io/shopsystem/claude-cli/2.1.340/` and now run against the
installed claude by the adapter spec's `features/claude-cli.feature` (decision 0187's third rule), says `is_error` is
true or false, that the CLI exits 1 on a final result whose `is_error` is true, and that it exits 0 with `is_error`
false when a tool denied left the agent's work undone, the tool named in `permission_denials`.

## Decision

A node of an agent's operation runs as decision 0003 says: `claude -p <prompt> --output-format json --setting-sources
"" --plugin-dir <plugin> --agent <agent>` in the context folder, with the permission mode and the allowed tools its
node binding in `graph.toml` grants as `--permission-mode` and `--allowedTools`, and nothing else granted. The node
run's outcome is read from the final result, never from the CLI's exit:

- a final result whose `is_error` is true is the node run `broken`, its reason the final result's `result` (its
  `subtype` where there is no `result`), whatever that text holds;
- otherwise the outcome and replied reason are those of the last JSON object holding `outcome` in the final result's
  `result`, and a reply with no such object is the node run `broken`, "no JSON reply";
- standard output that is no JSON is the node run `broken`, naming what the CLI printed.

Its cost is the final result's `total_cost_usd`, kept on a broken run too. The run is stopped with SIGTERM when it
outlasts its timeout, an hour, and is then `broken`, timed out.

## Alternatives

- The CLI's exit: it exits 0 when a denied tool left the work undone, so an exit says nothing of the work.
- Leaving `is_error` out of what the adapter relies on: an error's message would still be read as an agent's reply.

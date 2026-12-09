# 0003. An agent's node prompts its plugin agent through claude -p, isolated, with the grants graph.toml gives

Status: accepted. Scope: this adapter only.

## Context

A graph node of an operation an agent performs (an implementer's build, a reviewer's review) is run by an agent of
the plugin. The Claude CLI, a provider whose contract the adapter spec holds at
`provider/missingmass.io/shopsystem/claude-cli/2.1.340/`, runs one headless with `claude -p`. It has surprised the
adapter: it exits 0 when the run ended in an error, and `--setting-sources ""` drops every permission a settings file
would have granted, so an agent run isolated can use no tool it is not granted (decision 0187: its contract is the one
run against the CLI).

## Decision

A node of an agent's operation runs `claude -p <prompt> --output-format json --setting-sources "" --plugin-dir
<plugin> --agent <agent>` in the context folder: isolated from the person's and the project's settings, the plugin
loaded from its folder and its agent chosen. The permission mode and the allowed tools its node binding in
`graph.toml` grants are passed as `--permission-mode` and `--allowedTools`, and nothing else is granted. The node
run's outcome and replied reason are those of the last JSON object holding `outcome` in the final result's `result`;
its cost is the final result's `total_cost_usd`. A final result that is no JSON, or a reply with no such object, is the
node run `broken`. The run is stopped with SIGTERM when it outlasts its timeout, an hour, and is then `broken`, timed
out.

## Alternatives

- The Agent SDK in the program's process: one dependency more, and the agents are defined for the CLI's plugin form.
- Running agents with the project's settings: the run would depend on whatever the person's settings grant, and a
  node's grants in graph.toml would not be what the agent can do.

# 0009. An agent node is prompted from a template of its operation, with its next request's things and the reply it follows

Status: accepted. Scope: this adapter only. Supersedes adapter decision 0004.

## Context

Adapter decision 0004 gave an agent's node a prompt of its own operation: each referent the operation takes with the
object the run binds it to, and the reply of each node whose transition reaches it. Since decision 0193 no
transition reaches a node: the route command returns a next request, which holds the things its operation takes, and
the node run it follows. The batch workflow's agents (`workflows/batch.js`) are asked in texts of their own per
operation, and a run's agents are to be asked as the workflow's are (i1388).

## Decision

An agent node's prompt is the template of its operation, copied from the batch workflow's texts (`langgraph_prompts`,
i1388), filled with the things the next request it takes holds (the task, the item, the branch, the files, the kept
change, the question), never the run's inputs as a whole, and followed by the reply of the node run whose routing
returned the request, its errors included, so an agent sent back after a refusal reads what was refused. The source
embeds the templates; the node writes the prompt from the request and the reply it was sent with when it runs.

## Alternatives

- One generic prompt naming the operation and the request's things (adapter decision 0004 as built): the agent is
  asked differently from the workflow's agent, so a run's result does not compare with a workflow's.
- The agent reading the run's state from a file: a second channel beside the prompt, and the CLI's isolation would
  have to grant it.

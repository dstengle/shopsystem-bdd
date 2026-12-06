---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-batch-is-driven-by-a-workflow-script-in-place-of-a-driver-agent-the-seed-of-the-execution-graph
kind: design-decision
summary: "A batch is run by plugin/workflows/batch.js through Claude Code's Workflow tool: a deterministic loop over work batch advance that calls a cheap runner agent for each command, the batch-implementer and pr-reviewer types where a subagent is needed and a stronger agent only for a judgement, so no agent re-reads a growing conversation; it is the near-term driver and the first graph b1014's execution engine runs later."
date: 2026-12-06
status: accepted
tier: judgement
source: [quote-185, quote-186]
---

# 0177. A batch is driven by a workflow script in place of a driver agent, the seed of the execution graph

## Context

The person (quote-186): the execution context is necessary for cost and for agent use beyond Claude Code, but a near-term fix should exist: can the driver be a workflow, since that is a script? And (quote-185) shape it and run the trial. The batch driver agents cost $0.66 to $1.59 a batch over 20 to 54 requests (measurements of batch-228 to batch-241, read by agent id), 20-45% of a small batch, from wake-ups that each re-read the driver's conversation, and two batches stalled when a completion notice reached the starting session.

## Decision

plugin/workflows/batch.js loops: a runner agent (cheap model, low effort) runs python3 <scripts>/shop work batch advance <batch> --json from the base checkout and returns its step through a schema; the script branches on the step's instruction: build task dispatches one shopfloor:batch-implementer per running task with parallel(); review change has a shopfloor:pr-reviewer review the brief and a runner write its reply byte for byte to the step's findings file, which advance then concludes with work batch reviewed; fix finding dispatches an implementer per open finding with the Item:/Finding: trailers; a judgement step (fix task, look at failure, park item, abandon batch, a refused finish task) goes to one stronger agent with the step's report; stop returns the pull request and the summary. The skill building-a-batch starts it (the Workflow tool's opt-in is the skill's instruction) after work batch start, with the batch's name as args; the agent driver stays as the fallback where the Workflow tool is missing. The script's steps and branches are the batch graph of decision 0160: when execution exists, the same graph runs there with its agent calls behind a port, so agent runtimes other than Claude Code can serve them.

## Alternatives

Keep the agent driver and close advance's gaps (b1117, b1134): fewer wake-ups but each still re-reads the conversation, and a missed completion notice still stalls a batch. Build b1014's execution engine first: needs messaging and a published contract (b613), several releases away. A Python loop that calls claude -p for each agent: no Workflow tool needed, but the subagent types, resume and progress display would be rebuilt by hand.

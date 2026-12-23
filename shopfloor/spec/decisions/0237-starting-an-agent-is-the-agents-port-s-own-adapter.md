---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/starting-an-agent-is-the-agents-port-s-own-adapter
kind: design-decision
summary: "How an operation of the agents port is carried out by an agent belongs to one adapter of that port, called by the graph runner's LangGraph adapter for every agent node of every graph and by whatever else in the shop runs an agent; the LangGraph adapter starts no agent itself."
date: 2026-12-23
status: accepted
tier: judgement
source: [quote-486, quote-485, quote-230]
by: "the person, 2026-12-23"
---

# 0237. Starting an agent is the agents port's own adapter, which every graph node and every other agent run calls

## Context

The model has one driven port for running a graph, the graph runner, and one for what an agent is asked to do, the agents port, but names no adapter for the agents port: starting an agent was put inside the LangGraph adapter (quote-230). The code that starts Claude is so written apart for the batch graph's nodes, for the conversation graph's nodes and for an agent run for another context, and a change to how an agent is given its input (quote-485) has to be made in each. The person asked for this to be resolved in the model before going further, and chose the adapter of the agents port (quote-486).

## Decision

The agents port has an adapter of its own, the Claude CLI adapter first: it starts a fresh agent run for an operation of the port, gives it its input and reads its outcome. The LangGraph adapter calls it for each agent node of any graph, and so does every other part of the shop that runs an agent. The LangGraph adapter keeps the graph's wiring and running, as decision 0193 says, and starts no agent itself. What is particular to starting an agent on Claude Code is said in the agents adapter's spec, not in the LangGraph adapter's and not in a core line. Another coding agent is another adapter of the same port.

## Alternatives

Keep starting an agent inside the LangGraph adapter and move the agent run for another context into a graph, so that it too goes through the graph runner: not chosen by the person, and it ties how an agent is started to how a graph is run. An agent orchestration service with a work port and a management port (i1258): stays deferred (quote-230) until an adapter needs a pool, health checks or MCP.

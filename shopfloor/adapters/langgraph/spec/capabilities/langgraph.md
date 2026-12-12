---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/langgraph
kind: capability
title: The LangGraph adapter
narrator: the specification service
group: service
module: graph-runner
specifies: service graph runner
language: codified-2
retired: [r4, r5, r8, r9, r10, r11, r12, r13]
---

# The LangGraph adapter

## Purpose

How the LangGraph adapter answers the graph runner port's run with LangGraph, the Claude CLI and the shop's own
commands: a graph run as a LangGraph state graph of wiring only (adapter decision 0008), a node for each operation.
A node run that takes a next request calls the command its graph node is bound to in the graph adapter contract,
`graph.toml`, or prompts its plugin agent with the template of its operation, filled with the next request's things,
and the reply the request follows (adapter decision 0009); the contract holds the node bindings and nothing read
(adapter decision 0010). Each node run's outcome and cost are read from what the command or the agent replies, and
each node run is routed by the shop's route command, `work batch route` of the batches service (decision 0193): a
next request carrying a thing beyond the run's own is sent with the reply it follows, the next requests naming only
the run's own things are one node run, an exit node it returns sets the run's outcome, its refusal refuses the run,
and a command's `bad usage` fails the run as broken, never routed. A run reads nothing and evaluates no condition
(i1383, i1384).

A plugin agent is held to the form of its reply by its own run (adapter decision 0016): it is prompted with the reply
schema of its operation, its outcome, its reason and its question, and the prose it writes is kept in its node run as
its report. The reviewer's reply is the findings form, held to no schema (r33, r34).

A run keeps a log of its node runs (adapter decisions 0014 and 0015): `node-runs.jsonl` in the run folder, the batch's driver
folder for a run of a batch, an entry for each node run as soon as its reply is read and before it is routed, so a run
refused or stopped later keeps every node run that ended (r26-r32).

## Behaviour

### [g1] A run compiles a state graph of the graph
- [r1] When the specification service runs a graph, the graph runner shall compile a state graph of the graph.

### [g2] A state graph compiled is invoked
- [r2] When LangGraph completes the request to compile a state graph, the graph runner shall invoke the state graph.

### [g3] A state graph invoked keeps the node runs of the graph
- [r3] When LangGraph completes the request to invoke a state graph of a graph, the graph runner shall keep every node run of the graph.

### [g6] The outcome a command's envelope names is the node run's outcome
- [r6] When the shop completes the request to call a command and returns an envelope, the graph runner shall keep a node run that has the operation outcome of the envelope.

### [g7] The outcome and the cost of the Claude CLI's final result are the node run's
- [r7] When the Claude CLI completes the request to prompt a plugin agent and returns a final result, the graph runner shall keep a node run that has the operation outcome of the final result and the cost of the final result.

### [g14] Each node run is routed by the route command
- [r14] When the graph runner keeps a node run, the graph runner shall route the node run.

### [g15] A next request that carries a thing beyond the run's own is sent, with the reply it follows
- [r15] When the shop completes the request to route a node run and returns a next request that carries a shared referent, the graph runner shall send the next request.

### [g16] An exit node the route returns sets the run's outcome
- [r16] When the shop completes the request to route a node run and returns an exit node, the graph runner shall return the operation outcome of the exit node.

### [g17] A command's bad usage fails the run as broken, never routed
- [r17] When the shop completes the request to call a command and returns an envelope that has the `bad usage` error, the graph runner shall fail the request.

### [g18] A node run the route refuses refuses the run
- [r18] If the shop refuses the request to route a node run with an error, then the graph runner shall refuse the request.

### [g19] A next request sent is a node run kept
- [r19] When LangGraph completes the request to send a next request, the graph runner shall keep a node run.

### [g20] A node run of a service's operation calls the command its graph node is bound to
- [r20] While a node run of a graph node takes a next request and the graph node has a command, when the specification service runs a graph that has the node run, the graph runner shall call the command.

### [g21] A node run of an agent's operation prompts its plugin agent with the template of its operation, the next request and the reply it follows
- [r21] While a node run of a graph node takes a next request that follows a reply and the graph node has a plugin agent and the graph node has an operation that has a template, when the specification service runs a graph that has the node run, the graph runner shall prompt the plugin agent with the template and the next request and the reply.

### [g22] The next requests that carry nothing beyond the run's own are one node run
- [r22] When the shop completes the request to route a node run and returns a next request that carries no shared referent, the graph runner shall keep a node run that takes the next request.

### [g23] A task's next node run starts as soon as its own node run returns, while another node run still runs
- [r23] While a graph has a node run that has no operation outcome, when the shop completes the request to route another node run of the graph and returns a next request that carries a shared referent, the graph runner shall keep a node run that takes the next request.

### [g24] An agent's node run is prompted with the project instructions of its context, its grants still its node's
- [r24] While a node run of a graph node takes a next request and the graph node has a plugin agent and the context folder has project instructions, when the specification service runs a graph that has the node run, the graph runner shall prompt the plugin agent with the project instructions.

### [g25] An agent's node run starts with no session-start text
- [r25] While a node run of a graph node takes a next request and the graph node has a plugin agent, when the specification service runs a graph that has the node run, the graph runner shall prompt the plugin agent without a session-start text.

### [g26] A node run's operation and outcome are kept in the run log
- [r26] While a graph has a run log and the graph holds a graph node that has an operation, when the graph runner keeps a node run of the graph node, the graph runner shall keep a log entry in the run log that has the operation and the operation outcome of the node run.

### [g27] When a node run started and how long it ran are kept in the run log
- [r27] While a graph has a run log, when the graph runner keeps a node run of the graph, the graph runner shall keep a log entry in the run log that has the start time of the node run and the duration of the node run.

### [g28] The thing a node run is about, as its task, is kept in the run log
- [r28] While a graph has a run log and a node run of the graph takes a next request that carries a shared referent, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the shared referent.

### [g29] Why a node run was refused is kept in the run log
- [r29] While a graph has a run log and a node run of the graph has a refusal reason, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the refusal reason.

### [g30] What a node run cost is kept in the run log
- [r30] While a graph has a run log and a node run of the graph has a cost, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the cost.

### [g31] An agent's session and tokens are kept in the run log
- [r31] While a graph has a run log and a node run of the graph has a session id, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the session id and the token usage of the node run.

### [g32] An agent's permission denials are kept in the run log
- [r32] While a graph has a run log and a node run of the graph has permission denials, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the permission denials.

### [g33] An agent's node run is prompted with the reply schema of its operation
- [r33] While a node run of a graph node takes a next request and the graph node has a plugin agent and the graph node has an operation that has a reply schema, when the specification service runs a graph that has the node run, the graph runner shall prompt the plugin agent with the reply schema.

### [g34] The prose an agent replies with is kept in its node run
- [r34] When the Claude CLI completes the request to prompt a plugin agent and returns a final result that has a report, the graph runner shall keep a node run that has the report.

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

### [r1] A run compiles a state graph of the graph
When the specification service runs a graph, the graph runner shall compile a state graph of the graph.

### [r2] A state graph compiled is invoked
When LangGraph completes the request to compile a state graph, the graph runner shall invoke the state graph.

### [r3] A state graph invoked keeps the node runs of the graph
When LangGraph completes the request to invoke a state graph of a graph, the graph runner shall keep every node run of the graph.

### [r6] The outcome a command's envelope names is the node run's outcome
When the shop completes the request to call a command and returns an envelope, the graph runner shall keep a node run that has the operation outcome of the envelope.

### [r7] The outcome and the cost of the Claude CLI's final result are the node run's
When the Claude CLI completes the request to prompt a plugin agent and returns a final result, the graph runner shall keep a node run that has the operation outcome of the final result and the cost of the final result.

### [r14] Each node run is routed by the route command
When the graph runner keeps a node run, the graph runner shall route the node run.

### [r15] A next request that carries a thing beyond the run's own is sent, with the reply it follows
When the shop completes the request to route a node run and returns a next request that carries a shared referent, the graph runner shall send the next request.

### [r16] An exit node the route returns sets the run's outcome
When the shop completes the request to route a node run and returns an exit node, the graph runner shall return the operation outcome of the exit node.

### [r17] A command's bad usage fails the run as broken, never routed
When the shop completes the request to call a command and returns an envelope that has the `bad usage` error, the graph runner shall fail the request.

### [r18] A node run the route refuses refuses the run
If the shop refuses the request to route a node run with an error, then the graph runner shall refuse the request.

### [r19] A next request sent is a node run kept
When LangGraph completes the request to send a next request, the graph runner shall keep a node run.

### [r20] A node run of a service's operation calls the command its graph node is bound to
While a node run of a graph node takes a next request and the graph node has a command, when the specification service runs a graph that has the node run, the graph runner shall call the command.

### [r21] A node run of an agent's operation prompts its plugin agent with the template of its operation, the next request and the reply it follows
While a node run of a graph node takes a next request that follows a reply and the graph node has a plugin agent and the graph node has an operation that has a template, when the specification service runs a graph that has the node run, the graph runner shall prompt the plugin agent with the template and the next request and the reply.

### [r22] The next requests that carry nothing beyond the run's own are one node run
When the shop completes the request to route a node run and returns a next request that carries no shared referent, the graph runner shall keep a node run that takes the next request.

### [r23] A task's next node run starts as soon as its own node run returns, while another node run still runs
While a graph has a node run that has no operation outcome, when the shop completes the request to route another node run of the graph and returns a next request that carries a shared referent, the graph runner shall keep a node run that takes the next request.

### [r24] An agent's node run is prompted with the project instructions of its context, its grants still its node's
While a node run of a graph node takes a next request and the graph node has a plugin agent and the context folder has project instructions, when the specification service runs a graph that has the node run, the graph runner shall prompt the plugin agent with the project instructions.

### [r25] An agent's node run starts with no session-start text
While a node run of a graph node takes a next request and the graph node has a plugin agent, when the specification service runs a graph that has the node run, the graph runner shall prompt the plugin agent without a session-start text.

### [r26] A node run's operation and outcome are kept in the run log
While a graph has a run log and the graph holds a graph node that has an operation, when the graph runner keeps a node run of the graph node, the graph runner shall keep a log entry in the run log that has the operation and the operation outcome of the node run.

### [r27] When a node run started and how long it ran are kept in the run log
While a graph has a run log, when the graph runner keeps a node run of the graph, the graph runner shall keep a log entry in the run log that has the start time of the node run and the duration of the node run.

### [r28] The thing a node run is about, as its task, is kept in the run log
While a graph has a run log and a node run of the graph takes a next request that carries a shared referent, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the shared referent.

### [r29] Why a node run was refused is kept in the run log
While a graph has a run log and a node run of the graph has a refusal reason, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the refusal reason.

### [r30] What a node run cost is kept in the run log
While a graph has a run log and a node run of the graph has a cost, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the cost.

### [r31] An agent's session and tokens are kept in the run log
While a graph has a run log and a node run of the graph has a session id, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the session id and the token usage of the node run.

### [r32] An agent's permission denials are kept in the run log
While a graph has a run log and a node run of the graph has permission denials, when the graph runner keeps the node run, the graph runner shall keep a log entry in the run log that has the permission denials.

### [r33] An agent's node run is prompted with the reply schema of its operation
While a node run of a graph node takes a next request and the graph node has a plugin agent and the graph node has an operation that has a reply schema, when the specification service runs a graph that has the node run, the graph runner shall prompt the plugin agent with the reply schema.

### [r34] The prose an agent replies with is kept in its node run
When the Claude CLI completes the request to prompt a plugin agent and returns a final result that has a report, the graph runner shall keep a node run that has the report.

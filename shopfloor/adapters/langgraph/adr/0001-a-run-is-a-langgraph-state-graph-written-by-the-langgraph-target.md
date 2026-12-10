# 0001. A run is a LangGraph state graph, written by the langgraph target and run with python3

Status: superseded by adapter decision 0008 (i1384). Scope: this adapter only.

## Context

The graph runner port asks for one operation, run: a graph taken from the request of its entry node's operation,
each graph transition taken on the outcome, the refusal reason or the condition of its node's run, a fan-out run once
for each thing, and the run refused naming the node runs already done with their outcome and cost (decision 0189).
LangGraph, a provider whose contract the adapter spec holds at `provider/missingmass.io/shopsystem/langgraph/1.3.0/`,
builds such a graph as a state graph: a node for each graph node, the routes between them as conditional edges, and
`Send` for a fan-out. The core's compile targets are the gherkin and the graph target; nothing of the core writes a
runnable form.

## Decision

A run is a LangGraph state graph. Its source is written by `spec compile --target langgraph`, a target this adapter
adds to the compiler, from the graph the graph target compiles and the graph adapter contract,
`spec/adapters/graph.toml`, beside `cli.toml`: a node added with `StateGraph.add_node` for each graph node, its
transitions as one route added with `StateGraph.add_conditional_edges`, a fan-out's node runs as one `Send` for each
read object, and the graph compiled with `StateGraph.compile`. The source embeds what runs a node and imports no module
of the plugin, so it runs with `python3 <file> [--inputs <json>] [--arguments <json>]` and prints its final state as
JSON: every node run with its outcome and cost, and a refusal with the reason and the node runs already done. The
code is `plugin/scripts/spec_program*.py` as it is. LangGraph's contract is described and not run: the library has
not surprised the adapter.

## Alternatives

- A runner of the shop's own, a loop over the graph's nodes: no dependency, but it restates what LangGraph keeps
  (state, routing, fan-out) and the experiment this adapter serves compares a LangGraph run.
- `spec compile` running the graph itself rather than writing a source: nothing to read or keep of the run's shape,
  and the compiler would reach the Claude CLI.

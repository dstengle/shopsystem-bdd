---
id: bounded-context/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph
kind: adapter
title: the LangGraph adapter
language: codified-2
imports: [request]
realises: [graph-runner#r18, graph-runner#r19, graph-runner#r20, graph-runner#r21, graph-runner#r22, graph-runner#r23]
providers: [bounded-context/missingmass.io/shopsystem/langgraph@1.3.0, bounded-context/missingmass.io/shopsystem/claude-cli@2.1.340, bounded-context/missingmass.io/shopsystem/shopsystem-bdd@0.62.0]
uses:
  - graph runner.run → langgraph.compile
  - graph runner.run → langgraph.invoke
  - graph runner.run → claude-cli.print
  - graph runner.run → shop.request
  - graph runner.run → shop.route
  - graph runner.run → langgraph.send
---

# the LangGraph adapter

## Purpose

The adapter that answers the graph runner port of shopsystem-bdd with LangGraph, the Claude CLI and the shop's own
commands (decision 0189): a graph is run as a LangGraph state graph, the source the langgraph target of `spec compile`
writes, run with `python3`; a node of a service's operation runs the command `spec/adapters/cli.toml` binds the
operation to, a node of an agent's operation runs the plugin agent headless through `claude -p`, and each node run's
outcome and cost are read from the command's envelope or the Claude CLI's final result. Each node run is routed by
the route command of the graph's service, which decides every next request: a run reads nothing and evaluates no
condition (decision 0193). What runs each node is the graph adapter contract, `spec/adapters/graph.toml` of the
context compiled, beside its `cli.toml` (none on shopsystem-bdd's `main`): its `[nodes]`, each a command or a plugin
agent with the grants of its `claude -p`, and nothing read, and what the langgraph target refuses, are adapter
decision 0010; a run as wiring over the route command is adapter decision 0008, an agent's prompt adapter decision
0009.

## Providers

Each provider's contract is held under `provider/`, written from this adapter's side only (decision 0187):

- LangGraph 1.3.0, the version installed, a framework with no published standard behind it: described, not run.
- The Claude CLI at the version installed, 2.1.340: unstandardised and it has surprised us (exit 0 without success,
  permissions dropped with `--setting-sources ""`), so its contract is the one to run against the CLI.
- The shop's own commands, shopsystem-bdd itself at the plugin's version, 0.62.0: each operation's command as
  `spec/adapters/cli.toml` binds it, its envelope's outcome read under `--json`, exit 0 whatever the outcome (decision
  0156), and the route command (`shop.route`) of the graph's service, its envelope's content the next requests and
  the exit node of a node run. Written by hand from cli.toml: `spec obtain` obtains a contract of an upstream only.

LangGraph and the Claude CLI are kept under the product's id until a third-party provider has an id of its own.

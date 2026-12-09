---
id: bounded-context/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph
kind: adapter
title: the LangGraph adapter
language: codified-2
imports: [request]
realises: [graph-runner#r1, graph-runner#r2, graph-runner#r3, graph-runner#r4, graph-runner#r5, graph-runner#r6, graph-runner#r7, graph-runner#r8, graph-runner#r9, graph-runner#r10]
providers: [bounded-context/missingmass.io/shopsystem/langgraph@1.3.0, bounded-context/missingmass.io/shopsystem/claude-cli@2.1.340, bounded-context/missingmass.io/shopsystem/shopsystem-bdd@0.62.0]
uses:
  - graph runner.run → langgraph.compile
  - graph runner.run → langgraph.invoke
  - graph runner.run → claude-cli.print
  - graph runner.run → shop.request
---

# the LangGraph adapter

## Purpose

The adapter that answers the graph runner port of shopsystem-bdd with LangGraph, the Claude CLI and the shop's own
commands (decision 0189): a graph is run as a LangGraph state graph, the source the langgraph target of `spec compile`
writes, run with `python3`; a node of a service's operation runs the command `spec/adapters/cli.toml` binds the
operation to, a node of an agent's operation runs the plugin agent headless through `claude -p`, and each node run's
outcome and cost are read from the command's envelope or the Claude CLI's final result.

## Providers

Each provider's contract is held under `provider/`, written from this adapter's side only (decision 0187):

- LangGraph 1.3.0, the version installed, a framework with no published standard behind it: described, not run.
- The Claude CLI at the version installed, 2.1.340: unstandardised and it has surprised us (exit 0 without success,
  permissions dropped with `--setting-sources ""`), so its contract is the one to run against the CLI.
- The shop's own commands, shopsystem-bdd itself at the plugin's version, 0.62.0: each operation's command as
  `spec/adapters/cli.toml` binds it, its envelope's outcome read under `--json`, exit 0 whatever the outcome (decision
  0156). Written by hand from cli.toml: `spec obtain` obtains a contract of an upstream only.

LangGraph and the Claude CLI are kept under the product's id until a third-party provider has an id of its own.

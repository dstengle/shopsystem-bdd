---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/running-an-operation-s-graph-is-a-driven-port-and-how-it-is-run-is-the-langgraph-adapter-spec-s
kind: design-decision
summary: "The graphs lines say what a run of an operation's graph does in the model's words, through a driven port, the graph runner; the langgraph target, what runs a node, an agent's prompt, how a condition's things are read and graph.toml are the LangGraph adapter spec's."
date: 2026-12-09
status: superseded
tier: judgement
source: [quote-237, quote-238, quote-239]
---

# 0189. Running an operation's graph is a driven port, and how it is run is the LangGraph adapter spec's

## Context

The graphs capability's lines r27-r64, written by batches 292-303 for epic-2's compiled batch graph, say what a compiled execution graph does in a target's and a runtime's words: the langgraph target, a program and its runtime, node bindings to script commands and plugin agents, a permission mode and allowed tools of claude -p, a read binding's reply path, and `work batch status --json` in given data. The person saw command and program terminology binding the requirements to the implementation (quote-237) and asked whether these facts had no other home or the specification writing got sloppy (quote-238). Reading each line: the model had no port that runs an operation's graph, so what a run does (takes a transition on an outcome, a reason or a condition of the thing its request names, fans out over things, forwards a thing, keeps each step's outcome and cost, refuses with what already ran) was written against the only runner there was, the LangGraph program. Everything else had a home already, the adapter spec of decisions 0123, 0135, 0124 and 0187 with its realisation lines and adapter decisions, which had never been used until the notes example's file store.

## Decision

Running an operation's graph is a driven port of the core, the graph runner, with one operation, run, whose request names the graph and the thing it acts on. Its lines say, in the model's words only, what a run does: the graph node whose operation it requests next, on the operation outcome, the replied reason and the precondition of a graph transition over the thing the run's request names; one node run for each thing a fan-out ranges over; the thing a forwarding transition passes on; that a run keeps each node run with its outcome and cost; and the refusals of a run with the node runs already kept. Compiling with the graph target stays the specification service's.

How a graph is run is the LangGraph adapter's, an adapter spec nested in this context (0135, adapters/langgraph/) whose providers are LangGraph, the Claude CLI and the shop's own commands, each contract written from the adapter's side (0187): writing the state graph (the langgraph target, which the adapter adds to the compiler; the core's compile targets are the gherkin and the graph target), what runs a node (a command as the CLI adapter contract binds its operation, a plugin agent through claude -p with its permission mode and allowed tools), the prompt an agent is given, how a condition's things are read (a read binding's command, the run's thing passed to it, its reply path), and the graph adapter contract, spec/adapters/graph.toml beside cli.toml, whose form and words are the adapter spec's.

The test for a graphs line: a fact that would change if LangGraph were replaced by another runner, or claude -p by another way of starting an agent, is the adapter's; a fact every runner must keep is a port line. No graphs line names a compile target product, a runtime, a command, an agent, a CLI option or a binding.

## Alternatives

- Keep the runnable form as a core compile target under a neutral name (the runnable target, a runnable graph): it keeps the CLI's --target langgraph in the model, but the lines would still say what a compiled artifact holds rather than what a run does.
- Leave the runtime's facts as requirement lines and keep only the product names out: the lines would still bind the core to one way of running a graph (bindings, prompts, reads) that 0124 puts in adapter decisions.
- Write the run's behaviour into each graph's own member lines only (batches r259-r285) and no port: a second graph would have to restate how outcomes, conditions and fan-outs are taken, and nothing would say a run keeps each step's outcome and cost.

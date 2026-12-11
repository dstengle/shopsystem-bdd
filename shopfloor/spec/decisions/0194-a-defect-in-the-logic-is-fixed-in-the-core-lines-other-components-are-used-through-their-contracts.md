---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-defect-in-the-logic-is-fixed-in-the-core-lines-other-components-are-used-through-their-contracts
kind: design-decision
summary: "A defect any adapter finds in the system's logic is fixed in the core lines, and an adapter uses another component only through that component's contract."
date: 2026-12-11
status: accepted
tier: judgement
source: [quote-261]
---

# 0194. A defect in the logic is fixed in the core lines; other components are used through their contracts

## Context

i1265 runs 3-9 ran batches.run through the LangGraph adapter beside the usual batch workflow. Most defects they found were in the logic every way of running batches relies on (what a refused submit keeps, how a changelog is gathered, which tests a finish runs), left implicit while a session or an agent absorbed them; a few were in the use of another component (an agent runtime's tool grants and prompts). The code is meant to run as a CLI, a library or an MCP server alike, so neither kind of fix belongs to one adapter (quote-261).

## Decision

A defect any adapter finds in the system's logic is fixed in the core lines and in the core that holds them, never in that adapter, so every adapter gets the fix. An adapter uses another component (the core through its ports, an agent runtime, a store) only through that component's contract, and a defect in that use is fixed in the contract or in the adapter that holds it. Command keeps its hexagonal sense, one specific request through a port, and never names a CLI program's invocation.

---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/an-execution-graph-s-transition-is-a-requirement-line-whose-trigger-is-a-node-s-reply-and-whose-response-requests-the-next-port
kind: design-decision
summary: "A graph's transition is written as one line: its trigger the reply of a port's operation (completes, returns, refuses), its response a request of the next port's operation with the inputs it sends, a reply's output tied to the next input by a state relation; business state appears only as a While where a branch depends on it, and where a run stands, round caps and stops are the execution context's, never a line's."
date: 2026-12-07
status: accepted
tier: judgement
---

# 0186. An execution graph's transition is a requirement line whose trigger is a node's reply and whose response requests the next port

## Decision

In epic-2 (quote-210 to quote-213) the person asked whether graph traversal can be represented as triggers and changes, with the graph as nodes and transitions that send new inputs and produce new outputs, not execution tracking on the batch. A node is an operation of a port. A transition is one requirement line: its trigger is the reply of a node's operation (When the S completes, returns or refuses the request to V a K), its response requests the next node's operation with the inputs it sends (shall V the K with P), and what the reply returned is tied to the next request's input by a state relation of the model (a review that answers the request). Business state appears only as a While, where a branch depends on it (every task of the batch is done); the batch's status stays coarse. Where a run stands (requests in flight, joins over replies, the order in which overlapping steps are taken, round caps, a stop after identical steps) is kept by the execution context and is never written as a line. The router form of today's advance lines (when the driver advances the batch, return a batch step whose instruction is X) stays the working router until a compiled graph replaces it. The constructs this form still lacks (a guard on the replied request, a refusal's reason in a reply trigger, a parameterless response read as a request, a fan-out of requests with parameters) are items of epic-2.

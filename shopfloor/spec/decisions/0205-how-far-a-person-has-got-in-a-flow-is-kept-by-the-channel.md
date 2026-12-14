---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/how-far-a-person-has-got-in-a-flow-is-kept-by-the-channel
kind: design-decision
summary: "A flow's progress is each channel's own; a task begun in one channel is not carried on in another."
date: 2026-12-14
status: accepted
tier: judgement
source: [quote-309]
---

# 0205. How far a person has got in a flow is kept by the channel

## Context

A front-end is one of several channels a product may have (epic-17); the question was whether a person may start in one and finish in another.

## Decision

How far a person has got in a flow is kept by the channel they are in, the web, a terminal, a chat or a voice interface. The product states the flow and keeps no progress of it, and no channel takes up a task begun in another. What a step changed in a bounded context is that context's, as ever, and seen from every channel.

## Alternatives

Progress kept outside every channel, so a task crosses them: more to build and to keep in step, for a need nobody has now.

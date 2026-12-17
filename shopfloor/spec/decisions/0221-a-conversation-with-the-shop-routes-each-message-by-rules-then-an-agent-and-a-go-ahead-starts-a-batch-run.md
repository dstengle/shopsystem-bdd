---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/a-conversation-with-the-shop-routes-each-message-by-rules-then-an-agent-and-a-go-ahead-starts-a-batch-run
kind: design-decision
summary: "The shop's conversation graph routes each message by rules for the clear cases and an agent's judgement for the rest, and only its build node starts a batch run, on an explicit ask to build or on a go-ahead to a proposal that names building, never driving or merging one."
date: 2026-12-17
status: accepted
tier: judgement
---

# 0221. A conversation with the shop routes each message by rules then an agent, and a go-ahead starts a batch run

## Context

Item i1719: the conversation graph shop.converse is one answer node. Mining 538 of the person's messages across 30 sessions found design conversation about 40% of them and 365 of 383 batches started by the session's own loop, not a reply. On 2026-12-17 the person chose, of the options put to them, 'Go ahead starts it' (a go-ahead may start a batch run) and 'Rules, then agent' (routing).

## Decision

The conversation graph's first step routes each message to one node: rules on the message and the thread's open question route the clear cases, and an agent judges the rest. Only the build node may start a batch run (shop work batch start handed to its driving graph); no node drives, advances or merges a batch. A go-ahead replying to a proposal that names building starts the batch run, as an explicit ask to build does.

## Alternatives

A mechanical classifier alone (cheap, but the mining's rules agreed with a careful reading about 85% of the time); an agent alone (each message pays an LLM call); only an explicit 'build it' starts a batch (the person chose a go-ahead suffices).

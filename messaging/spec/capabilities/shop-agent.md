---
id: capability/missingmass.io/shopsystem/messaging/shop-agent
kind: capability
title: Shop agent
narrator: the person
group: service
module: shop-agent
specifies: service shop agent
language: codified-2
retired: []
unbuilt: [r1]
---

# Shop agent

## Purpose
The shop's agent, reached through a driven port: given a message of a conversation with the shop, it answers the message in a fresh agent run in the shop's repository with a handoff of the conversation, whichever adapter runs it, Claude Code run headless the first.

## Behaviour
### [g1] The shop agent answers a message of a conversation with the shop in a fresh agent run in the shop's repository, given a handoff of the conversation and the message
- [r1] When the runs service answers the last message of a conversation with the shop through the shop agent, the shop agent shall keep an agent run in the repository of the shop that holds a handoff of the conversation, keep the last message in the agent run and return an answer that follows the last message.
Relied on by: runs#r21


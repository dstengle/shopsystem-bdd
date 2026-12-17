---
id: module/missingmass.io/shopsystem/messaging/shop-agent
kind: port
imports: [conversations]
---

# Shop agent

## Purpose

The shop's agent, reached through a driven port: given a message of a conversation with the shop, it answers the message in a fresh agent run in the shop's repository with a handoff of the conversation, whichever adapter runs it, Claude Code run headless the first.

```model
service shop agent
  operation answer(message, handoff)  outcomes: done → the answer
```

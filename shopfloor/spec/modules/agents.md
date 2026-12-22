---
id: module/missingmass.io/shopsystem/shopsystem-bdd/agents
kind: port
imports: [execution, specification, tracking, upgrades, transactions]
---

# Agents

## Purpose

The agents a batch dispatches, reached through a driven port: an implementer that builds a task with the batch brief or repairs a task whose finish was refused, whichever adapter dispatches it.

```model
service implementers
  operation build(task, batch brief) by the driver  outcomes: done → the kept change | failed | refused: open question
  operation repair(task, file, branch, kept change, scenario, failure, refused finish, batch brief, answer, test) by the driver  outcomes: done → the fix | failed | refused: open question
  operation correct(review finding, answer) by the driver  outcomes: done → the fix | failed | refused: open question

service designers
  operation design(transaction)  outcomes: done → the design-decision | failed
  operation design slice(slice)  outcomes: done → the design-decision | failed

service shapers
  operation shape(transaction, design-decision)  outcomes: done → every item | failed
  operation remedy(item)  outcomes: done → the item | failed

service shop agent
  operation answer(conversation message, conversation handoff)  outcomes: done → the conversation answer | failed
  operation judge(conversation message, conversation handoff)  outcomes: done → the conversation route | failed
  operation shape items(conversation message, conversation handoff)  outcomes: done → the conversation answer | failed
  operation pick items(conversation message, conversation handoff)  outcomes: done → every item | failed | refused: question

service settlers
  operation settle(open question) by the driver  outcomes: done → the answer | failed | refused: prior change, answer for the person to give, uncommitted change in a dependent workspace, settler ending with no outcome, refusal with no reason
```

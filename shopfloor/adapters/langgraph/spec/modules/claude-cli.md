---
id: module/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/claude-cli
kind: port
imports: [graph-runner]
---

# The Claude CLI

## Purpose

The Claude CLI as the LangGraph adapter asks it, restated from its contract: a plugin agent prompted headless and the
final result it replies with, the agent prompted with the project instructions of the context folder it runs in.

```model
object plugin agent

object project instructions

object context folder
  relations: has → project instructions (one)

object final result
  relations: has → operation outcome (one)
  relations: has → cost (one)

service claude-cli
  operation print(plugin agent, template, next request, reply, project instructions)  outcomes: returned → a final result
```

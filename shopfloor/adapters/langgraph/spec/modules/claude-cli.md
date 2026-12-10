---
id: module/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/claude-cli
kind: port
imports: [graph-runner]
---

# The Claude CLI

## Purpose

The Claude CLI as the LangGraph adapter asks it, restated from its contract: a plugin agent prompted headless and the
final result it replies with.

```model
object plugin agent

object final result
  relations: has → operation outcome (one)
  relations: has → cost (one)

service claude-cli
  operation print(plugin agent, template, next request, reply)  outcomes: returned → a final result
```

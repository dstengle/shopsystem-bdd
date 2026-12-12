---
id: module/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/claude-cli
kind: port
imports: [graph-runner]
---

# The Claude CLI

## Purpose

The Claude CLI as the LangGraph adapter asks it, restated from its contract: a plugin agent prompted headless and the
final result it replies with, the agent prompted with the project instructions of the context folder it runs in and
without the session-start text the plugin's hooks would add, in the session whose id it is given, its reply held to the
reply schema it is given.

```model
object plugin agent

object project instructions

object session-start text

object context folder
  relations: has → project instructions (one)

object final result
  relations: has → operation outcome (one)
  relations: has → cost (one)
  relations: has → session id (one)
  relations: has → token usage (one)
  relations: has → permission denials (one)
  relations: has → report (one, optional)

object reply schema

object report

object session id

object token usage

object permission denials

service claude-cli
  operation print(plugin agent, template, next request, reply, project instructions, session-start text, session id, reply schema)  outcomes: returned → a final result
```

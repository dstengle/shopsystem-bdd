---
id: module/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/shop
kind: port
imports: [graph-runner]
---

# The shop's commands

## Purpose

The shop's own commands as the LangGraph adapter asks them, restated from its contract: a command run with `--json`
and the envelope it replies with.

```model
object command

object envelope
  relations: has → operation outcome (one)
  relations: has → error (many)

object error

service shop
  operation request(command)  outcomes: returned → an envelope
  operation read(read binding, shared referent)  outcomes: returned → an envelope | refused: error
  operation route(node run)  outcomes: returned → every next request and the exit node | refused: error
```

---
id: module/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/graph-runner
kind: module
imports: [langgraph, claude-cli, shop]
---

# Graph runner

## Purpose

The graph runner port of shopsystem-bdd, as the LangGraph adapter reads it from its parent's spec: the operation it
answers and the things a run keeps.

```model
object graph
  relations: holds → graph node (many)
  relations: has → node run (many)
  relations: has → run log (one)

object graph node
  relations: has → node run (many)
  relations: has → command | plugin agent (one)
  relations: has → operation (one)

object node run
  relations: for → graph node (one)
  relations: takes → next request (many)
  relations: has → operation outcome (one)
  relations: has → cost (one)
  relations: has → next request (many)
  relations: has → exit node (one, optional)
  relations: has → start time (one)
  relations: has → duration (one)
  relations: has → refusal reason (one, optional)
  relations: has → session id (one, optional)
  relations: has → token usage (one, optional)
  relations: has → permission denials (one, optional)
  relations: has → report (one, optional)

object run log
  relations: holds → log entry (many)

object log entry
  relations: for → node run (one)
  relations: has → operation (one)
  relations: has → start time (one)
  relations: has → duration (one)
  relations: has → operation outcome (one)
  relations: has → cost (one)
  relations: has → shared referent (many)
  relations: has → refusal reason (one, optional)
  relations: has → session id (one, optional)
  relations: has → token usage (one, optional)
  relations: has → permission denials (one, optional)

object next request
  relations: carries → shared referent (many)
  relations: follows → reply (one)

object operation
  relations: has → template (one)
  relations: has → reply schema (one, optional)

object template

object reply

object exit node
  relations: has → operation outcome (one)

object operation outcome

object cost

object start time

object duration

object refusal reason

object shared referent

service specification

service graph runner
  operation run(graph, shared referent)  outcomes: done
```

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
  relations: holds → read binding (many)
  relations: has → node run (many)

object graph node
  relations: has → node run (many)
  relations: has → command | plugin agent (one)

object node run
  relations: for → graph node (one)
  relations: has → operation outcome (one)
  relations: has → cost (one)
  relations: has → next request (many)
  relations: has → exit node (one, optional)

object next request
  relations: carries → shared referent (many)

object exit node
  relations: has → operation outcome (one)

object operation outcome

object cost

object shared referent

object read binding
  relations: has → reply path (one)
  relations: takes → shared referent (many)
  relations: supplies → model attribute (many)

object reply path
  relations: holds → read object (many)

object read object
  relations: has → model attribute (many)

object model attribute

object trigger referent

service specification

service graph runner
  operation run(graph, shared referent, trigger referent)  outcomes: done
```

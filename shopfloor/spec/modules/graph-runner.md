---
id: module/missingmass.io/shopsystem/shopsystem-bdd/graph-runner
kind: port
imports: [specification, tracking, measurement, analysis, execution, upgrades]
---

# Graph runner

## Purpose

An operation's graph run through a driven port, the graph runner: from the request of its entry node's operation, a graph transition taken on the outcome, the refusal reason or the condition of the thing the run's request names, the things a fan-out ranges over and a forwarded thing taken on, and a run refused naming each node run already done with its outcome and cost.

```model
service graph runner
  operation run(graph, shared referent)  outcomes: returned → the operation outcome | refused: shared referent the request does not name | refused: graph node outcome no graph transition takes | refused: run ending with no exit
  operation run node(graph node, request)  outcomes: done → the node run
```

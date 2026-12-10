---
id: module/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/langgraph
kind: port
imports: [graph-runner]
---

# LangGraph

## Purpose

LangGraph as the LangGraph adapter asks it, restated from its contract: a state graph of the graph, compiled and invoked.

```model
object state graph
  relations: of → graph (one)

service langgraph
  operation compile(state graph)  outcomes: returned → the compiled state graph
  operation invoke(state graph)  outcomes: returned → the final state of the state graph
  operation send(next request)  outcomes: done
```

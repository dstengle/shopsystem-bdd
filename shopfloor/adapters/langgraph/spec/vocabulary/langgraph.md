---
id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/langgraph
kind: vocabulary
module: langgraph
---

# The words of langgraph

## Terms

- **LangGraph** (proper noun) → service langgraph. The framework whose state graph the graph runner builds, compiles and invokes.
- **state graph** (noun) → object state graph. LangGraph's graph of nodes and the routes between them, built from a graph. Plural: state graphs.
- **compile** (verb, action) → operation langgraph.compile. Forms: compiles, compiled. Frame: <actor> compiles <state graph>.
- **invoke** (verb, action) → operation langgraph.invoke. Forms: invokes, invoked. Frame: <actor> invokes <state graph>.
- **send** (verb, action) → operation langgraph.send. A Send of the node of a next request's operation, carrying the request and the reply of the node run it follows, so that one node run takes it. Forms: sends, sent. Frame: <actor> sends <next request>.

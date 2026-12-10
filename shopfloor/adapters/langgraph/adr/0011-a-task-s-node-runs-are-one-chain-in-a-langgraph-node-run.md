# 0011. A task's node runs are one chain in a LangGraph node run, joined at the run's own requests

Status: accepted. Scope: this adapter only. Amends adapter decision 0008.

## Context

Adapter decision 0008 makes each next request naming a thing beyond the run's own (a task's) a `Send` of its node.
LangGraph runs a step's node runs side by side and starts the next step only when every one of them has returned:
in i1265's run 3, t2's finish waited 178.6 s at that barrier for t1's build (i1416). The person asked for this adapter
to be finished, LangGraph kept (directive-28, quote-260).

## Decision

A node run sent a next request (a `Send`) runs its task's chain itself (`langgraph_runtime.chained`, r23): after its
own node run is routed, each next request the route returns naming a thing beyond the run's own runs at once, in the
same LangGraph node run, with the reply it follows, side by side in a thread pool when there are several, until a node
run returns only the run's own requests, an exit node or nothing, or is refused. The node's edges then read the chain
as one node run (`joined`): its first refused node run, else the one that returned an exit node, with the run's own
requests its node runs returned, each a plain edge, so a step's chains join at the run's own node (the submit) and
LangGraph runs it once. A node run entered by a plain edge, the run's own request, is its one node run and fans out by
`Send` as before. Every node run is still kept, routed by the route command, and traced.

## Alternatives

- A LangGraph subgraph per task: the same chain, with a compiled graph of its own to keep in step with the run's.
- A runner of the shop's own over the route command, without LangGraph (i1409): withdrawn; the adapter is LangGraph's.

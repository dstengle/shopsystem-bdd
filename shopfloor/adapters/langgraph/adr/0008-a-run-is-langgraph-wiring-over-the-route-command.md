# 0008. A run is a LangGraph state graph of wiring only, every next request decided by the route command

Status: accepted. Scope: this adapter only. Supersedes adapter decision 0001.

## Context

Adapter decision 0001 made a run a LangGraph state graph whose source the langgraph target writes, with each graph
transition a conditional edge taken on its node run's outcome, refusal reason or condition, and a fan-out a `Send`
for each read object. Decision 0193 moved every routing decision into the shop: the route command of the graph's
service, `work batch route` of the batches service, returns each node run's next requests and exit node, so the run
decides nothing a requirement line says (i1383), and evaluates no condition and reads nothing (i1384).

## Decision

A run is a LangGraph state graph of wiring only. `spec compile --target langgraph` writes its source from the graph
the graph target compiles for the declared operation and the graph adapter contract (adapter decision 0010): a node
for each operation of the graph, each but the entry with what runs it, its grants and its parameters as `cli.toml`
spells them, the route command of the operation's service, and the things the entry operation takes
(`langgraph_target.program`). The source embeds what runs a node and the runtime (`langgraph_nodes`,
`langgraph_runtime`, written by `langgraph_source`), imports no module of the plugin, and runs with
`python3 <file> --inputs <json> [--run-folder <folder>]`, printing its final state as JSON.

Each node run is routed: its reply written to the run folder and the route command called with the run's things, the
node it ran, its outcome, its reply's file and the things its request holds that the route takes. One conditional edge
per node reads what the route returned: a next request naming a thing beyond the run's own a `Send` of its node with
the request and the reply it follows, one naming only the run's things a plain edge, the exit node a `Send` of the exit
that sets the run's outcome. The route's refusal refuses the run with the node runs already done, a command's
`bad usage` fails it as broken, never routed, a request lacking a thing its entry operation takes is refused before
any node runs, and a run whose node runs end with no exit is refused naming them.

## Alternatives

- Transitions compiled into the state graph from the lines' logical form (adapter decision 0001): the adapter then
  restates the shop's routing and its conditions, and needs read bindings to evaluate them; the two drift.
- A runner of the shop's own, a loop over the route command's replies: no dependency, but the experiment this adapter
  serves compares a LangGraph run.

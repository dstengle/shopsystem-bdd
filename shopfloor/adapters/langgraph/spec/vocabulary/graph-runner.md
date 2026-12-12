---
id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/graph-runner
kind: vocabulary
module: graph-runner
---

# The words of graph-runner

## Terms

- **the specification service** (proper noun) → service specification. What asks the graph runner to run a graph.
- **the graph runner** (proper noun) → service graph runner. What takes a graph from the request of its entry node's operation to an outcome of that operation, a node run for each next request the route command returns, until the route returns an exit node.
- **graph** (noun) → object graph. An operation's graph: a node for each operation its lines name, the entry node the operation itself. Plural: graphs.
- **graph node** (noun) → object graph node. One operation of a graph, with the outcomes the domain model declares for the operation. Plural: graph nodes.
- **node run** (noun) → object node run. One request of a graph node's operation in a run of a graph, with the thing it acts on, its outcome and its cost. Plural: node runs.
- **operation outcome** (noun) → object operation outcome. One outcome that an operation of the domain model declares: `done`, `returned`, `passed`, `failed`, or `refused` with one of its reasons. Plural: operation outcomes.
- **cost** (noun) → object cost. What the tokens of a node run cost, in dollars.
- **run log** (noun) → object run log. What a run of a graph keeps of its node runs, a log entry for each, in the order their replies were read. Plural: run logs.
- **log entry** (noun) → object log entry. What a run log holds of one node run: its operation, the shared referent it is about, when it started, how long it ran, its outcome and its cost, and, where it has them, its refusal reason, its session id, its token usage and its permission denials. Plural: log entries.
- **start time** (noun) → object start time. The moment a node run starts. Plural: start times.
- **duration** (noun) → object duration. How long a node run took, from its start until its reply was read, its routing left out. Plural: durations.
- **refusal reason** (noun) → object refusal reason. Why a node run did not do what its request asked, as its reply says it. Plural: refusal reasons.
- **shared referent** (noun) → object shared referent. A thing a request names beyond the things the run's request names, as the task of a build or the item of a park. Plural: shared referents.
- **next request** (noun) → object next request. A request of an operation the route command returns for a node run, holding every thing the operation takes. Plural: next requests.
- **exit node** (noun) → object exit node. The end of a graph at an outcome of its operation, which the route command returns for a node run. Plural: exit nodes.
- **carry** (verb, state) → relation next request.carries. A next request holds a thing of the shared referent's kind beyond the things the run's request names. Forms: carries, carried. Frame: <next request> carries <shared referent>.
- **operation** (noun) → object operation. The operation of the domain model a graph node requests. Plural: operations.
- **template** (noun) → object template. The text an agent of an operation is asked in, copied from the batch workflow's text for the operation, with a slot for each thing a request of it holds. Plural: templates.
- **reply** (noun) → object reply. What a node run replied, its errors included: a command's envelope or a plugin agent's final result. Plural: replies.
- **take** (verb, state) → relation node run.takes. A node run of a graph node requests the operation of the node with every thing a next request of that operation holds and with the reply the next request follows, one node run taking every next request of an operation that names only the things of the run's own request. Forms: takes, took, taken. Frame: <node run> takes <next request>.
- **follow** (verb, state) → relation next request.follows. A next request is returned by the routing of the node run whose reply it is. Forms: follows, followed. Frame: <next request> follows <reply>.
- **run** (verb, action) → operation graph runner.run. A graph taken from its entry node with a request of its entry node's operation, each node run routed by the route command, until the route returns an exit node or refuses. Forms: runs, ran. Frame: <actor> runs <graph>.

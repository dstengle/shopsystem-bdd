---
id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/adapter/langgraph/graph-runner
kind: vocabulary
module: graph-runner
---

# The words of graph-runner

## Terms

- **the specification service** (proper noun) → service specification. What asks the graph runner to run a graph.
- **the graph runner** (proper noun) → service graph runner. What takes a graph from the request of its entry node's operation to an outcome of that operation, taking each graph transition of the graph on the node runs of its graph nodes.
- **graph** (noun) → object graph. An operation's graph: a node for each operation its lines name and a transition for each line that leads from one operation to another. Plural: graphs.
- **graph node** (noun) → object graph node. One operation of a graph, with the outcomes the domain model declares for the operation. Plural: graph nodes.
- **node run** (noun) → object node run. One request of a graph node's operation in a run of a graph, with the thing it acts on, its outcome and its cost. Plural: node runs.
- **operation outcome** (noun) → object operation outcome. One outcome that an operation of the domain model declares: `done`, `returned`, `passed`, `failed`, or `refused` with one of its reasons. Plural: operation outcomes.
- **cost** (noun) → object cost. What the tokens of a node run cost, in dollars.
- **shared referent** (noun) → object shared referent. The thing a run's request names, which a graph transition's precondition is of. Plural: shared referents.
- **read binding** (noun) → object read binding. A binding of `graph.toml`'s `reads`: the command that reads the things of one kind, the model attributes they supply and the reply path where they are in the command's reply. Plural: read bindings.
- **reply path** (noun) → object reply path. Where a read binding's things are in its command's reply, each key a step into the envelope's content, as `batch.tasks`. Plural: reply paths.
- **read object** (noun) → object read object. One thing a read binding returns, in its model form, whose model attributes a graph transition's precondition is evaluated over. Plural: read objects.
- **model attribute** (noun) → object model attribute. An attribute or a relation of a thing of the domain model, as `<object>.<attribute>`, that a read binding supplies. Plural: model attributes.
- **supply** (verb, state) → relation read binding.supplies. A read binding gives the graph runner a model attribute of the things it reads. Forms: supplies, supplied. Frame: <read binding> supplies <model attribute>.
- **take** (verb, state) → relation read binding.takes. The operation a read binding reads with has a parameter that names a thing of the shared referent's kind, so its command is given the shared referent's id. Forms: takes, took. Frame: <read binding> takes <shared referent>.
- **trigger referent** (noun) → object trigger referent. The thing a fan-out's trigger names, whose things the fan-out ranges over. Plural: trigger referents.
- **next request** (noun) → object next request. A request of an operation the route command returns for a node run, holding every thing the operation takes. Plural: next requests.
- **exit node** (noun) → object exit node. The end of a graph at an outcome of its operation, which the route command returns for a node run. Plural: exit nodes.
- **carry** (verb, state) → relation next request.carries. A next request holds a thing of the shared referent's kind beyond the things the run's request names. Forms: carries, carried. Frame: <next request> carries <shared referent>.
- **run** (verb, action) → operation graph runner.run. A graph taken from its entry node with a request of its entry node's operation until no graph transition of it is taken. Forms: runs, ran. Frame: <actor> runs <graph>.

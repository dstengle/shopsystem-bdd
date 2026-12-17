# graph-runner: every live line with its intended reading

## r18
From: i1383 r18.

```reading
While a node run of a graph has a next request for an operation, when the specification service runs the graph, the graph runner shall keep a node run that takes the next request.
shall [x5: service the specification service (constant), x6: service the graph runner (constant)]
  while [x1: node run, x2: graph, x3: next request, x4: operation]
    of(x1, x2)
    for(x3, x4)
    of(x3, x1)
  when
    request(e1, graph runner.run, subject: x5, object: x2)
  response [x7: node run]
    take#6(subject: x7, object: x3)
    keep(e2, subject: x6, object: x7)
```

## r19
Retires: r1. From: i1383 r19.

```reading
While a graph holds a graph node that has a node run, when the specification service runs the graph, the graph runner shall route the node run.
shall [x4: service the specification service (constant), x5: service the graph runner (constant)]
  while [x1: graph, x2: graph node, x3: node run]
    of(x3, x2)
    in(x2, x1)
  when
    request(e1, graph runner.run, subject: x4, object: x1)
  response
    request(e2, batches.route, subject: x5, object: x3)
```

## r20
Retires: r7. From: i1383 r20.

```reading
While an operation takes a shared referent, if the specification service runs a graph for the operation without a shared referent, then the graph runner shall refuse the request and name the operation and the shared referent.
shall [x3: service the specification service (constant), x5: service the graph runner (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: operation, x2: shared referent]
    take#2(subject: x1, object: x2)
  if [x4: graph]
    for(x4, x1)
    request(e1, graph runner.run, subject: x3, object: x4)
    noparam(e1, shared referent)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    name(e4, subject: x5, object: x2)
```

## r21
From: i1383 r21.

```reading
While a node run of a graph has an exit node for an operation outcome, when the specification service runs the graph, the graph runner shall return the operation outcome.
shall [x5: service the specification service (constant), x6: service the graph runner (constant)]
  while [x1: node run, x2: graph, x3: exit node, x4: operation outcome]
    of(x1, x2)
    for(x3, x4)
    of(x3, x1)
  when
    request(e1, graph runner.run, subject: x5, object: x2)
  response
    return(e2, subject: x6, object: x4)
```

## r22
From: i1383 r22.

```reading
While a graph has no node run that has an exit node and the graph has no node run that has a next request that no node run takes, if the specification service runs the graph, then the graph runner shall refuse the request and name every node run of the graph that has no next request and the `run ending with no exit` reason.
shall [x7: service the specification service (constant), x8: service the graph runner (constant), x9: request "the request the trigger makes" (indexical), x12: reason `run ending with no exit` (parameter)]
  while [x1: graph]
    not [x2: node run, x3: exit node]
      of(x3, x2)
      of(x2, x1)
    not [x4: node run, x5: next request]
      not [x6: node run]
        take#6(subject: x6, object: x5)
      of(x5, x4)
      of(x4, x1)
  if
    request(e1, graph runner.run, subject: x7, object: x1)
  response
    refuse(e2, subject: x8, object: x9)
    every [x10: node run]
      of(x10, x1)
      not [x11: next request]
        of(x11, x10)
      scope
        name(e3, subject: x8, object: x10)
    name(e4, subject: x8, object: x12)
```

## r23
Retires: r8. From: i1402 r23.

```reading
While a graph holds a graph node that ends with an operation outcome and no graph transition that leaves the graph node holds the operation outcome, if the specification service runs the graph, then the graph runner shall refuse the request and name the graph node, the operation outcome, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
shall [x5: service the specification service (constant), x6: service the graph runner (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: graph, x2: graph node, x3: operation outcome]
    end with(subject: x2, object: x3)
    in(x2, x1)
    not [x4: graph transition]
      leave(subject: x4, object: x2)
      in(x3, x4)
  if
    request(e1, graph runner.run, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x3)
    every [x8: node run]
      of(x8, x1)
      scope
        name(e5, subject: x6, object: x8)
    every [x9: node run]
      of(x9, x1)
      scope [x10: operation outcome]
        of(x10, x9)
        name(e6, subject: x6, object: x10)
    every [x11: node run]
      of(x11, x1)
      scope [x12: cost]
        of(x12, x11)
        name(e7, subject: x6, object: x12)
```

## r39
From: i1658 r39.

```reading
When the specification service runs a graph node for a request, the graph runner shall keep a run log that holds a node run of the graph node, keep an agent model of the node run, keep an agent effort of the node run and complete the request.
shall [x1: service the specification service (constant), x4: service the graph runner (constant)]
  when [x2: graph node, x3: request]
    request(e1, graph runner.run node, subject: x1, object: x2, for: x3)
  response [x5: run log, x6: node run, x7: agent model, x8: agent effort]
    of(x6, x2)
    in(x6, x5)
    keep(e2, subject: x4, object: x5)
    of(x7, x6)
    keep(e3, subject: x4, object: x7)
    of(x8, x6)
    keep(e4, subject: x4, object: x8)
    complete(e5, subject: x4, object: x3)
```

## r40
Retires: r26. From: i1724 r40.

```reading
While a graph node has an agent tool, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has the agent tool.
shall [x3: service the specification service (constant), x5: service the graph runner (constant)]
  while [x1: graph node, x2: agent tool]
    of(x2, x1)
  when [x4: request]
    request(e1, graph runner.run node, subject: x3, object: x1, for: x4)
  response [x6: node run]
    of(x2, x6)
    keep(e2, subject: x5, object: x6)
```

## r41
Retires: r27. From: i1724 r41.

```reading
While a graph node has an agent tool whose effect is `read-only`, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has an agent prompt that holds the agent tool.
shall [x3: service the specification service (constant), x5: service the graph runner (constant)]
  while [x1: graph node, x2: agent tool]
    effect(x2) = `read-only`
    of(x2, x1)
  when [x4: request]
    request(e1, graph runner.run node, subject: x3, object: x1, for: x4)
  response [x6: node run, x7: agent prompt]
    in(x2, x7)
    of(x7, x6)
    keep(e2, subject: x5, object: x6)
```

## r42
Retires: r28. From: i1724 r42.

```reading
While a graph node has an agent tool whose effect is `read-only` and the effect of a tool call for the agent tool is `writing`, when the specification service runs the graph node for a request, the graph runner shall keep a node run that denies the tool call.
shall [x4: service the specification service (constant), x6: service the graph runner (constant)]
  while [x1: graph node, x2: agent tool, x3: tool call]
    effect(x2) = `read-only`
    of(x2, x1)
    for(x3, x2)
    effect(x3) = `writing`
  when [x5: request]
    request(e1, graph runner.run node, subject: x4, object: x1, for: x5)
  response [x7: node run]
    deny(subject: x7, object: x3)
    keep(e2, subject: x6, object: x7)
```

## r43
Retires: r29. From: i1724 r43.

```reading
While a graph node has a reviewer, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has an agent prompt that holds a slice rule.
shall [x3: service the specification service (constant), x5: service the graph runner (constant)]
  while [x1: graph node, x2: reviewer]
    of(x2, x1)
  when [x4: request]
    request(e1, graph runner.run node, subject: x3, object: x1, for: x4)
  response [x6: node run, x7: agent prompt, x8: slice rule]
    in(x8, x7)
    of(x7, x6)
    keep(e2, subject: x5, object: x6)
```

## r44
Retires: r38. From: i1724 r44.

```reading
While a graph node has an agent model, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has the agent model.
shall [x3: service the specification service (constant), x5: service the graph runner (constant)]
  while [x1: graph node, x2: agent model]
    of(x2, x1)
  when [x4: request]
    request(e1, graph runner.run node, subject: x3, object: x1, for: x4)
  response [x6: node run]
    of(x2, x6)
    keep(e2, subject: x5, object: x6)
```

## r45
Retires: r32. From: i1724 r45.

```reading
While a graph node has an agent effort, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has the agent effort.
shall [x3: service the specification service (constant), x5: service the graph runner (constant)]
  while [x1: graph node, x2: agent effort]
    of(x2, x1)
  when [x4: request]
    request(e1, graph runner.run node, subject: x3, object: x1, for: x4)
  response [x6: node run]
    of(x2, x6)
    keep(e2, subject: x5, object: x6)
```

## r46
Retires: r33. From: i1724 r46.

```reading
While a graph node has a plugin agent, when the specification service runs the graph node for a request, the graph runner shall keep a node run that has the plugin agent.
shall [x3: service the specification service (constant), x5: service the graph runner (constant)]
  while [x1: graph node, x2: plugin agent]
    of(x2, x1)
  when [x4: request]
    request(e1, graph runner.run node, subject: x3, object: x1, for: x4)
  response [x6: node run]
    of(x2, x6)
    keep(e2, subject: x5, object: x6)
```

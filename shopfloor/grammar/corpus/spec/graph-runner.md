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

## r26
From: i1458 r26.

```reading
While an adapter contract holds a node binding for an operation and the node binding grants an agent tool and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent tool.
shall [x7: service the specification service (constant), x8: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent tool, x5: graph, x6: graph node]
    for(x2, x3)
    in(x2, x1)
    grant(subject: x2, object: x4)
    for(x6, x3)
    in(x6, x5)
  when
    request(e1, graph runner.run, subject: x7, object: x5)
  response [x9: node run]
    of(x9, x6)
    of(x4, x9)
    keep(e2, subject: x8, object: x9)
```

## r27
From: i1458 r27.

```reading
While an adapter contract holds a node binding for an operation and the node binding grants an agent tool whose effect is `read-only` and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has an agent prompt that holds the agent tool.
shall [x7: service the specification service (constant), x8: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent tool, x5: graph, x6: graph node]
    for(x2, x3)
    in(x2, x1)
    effect(x4) = `read-only`
    grant(subject: x2, object: x4)
    for(x6, x3)
    in(x6, x5)
  when
    request(e1, graph runner.run, subject: x7, object: x5)
  response [x9: node run, x10: agent prompt]
    of(x9, x6)
    in(x4, x10)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r28
From: i1461 r28.

```reading
While an adapter contract holds a node binding for an operation and the node binding grants an agent tool whose effect is `read-only` and the effect of a tool call for the agent tool is `writing` and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that denies the tool call.
shall [x8: service the specification service (constant), x9: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent tool, x5: tool call, x6: graph, x7: graph node]
    for(x2, x3)
    in(x2, x1)
    effect(x4) = `read-only`
    grant(subject: x2, object: x4)
    for(x5, x4)
    effect(x5) = `writing`
    for(x7, x3)
    in(x7, x6)
  when
    request(e1, graph runner.run, subject: x8, object: x6)
  response [x10: node run]
    of(x10, x7)
    deny(subject: x10, object: x5)
    keep(e2, subject: x9, object: x10)
```

## r29
From: i1469 r29.

```reading
While an adapter contract holds a node binding for an operation and the node binding has a reviewer and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has an agent prompt that holds a slice rule.
shall [x7: service the specification service (constant), x8: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: reviewer, x5: graph, x6: graph node]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    for(x6, x3)
    in(x6, x5)
  when
    request(e1, graph runner.run, subject: x7, object: x5)
  response [x9: node run, x10: agent prompt, x11: slice rule]
    of(x9, x6)
    in(x11, x10)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r30
Retires: r25. From: i1459 r30.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and no settings file holds the agent role and no node setting that has an agent model overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has an agent model whose variant is `opus`.
shall [x10: service the specification service (constant), x11: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x8: graph, x9: graph node]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    not [x5: settings file]
      in(x4, x5)
    not [x6: node setting, x7: agent model]
      of(x7, x6)
      override#2(subject: x6, object: x2)
    for(x9, x3)
    in(x9, x8)
  when
    request(e1, graph runner.run, subject: x10, object: x8)
  response [x12: node run, x13: agent model]
    of(x12, x9)
    variant(x13) = `opus`
    of(x13, x12)
    keep(e2, subject: x11, object: x12)
```

## r31
From: i1459 r31.

```reading
While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has an agent model and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent model.
shall [x9: service the specification service (constant), x10: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: settings file, x5: node setting, x6: agent model, x7: graph, x8: graph node]
    for(x2, x3)
    in(x2, x1)
    in(x5, x4)
    override#2(subject: x5, object: x2)
    of(x6, x5)
    for(x8, x3)
    in(x8, x7)
  when
    request(e1, graph runner.run, subject: x9, object: x7)
  response [x11: node run]
    of(x11, x8)
    of(x6, x11)
    keep(e2, subject: x10, object: x11)
```

## r32
From: i1459 r32.

```reading
While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has an agent effort and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent effort.
shall [x9: service the specification service (constant), x10: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: settings file, x5: node setting, x6: agent effort, x7: graph, x8: graph node]
    for(x2, x3)
    in(x2, x1)
    in(x5, x4)
    override#2(subject: x5, object: x2)
    of(x6, x5)
    for(x8, x3)
    in(x8, x7)
  when
    request(e1, graph runner.run, subject: x9, object: x7)
  response [x11: node run]
    of(x11, x8)
    of(x6, x11)
    keep(e2, subject: x10, object: x11)
```

## r33
From: i1459 r33.

```reading
While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has a plugin agent and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the plugin agent.
shall [x9: service the specification service (constant), x10: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: settings file, x5: node setting, x6: plugin agent, x7: graph, x8: graph node]
    for(x2, x3)
    in(x2, x1)
    in(x5, x4)
    override#2(subject: x5, object: x2)
    of(x6, x5)
    for(x8, x3)
    in(x8, x7)
  when
    request(e1, graph runner.run, subject: x9, object: x7)
  response [x11: node run]
    of(x11, x8)
    of(x6, x11)
    keep(e2, subject: x10, object: x11)
```

## r34
From: i1459 r34.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has an agent effort and no node setting that has an agent effort overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent effort.
shall [x11: service the specification service (constant), x12: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x5: settings file, x6: agent effort, x9: graph, x10: graph node]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    in(x4, x5)
    of(x6, x4)
    not [x7: node setting, x8: agent effort]
      of(x8, x7)
      override#2(subject: x7, object: x2)
    for(x10, x3)
    in(x10, x9)
  when
    request(e1, graph runner.run, subject: x11, object: x9)
  response [x13: node run]
    of(x13, x10)
    of(x6, x13)
    keep(e2, subject: x12, object: x13)
```

## r35
From: i1459 r35.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has a plugin agent and no node setting that has a plugin agent overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the plugin agent.
shall [x11: service the specification service (constant), x12: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x5: settings file, x6: plugin agent, x9: graph, x10: graph node]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    in(x4, x5)
    of(x6, x4)
    not [x7: node setting, x8: plugin agent]
      of(x8, x7)
      override#2(subject: x7, object: x2)
    for(x10, x3)
    in(x10, x9)
  when
    request(e1, graph runner.run, subject: x11, object: x9)
  response [x13: node run]
    of(x13, x10)
    of(x6, x13)
    keep(e2, subject: x12, object: x13)
```

## r36
From: i1459 r36.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and the node binding has a plugin agent and no settings file holds the agent role and no node setting that has a plugin agent overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the plugin agent.
shall [x11: service the specification service (constant), x12: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x5: plugin agent, x9: graph, x10: graph node]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    of(x5, x2)
    not [x6: settings file]
      in(x4, x6)
    not [x7: node setting, x8: plugin agent]
      of(x8, x7)
      override#2(subject: x7, object: x2)
    for(x10, x3)
    in(x10, x9)
  when
    request(e1, graph runner.run, subject: x11, object: x9)
  response [x13: node run]
    of(x13, x10)
    of(x5, x13)
    keep(e2, subject: x12, object: x13)
```

## r38
Retires: r24. From: i1459 r38.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has an agent model and no node setting that has an agent model overrides the node binding and a graph holds a graph node for the operation, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that has the agent model.
shall [x11: service the specification service (constant), x12: service the graph runner (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x5: settings file, x6: agent model, x9: graph, x10: graph node]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    in(x4, x5)
    of(x6, x4)
    not [x7: node setting, x8: agent model]
      of(x8, x7)
      override#2(subject: x7, object: x2)
    for(x10, x3)
    in(x10, x9)
  when
    request(e1, graph runner.run, subject: x11, object: x9)
  response [x13: node run]
    of(x13, x10)
    of(x6, x13)
    keep(e2, subject: x12, object: x13)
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

# graph-runner: every live line with its intended reading

## r1
From: i1295 r1.

```reading
While a graph node has a node run that has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition holds no precondition and the graph transition reaches another graph node, when the specification service runs a graph that holds the graph transition, the graph runner shall keep a node run of the graph node.
shall [x7: service the specification service (constant), x9: service the graph runner (constant)]
  while [x1: graph node, x2: node run, x3: operation outcome, x4: graph transition, x6: graph node]
    of(x3, x2)
    of(x2, x1)
    leave(subject: x4, object: x1)
    in(x3, x4)
    not [x5: precondition]
      in(x5, x4)
    distinct(x6, x1)
    reach#2(subject: x4, object: x6)
  when [x8: graph]
    in(x4, x8)
    request(e1, graph runner.run, subject: x7, object: x8)
  response [x10: node run]
    of(x10, x6)
    keep(e2, subject: x9, object: x10)
```

## r2
From: i1295 r2.

```reading
While a graph node has a node run that has a replied reason and a graph transition that leaves the graph node holds the replied reason and the graph transition holds no precondition and the graph transition reaches another graph node, when the specification service runs a graph that holds the graph transition, the graph runner shall keep a node run of the graph node.
shall [x7: service the specification service (constant), x9: service the graph runner (constant)]
  while [x1: graph node, x2: node run, x3: replied reason, x4: graph transition, x6: graph node]
    of(x3, x2)
    of(x2, x1)
    leave(subject: x4, object: x1)
    in(x3, x4)
    not [x5: precondition]
      in(x5, x4)
    distinct(x6, x1)
    reach#2(subject: x4, object: x6)
  when [x8: graph]
    in(x4, x8)
    request(e1, graph runner.run, subject: x7, object: x8)
  response [x10: node run]
    of(x10, x6)
    keep(e2, subject: x9, object: x10)
```

## r3
From: i1295 r3.

```reading
While a graph node has a node run that has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition binds a shared referent and the graph transition holds a precondition that the shared referent satisfies and the graph transition reaches another graph node, when the specification service runs a graph that holds the graph transition with the shared referent, the graph runner shall keep a node run of the graph node.
shall [x8: service the specification service (constant), x10: service the graph runner (constant)]
  while [x1: graph node, x2: node run, x3: operation outcome, x4: graph transition, x5: shared referent, x6: precondition, x7: graph node]
    of(x3, x2)
    of(x2, x1)
    leave(subject: x4, object: x1)
    in(x3, x4)
    bind#2(subject: x4, object: x5)
    satisfy#2(subject: x5, object: x6)
    in(x6, x4)
    distinct(x7, x1)
    reach#2(subject: x4, object: x7)
  when [x9: graph]
    in(x4, x9)
    request(e1, graph runner.run, subject: x8, object: x9)
    param(e1, shared referent, x5)
  response [x11: node run]
    of(x11, x7)
    keep(e2, subject: x10, object: x11)
```

## r4
From: i1295 r4.

```reading
While a graph transition binds a shared referent and the graph transition holds a precondition and the shared referent satisfies no precondition that the graph transition holds and the graph transition reaches a graph node and one graph transition reaches the graph node, when the specification service runs a graph that holds the graph transition with the shared referent, the graph runner shall not keep a node run of the graph node.
shall [x7: service the specification service (constant), x9: service the graph runner (constant)]
  while [x1: graph transition, x2: shared referent, x3: precondition, x5: graph node]
    bind#2(subject: x1, object: x2)
    in(x3, x1)
    not [x4: precondition]
      in(x4, x1)
      satisfy#2(subject: x2, object: x4)
    reach#2(subject: x1, object: x5)
    count exactly 1 [x6: graph transition]
      scope
        reach#2(subject: x6, object: x5)
  when [x8: graph]
    in(x1, x8)
    request(e1, graph runner.run, subject: x7, object: x8)
    param(e1, shared referent, x2)
  response
    not [x10: node run]
      of(x10, x5)
      keep(e2, subject: x9, object: x10)
```

## r5
From: i1295 r5.

```reading
While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds a read object, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that takes the read object.
shall [x6: service the specification service (constant), x7: service the graph runner (constant)]
  while [x1: graph, x2: graph transition, x3: fan-out, x4: graph node, x5: read object]
    in(x3, x2)
    in(x2, x1)
    reach#2(subject: x2, object: x4)
    in(x5, x3)
  when
    request(e1, graph runner.run, subject: x6, object: x1)
  response [x8: node run]
    of(x8, x4)
    take#3(subject: x8, object: x5)
    keep(e2, subject: x7, object: x8)
```

## r6
From: i1295 r6.

```reading
While a graph holds a graph transition that forwards a forwarded referent and the graph transition leaves a graph node that has a node run that takes a read object and the graph transition reaches another graph node, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that takes the read object.
shall [x8: service the specification service (constant), x9: service the graph runner (constant)]
  while [x1: graph, x2: graph transition, x3: forwarded referent, x4: graph node, x5: node run, x6: read object, x7: graph node]
    forward(subject: x2, object: x3)
    in(x2, x1)
    take#3(subject: x5, object: x6)
    of(x5, x4)
    leave(subject: x2, object: x4)
    distinct(x7, x4)
    reach#2(subject: x2, object: x7)
  when
    request(e1, graph runner.run, subject: x8, object: x1)
  response [x10: node run]
    of(x10, x7)
    take#3(subject: x10, object: x6)
    keep(e2, subject: x9, object: x10)
```

## r7
From: i1295 r7.

```reading
While a graph holds a graph transition for a requirement and the graph transition binds a shared referent, if the specification service runs the graph without a shared referent, then the graph runner shall refuse the request and name the requirement and the shared referent.
shall [x5: service the specification service (constant), x6: service the graph runner (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: graph, x2: graph transition, x3: requirement, x4: shared referent]
    for(x2, x3)
    in(x2, x1)
    bind#2(subject: x2, object: x4)
  if
    request(e1, graph runner.run, subject: x5, object: x1)
    noparam(e1, shared referent)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
    name(e4, subject: x6, object: x4)
```

## r8
From: i1295 r8.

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

## r9
From: i1295 r9.

```reading
While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds a trigger referent, if the specification service runs the graph without a trigger referent, then the graph runner shall refuse the request and name the graph node, the trigger referent, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
shall [x6: service the specification service (constant), x7: service the graph runner (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: graph, x2: graph transition, x3: fan-out, x4: graph node, x5: trigger referent]
    in(x3, x2)
    in(x2, x1)
    reach#2(subject: x2, object: x4)
    in(x5, x3)
  if
    request(e1, graph runner.run, subject: x6, object: x1)
    noparam(e1, trigger referent)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    name(e4, subject: x7, object: x5)
    every [x9: node run]
      of(x9, x1)
      scope
        name(e5, subject: x7, object: x9)
    every [x10: node run]
      of(x10, x1)
      scope [x11: operation outcome]
        of(x11, x10)
        name(e6, subject: x7, object: x11)
    every [x12: node run]
      of(x12, x1)
      scope [x13: cost]
        of(x13, x12)
        name(e7, subject: x7, object: x13)
```

## r10
From: i1295 r10.

```reading
While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds no read object, if the specification service runs the graph, then the graph runner shall refuse the request and name the graph node, the fan-out, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
shall [x6: service the specification service (constant), x7: service the graph runner (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: graph, x2: graph transition, x3: fan-out, x4: graph node]
    in(x3, x2)
    in(x2, x1)
    reach#2(subject: x2, object: x4)
    not [x5: read object]
      in(x5, x3)
  if
    request(e1, graph runner.run, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    name(e4, subject: x7, object: x3)
    every [x9: node run]
      of(x9, x1)
      scope
        name(e5, subject: x7, object: x9)
    every [x10: node run]
      of(x10, x1)
      scope [x11: operation outcome]
        of(x11, x10)
        name(e6, subject: x7, object: x11)
    every [x12: node run]
      of(x12, x1)
      scope [x13: cost]
        of(x13, x12)
        name(e7, subject: x7, object: x13)
```

## r11
From: i1335 r11.

```reading
While a graph holds a graph transition that leaves a graph node that has a node run that has a replied reason and the graph transition reaches another graph node, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that takes a question that holds the replied reason.
shall [x7: service the specification service (constant), x8: service the graph runner (constant)]
  while [x1: graph, x2: graph transition, x3: graph node, x4: node run, x5: replied reason, x6: graph node]
    of(x5, x4)
    of(x4, x3)
    leave(subject: x2, object: x3)
    in(x2, x1)
    distinct(x6, x3)
    reach#2(subject: x2, object: x6)
  when
    request(e1, graph runner.run, subject: x7, object: x1)
  response [x9: node run, x10: question]
    of(x9, x6)
    in(x5, x10)
    take#4(subject: x9, object: x10)
    keep(e2, subject: x8, object: x9)
```

## r13
From: i1338 r13.

```reading
While a graph transition binds a shared referent and the graph transition holds a precondition and the shared referent satisfies no precondition that the graph transition holds and the graph transition leaves a graph node and the graph transition holds an operation outcome and the graph node has a node run that has the operation outcome and one graph transition that leaves the graph node holds the operation outcome, if the specification service runs a graph that holds the graph transition with the shared referent, then the graph runner shall refuse the request and name the graph node, the operation outcome, every node run of the graph, the operation outcome of every node run of the graph and the cost of every node run of the graph.
shall [x9: service the specification service (constant), x11: service the graph runner (constant), x12: request "the request the trigger makes" (indexical)]
  while [x1: graph transition, x2: shared referent, x3: precondition, x5: graph node, x6: operation outcome, x7: node run]
    bind#2(subject: x1, object: x2)
    in(x3, x1)
    not [x4: precondition]
      in(x4, x1)
      satisfy#2(subject: x2, object: x4)
    leave(subject: x1, object: x5)
    in(x6, x1)
    of(x6, x7)
    of(x7, x5)
    count exactly 1 [x8: graph transition]
      leave(subject: x8, object: x5)
      scope
        in(x6, x8)
  if [x10: graph]
    in(x1, x10)
    request(e1, graph runner.run, subject: x9, object: x10)
    param(e1, shared referent, x2)
  response
    refuse(e2, subject: x11, object: x12)
    name(e3, subject: x11, object: x5)
    name(e4, subject: x11, object: x6)
    every [x13: node run]
      of(x13, x10)
      scope
        name(e5, subject: x11, object: x13)
    every [x14: node run]
      of(x14, x10)
      scope [x15: operation outcome]
        of(x15, x14)
        name(e6, subject: x11, object: x15)
    every [x16: node run]
      of(x16, x10)
      scope [x17: cost]
        of(x17, x16)
        name(e7, subject: x11, object: x17)
```

## r14
From: i1332 r14.

```reading
While a graph transition leaves a graph node that has a node run that takes a read object and the graph transition inherits a shared referent and the graph transition holds a precondition that the shared referent satisfies and the graph transition reaches another graph node, when the specification service runs a graph that holds the graph transition, the graph runner shall keep a node run of the graph node.
shall [x8: service the specification service (constant), x10: service the graph runner (constant)]
  while [x1: graph transition, x2: graph node, x3: node run, x4: read object, x5: shared referent, x6: precondition, x7: graph node]
    take#3(subject: x3, object: x4)
    of(x3, x2)
    leave(subject: x1, object: x2)
    inherit(subject: x1, object: x5)
    satisfy#2(subject: x5, object: x6)
    in(x6, x1)
    distinct(x7, x2)
    reach#2(subject: x1, object: x7)
  when [x9: graph]
    in(x1, x9)
    request(e1, graph runner.run, subject: x8, object: x9)
  response [x11: node run]
    of(x11, x7)
    keep(e2, subject: x10, object: x11)
```

## r15
From: i1332 r15.

```reading
While a graph transition inherits a shared referent and the graph transition holds a precondition and the shared referent satisfies no precondition that the graph transition holds and the graph transition reaches a graph node and one graph transition reaches the graph node, when the specification service runs a graph that holds the graph transition, the graph runner shall not keep a node run of the graph node.
shall [x7: service the specification service (constant), x9: service the graph runner (constant)]
  while [x1: graph transition, x2: shared referent, x3: precondition, x5: graph node]
    inherit(subject: x1, object: x2)
    in(x3, x1)
    not [x4: precondition]
      in(x4, x1)
      satisfy#2(subject: x2, object: x4)
    reach#2(subject: x1, object: x5)
    count exactly 1 [x6: graph transition]
      scope
        reach#2(subject: x6, object: x5)
  when [x8: graph]
    in(x1, x8)
    request(e1, graph runner.run, subject: x7, object: x8)
  response
    not [x10: node run]
      of(x10, x5)
      keep(e2, subject: x9, object: x10)
```

## r16
From: i1344 r16.

```reading
While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds two restrictions that a read object satisfies, when the specification service runs the graph, the graph runner shall keep a node run of the graph node that takes the read object.
shall [x8: service the specification service (constant), x9: service the graph runner (constant)]
  while [x1: graph, x2: graph transition, x3: fan-out, x4: graph node, x5: restriction, x6: read object, x7: restriction]
    in(x3, x2)
    in(x2, x1)
    reach#2(subject: x2, object: x4)
    satisfy#3(subject: x6, object: x5)
    in(x5, x3)
    distinct(x7, x5)
    satisfy#3(subject: x6, object: x7)
    in(x7, x3)
  when
    request(e1, graph runner.run, subject: x8, object: x1)
  response [x10: node run]
    of(x10, x4)
    take#3(subject: x10, object: x6)
    keep(e2, subject: x9, object: x10)
```

## r17
From: i1344 r17.

```reading
While a graph holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds a restriction that a read object satisfies and the fan-out holds another restriction that the read object does not satisfy, if the specification service runs the graph, then the graph runner shall not keep a node run of the graph node that takes the read object.
shall [x8: service the specification service (constant), x9: service the graph runner (constant)]
  while [x1: graph, x2: graph transition, x3: fan-out, x4: graph node, x5: restriction, x6: read object, x7: restriction]
    in(x3, x2)
    in(x2, x1)
    reach#2(subject: x2, object: x4)
    satisfy#3(subject: x6, object: x5)
    in(x5, x3)
    distinct(x7, x5)
    not
      satisfy#3(subject: x6, object: x7)
    in(x7, x3)
  if
    request(e1, graph runner.run, subject: x8, object: x1)
  response
    not [x10: node run]
      of(x10, x4)
      take#3(subject: x10, object: x6)
      keep(e2, subject: x9, object: x10)
```

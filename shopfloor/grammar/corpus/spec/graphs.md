# graphs: every live line with its intended reading

## r1
From: i1223 r1.

```reading
While a requirement in a specification governs an operation, when the person compiles the specification, the specification service shall return a graph that holds a graph node for the operation that holds every operation outcome of the operation.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation]
    in(x1, x2)
    govern(subject: x1, object: x3)
  when
    request(e1, specification.compile, subject: x4, object: x2)
  response [x6: graph, x7: graph node]
    for(x7, x3)
    every [x8: operation outcome]
      of(x8, x3)
      scope
        in(x8, x7)
    in(x7, x6)
    return(e2, subject: x5, object: x6)
```

## r2
From: i1223 r2.

```reading
While a requirement in a specification requests an operation, when the person compiles the specification, the specification service shall return a graph that holds a graph node for the operation that holds every operation outcome of the operation.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation]
    in(x1, x2)
    request(subject: x1, object: x3)
  when
    request(e1, specification.compile, subject: x4, object: x2)
  response [x6: graph, x7: graph node]
    for(x7, x3)
    every [x8: operation outcome]
      of(x8, x3)
      scope
        in(x8, x7)
    in(x7, x6)
    return(e2, subject: x5, object: x6)
```

## r3
From: i1223 r3.

```reading
While a requirement in a specification has a replied operation, when the person compiles the specification, the specification service shall return a graph that holds a graph node for the replied operation that holds every operation outcome of the replied operation.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: replied operation]
    in(x1, x2)
    of(x3, x1)
  when
    request(e1, specification.compile, subject: x4, object: x2)
  response [x6: graph, x7: graph node]
    for(x7, x3)
    every [x8: operation outcome]
      of(x8, x3)
      scope
        in(x8, x7)
    in(x7, x6)
    return(e2, subject: x5, object: x6)
```

## r4
From: i1223 r4.

```reading
While a requirement in a specification requests an operation and the requirement governs another operation, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that leaves a graph node for the operation.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: operation]
    in(x1, x2)
    request(subject: x1, object: x3)
    distinct(x4, x3)
    govern(subject: x1, object: x4)
  when
    request(e1, specification.compile, subject: x5, object: x2)
  response [x7: graph, x8: graph transition, x9: graph node]
    for(x8, x1)
    for(x9, x4)
    leave(subject: x8, object: x9)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r5
From: i1223 r5.

```reading
While a requirement in a specification requests an operation and the requirement has a replied operation, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that leaves a graph node for the replied operation.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: replied operation]
    in(x1, x2)
    request(subject: x1, object: x3)
    of(x4, x1)
  when
    request(e1, specification.compile, subject: x5, object: x2)
  response [x7: graph, x8: graph transition, x9: graph node]
    for(x8, x1)
    for(x9, x4)
    leave(subject: x8, object: x9)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r6
From: i1223 r6.

```reading
While a requirement in a specification requests an operation and the requirement has a trigger, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that reaches a graph node for the operation.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: trigger]
    in(x1, x2)
    request(subject: x1, object: x3)
    of(x4, x1)
  when
    request(e1, specification.compile, subject: x5, object: x2)
  response [x7: graph, x8: graph transition, x9: graph node]
    for(x8, x1)
    for(x9, x3)
    reach#2(subject: x8, object: x9)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r7
From: i1223 r7.

```reading
While a requirement in a specification requests an operation and the requirement handles an operation outcome, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that holds the operation outcome.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: operation outcome]
    in(x1, x2)
    request(subject: x1, object: x3)
    handle(subject: x1, object: x4)
  when
    request(e1, specification.compile, subject: x5, object: x2)
  response [x7: graph, x8: graph transition]
    for(x8, x1)
    in(x4, x8)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r8
From: i1223 r8.

```reading
While a requirement in a specification requests an operation and the requirement has a replied reason, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that holds the replied reason.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: replied reason]
    in(x1, x2)
    request(subject: x1, object: x3)
    of(x4, x1)
  when
    request(e1, specification.compile, subject: x5, object: x2)
  response [x7: graph, x8: graph transition]
    for(x8, x1)
    in(x4, x8)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r9
From: i1223 r9.

```reading
While a requirement in a specification requests an operation and the requirement has a precondition, when the person compiles the specification, the specification service shall return a graph that holds a graph transition for the requirement that holds the precondition.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: precondition]
    in(x1, x2)
    request(subject: x1, object: x3)
    of(x4, x1)
  when
    request(e1, specification.compile, subject: x5, object: x2)
  response [x7: graph, x8: graph transition]
    for(x8, x1)
    in(x4, x8)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r10
From: i1223 r10.

```reading
While a requirement in a specification requests an operation that has an operation outcome that no requirement handles, when the person compiles the specification, the specification service shall return a graph and name the operation outcome.
shall [x6: agent the person (constant), x7: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: operation outcome]
    in(x1, x2)
    not [x5: requirement]
      handle(subject: x5, object: x4)
    of(x4, x3)
    request(subject: x1, object: x3)
  when
    request(e1, specification.compile, subject: x6, object: x2)
  response [x8: graph]
    return(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
```

## r11
From: i1223 r11.

```reading
While a service triggers a requirement in a specification and the requirement governs an operation that no requirement requests, when the person compiles the specification, the specification service shall return a graph and name the operation.
shall [x6: agent the person (constant), x7: service the specification service (constant)]
  while [x1: service, x2: requirement, x3: specification, x4: operation]
    in(x2, x3)
    trigger(subject: x1, object: x2)
    not [x5: requirement]
      request(subject: x5, object: x4)
    govern(subject: x2, object: x4)
  when
    request(e1, specification.compile, subject: x6, object: x3)
  response [x8: graph]
    return(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
```

## r12
From: i1223 r12.

```reading
When the person compiles a specification with the Mermaid format, the specification service shall return a graph that conforms to the Mermaid flowchart.
shall [x1: agent the person (constant), x3: service the specification service (constant), x5: artifact the Mermaid flowchart (constant)]
  when [x2: specification]
    request(e1, specification.compile, subject: x1, object: x2)
    param(e1, Mermaid format, on)
  response [x4: graph]
    conforms(x4, x5)
    return(e2, subject: x3, object: x4)
```

## r13
From: i1223 r13.

```reading
While a requirement of a capability governs an operation, when the person compiles a specification with the capability, the specification service shall return a graph that holds a graph node for the operation that holds every operation outcome of the operation.
shall [x4: agent the person (constant), x6: service the specification service (constant)]
  while [x1: requirement, x2: capability, x3: operation]
    of(x1, x2)
    govern(subject: x1, object: x3)
  when [x5: specification]
    request(e1, specification.compile, subject: x4, object: x5)
    param(e1, capability, x2)
  response [x7: graph, x8: graph node]
    for(x8, x3)
    every [x9: operation outcome]
      of(x9, x3)
      scope
        in(x9, x8)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r14
From: i1223 r14.

```reading
While a requirement in a specification governs an operation that has an operation outcome that no requirement handles, when the person compiles the specification, the specification service shall return a graph and name the operation outcome.
shall [x6: agent the person (constant), x7: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: operation outcome]
    in(x1, x2)
    not [x5: requirement]
      handle(subject: x5, object: x4)
    of(x4, x3)
    govern(subject: x1, object: x3)
  when
    request(e1, specification.compile, subject: x6, object: x2)
  response [x8: graph]
    return(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
```

## r15
From: i1255 r15.

```reading
When the person compiles a specification with the gherkin target, the specification service shall generate the feature of every capability in the specification.
shall [x1: agent the person (constant), x3: compile target the gherkin target (constant), x4: service the specification service (constant)]
  when [x2: specification]
    request(e1, specification.compile, subject: x1, object: x2)
    param(e1, compile target, x3)
  response
    every [x5: capability]
      in(x5, x2)
      scope [x6: feature]
        of(x6, x5)
        request(e2, scenarios.generate, subject: x4, object: x6)
```

## r18
From: i1255 r18.

```reading
If the person compiles a specification with a compile target that the compiler does not have, then the specification service shall refuse the request and name the compile target and every compile target of the compiler.
shall [x1: agent the person (constant), x4: compiler "the compiler of the specification service" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: specification, x3: compile target]
    not
      of(x3, x4)
    request(e1, specification.compile, subject: x1, object: x2)
    param(e1, compile target, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
    every [x7: compile target]
      of(x7, x4)
      scope
        name(e4, subject: x5, object: x7)
```

## r19
From: i1255 r19.

```reading
When the person compiles a specification with the graph target and the Mermaid format, the specification service shall return a graph that conforms to the Mermaid flowchart.
shall [x1: agent the person (constant), x3: compile target the graph target (constant), x4: service the specification service (constant), x6: artifact the Mermaid flowchart (constant)]
  when [x2: specification]
    request(e1, specification.compile, subject: x1, object: x2)
    param(e1, compile target, x3)
    param(e1, Mermaid format, on)
  response [x5: graph]
    conforms(x5, x6)
    return(e2, subject: x4, object: x5)
```

## r23
From: i1256 r23.

```reading
While a requirement in a specification requests an operation that has a graph declaration, when the person compiles the specification with the graph target and an operation whose graph declaration holds the requirement, the specification service shall return a graph that holds a graph transition for the requirement that reaches a graph node for an operation that the requirement requests.
shall [x5: agent the person (constant), x6: compile target the graph target (constant), x9: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: graph declaration]
    in(x1, x2)
    of(x4, x3)
    request(subject: x1, object: x3)
  when [x7: operation, x8: graph declaration]
    of(x8, x7)
    in(x1, x8)
    request(e1, specification.compile, subject: x5, object: x2)
    param(e1, compile target, x6)
    param(e1, operation, x7)
  response [x10: graph, x11: graph transition, x12: graph node, x13: operation]
    for(x11, x1)
    request(subject: x1, object: x13)
    for(x12, x13)
    reach#2(subject: x11, object: x12)
    in(x11, x10)
    return(e2, subject: x9, object: x10)
```

## r24
From: i1256 r24.

```reading
If the person compiles a specification with the graph target and an operation that has no graph declaration, then the specification service shall refuse the request and name the operation and every graph declaration in the specification.
shall [x1: agent the person (constant), x3: compile target the graph target (constant), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  if [x2: specification, x4: operation]
    not [x5: graph declaration]
      of(x5, x4)
    request(e1, specification.compile, subject: x1, object: x2)
    param(e1, compile target, x3)
    param(e1, operation, x4)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
    every [x8: graph declaration]
      in(x8, x2)
      scope
        name(e4, subject: x6, object: x8)
```

## r25
From: i1256 r25.

```reading
While a graph declaration of an operation holds a requirement in a specification, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement.
shall [x5: agent the person (constant), x6: compile target the graph target (constant), x7: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
  when
    request(e1, specification.compile, subject: x5, object: x4)
    param(e1, compile target, x6)
    param(e1, operation, x2)
  response [x8: graph, x9: graph transition]
    for(x9, x3)
    in(x9, x8)
    return(e2, subject: x7, object: x8)
```

## r26
From: i1256 r26.

```reading
While an operation has a graph declaration and a requirement in a specification that the graph declaration does not hold exists, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that does not hold the requirement.
shall [x5: agent the person (constant), x6: compile target the graph target (constant), x7: service the specification service (constant)]
  while [x1: operation, x2: graph declaration, x3: requirement, x4: specification]
    of(x2, x1)
    in(x3, x4)
    not
      in(x3, x2)
    exists(x3)
  when
    request(e1, specification.compile, subject: x5, object: x4)
    param(e1, compile target, x6)
    param(e1, operation, x1)
  response [x8: graph]
    not
      in(x3, x8)
    return(e2, subject: x7, object: x8)
```

## r36
From: i1268 r36.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement reaches an operation outcome of the operation, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement that reaches an exit node for the operation outcome.
shall [x6: agent the person (constant), x7: compile target the graph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: operation outcome]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    of(x5, x2)
    reach#3(subject: x3, object: x5)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: graph, x10: graph transition, x11: exit node]
    for(x10, x3)
    for(x11, x5)
    reach#2(subject: x10, object: x11)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
```

## r37
From: i1268 r37.

```reading
While an operation has a graph declaration and the operation has an operation outcome that no requirement in the graph declaration reaches, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph that holds a missing exit for the operation outcome.
shall [x5: agent the person (constant), x7: compile target the graph target (constant), x8: service the specification service (constant)]
  while [x1: operation, x2: graph declaration, x3: operation outcome]
    of(x2, x1)
    not [x4: requirement]
      in(x4, x2)
      reach#3(subject: x4, object: x3)
    of(x3, x1)
  when [x6: specification]
    request(e1, specification.compile, subject: x5, object: x6)
    param(e1, compile target, x7)
    param(e1, operation, x1)
  response [x9: graph, x10: missing exit]
    for(x10, x3)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
```

## r46
From: i1261 r46.

```reading
If the person compiles a specification with the gherkin target and an operation, then the specification service shall refuse the request and name the operation and the gherkin target.
shall [x1: agent the person (constant), x3: compile target the gherkin target (constant), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: specification, x4: operation]
    request(e1, specification.compile, subject: x1, object: x2)
    param(e1, compile target, x3)
    param(e1, operation, x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x4)
    name(e4, subject: x5, object: x3)
```

## r47
From: i1261 r47.

```reading
If the person compiles a specification with the gherkin target and the Mermaid format, then the specification service shall refuse the request and name the Mermaid format and the gherkin target.
shall [x1: agent the person (constant), x3: compile target the gherkin target (constant), x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical), x6: parameter Mermaid format (constant)]
  if [x2: specification]
    request(e1, specification.compile, subject: x1, object: x2)
    param(e1, compile target, x3)
    param(e1, Mermaid format, on)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x6)
    name(e4, subject: x4, object: x3)
```

## r61
From: i1295 r61.

```reading
When the graph runner completes the request to run a graph, the specification service shall keep every node run of the graph.
shall [x1: service the graph runner (constant), x4: service the specification service (constant)]
  when [x2: request, x3: graph]
    request(x2, graph runner.run, object: x3)
    complete(e1, subject: x1, object: x2)
  response
    every [x5: node run]
      of(x5, x3)
      scope
        keep(e2, subject: x4, object: x5)
```

## r62
From: i1295 r62.

```reading
If the graph runner refuses the request to run a graph, then the specification service shall keep every node run of the graph.
shall [x1: service the graph runner (constant), x4: service the specification service (constant)]
  if [x2: request, x3: graph]
    request(x2, graph runner.run, object: x3)
    refuse(e1, subject: x1, object: x2)
  response
    every [x5: node run]
      of(x5, x3)
      scope
        keep(e2, subject: x4, object: x5)
```

## r65
From: i1344 r65.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement uses `fan-out-request` and `rc-whose-and`, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement that holds a fan-out that holds two restrictions.
shall [x5: thing `fan-out-request` (parameter), x6: thing `rc-whose-and` (parameter), x7: agent the person (constant), x8: compile target the graph target (constant), x9: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    use(subject: x3, object: x5)
    use(subject: x3, object: x6)
  when
    request(e1, specification.compile, subject: x7, object: x4)
    param(e1, compile target, x8)
    param(e1, operation, x2)
  response [x10: graph, x11: graph transition, x12: fan-out, x13: restriction, x14: restriction]
    for(x11, x3)
    in(x13, x12)
    distinct(x14, x13)
    in(x14, x12)
    in(x12, x11)
    in(x11, x10)
    return(e2, subject: x9, object: x10)
```

## r66
From: i1382 r66.

```reading
While a graph declaration of an operation holds a requirement in a specification and no routing decision of the graph declaration takes the requirement, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph and name the requirement.
shall [x6: agent the person (constant), x7: compile target the graph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    not [x5: routing decision]
      of(x5, x1)
      take#5(subject: x5, object: x3)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: graph]
    return(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
```

## r67
From: i1382 r67.

```reading
While a graph declaration of an operation has a routing decision that takes a requirement that the graph declaration does not hold, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph and name the routing decision and the requirement.
shall [x5: agent the person (constant), x7: compile target the graph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: routing decision, x4: requirement]
    of(x1, x2)
    not
      in(x4, x1)
    take#5(subject: x3, object: x4)
    of(x3, x1)
  when [x6: specification]
    request(e1, specification.compile, subject: x5, object: x6)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: graph]
    return(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
    name(e4, subject: x8, object: x4)
```

## r68
From: i1382 r68.

```reading
While a graph declaration of an operation holds a requirement in a specification and no routing decision of the graph declaration takes the requirement, if the person compiles the specification with the langgraph target and the operation, then the specification service shall refuse the request and name the requirement.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    not [x5: routing decision]
      of(x5, x1)
      take#5(subject: x5, object: x3)
  if
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
```

## r69
From: i1382 r69.

```reading
While a graph declaration of an operation has a routing decision that takes a requirement that the graph declaration does not hold, if the person compiles a specification with the langgraph target and the operation, then the specification service shall refuse the request and name the routing decision and the requirement.
shall [x5: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: graph declaration, x2: operation, x3: routing decision, x4: requirement]
    of(x1, x2)
    not
      in(x4, x1)
    take#5(subject: x3, object: x4)
    of(x3, x1)
  if [x6: specification]
    request(e1, specification.compile, subject: x5, object: x6)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
    name(e4, subject: x8, object: x4)
```

## r70
Retires: r60. From: i1383 r70.

```reading
When the person starts a graph with a shared referent, the specification service shall run the graph with the shared referent.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: graph, x3: shared referent]
    request(e1, specification.start, subject: x1, object: x2)
    param(e1, shared referent, x3)
  response
    request(e2, graph runner.run, subject: x4, object: x2)
    param(e2, shared referent, x3)
```

## r71
From: i1393 r71.

```reading
While a requirement in a specification requests an operation that has an operation outcome and a graph declaration of another operation holds the requirement and no requirement in the graph declaration handles the operation outcome, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph and name the operation outcome.
shall [x8: agent the person (constant), x9: compile target the graph target (constant), x10: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: operation outcome, x5: graph declaration, x6: operation]
    in(x1, x2)
    of(x4, x3)
    request(subject: x1, object: x3)
    distinct(x6, x3)
    of(x5, x6)
    in(x1, x5)
    not [x7: requirement]
      in(x7, x5)
      handle(subject: x7, object: x4)
  when
    request(e1, specification.compile, subject: x8, object: x2)
    param(e1, compile target, x9)
    param(e1, operation, x6)
  response [x11: graph]
    return(e2, subject: x10, object: x11)
    name(e3, subject: x10, object: x4)
```

## r72
From: i1393 r72.

```reading
While a requirement in a specification requests an operation that has an operation outcome that has a replied reason and a graph declaration of another operation holds the requirement and no requirement in the graph declaration has the replied reason, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph and name the operation outcome and the replied reason.
shall [x9: agent the person (constant), x10: compile target the graph target (constant), x11: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: operation outcome, x5: replied reason, x6: graph declaration, x7: operation]
    in(x1, x2)
    of(x5, x4)
    of(x4, x3)
    request(subject: x1, object: x3)
    distinct(x7, x3)
    of(x6, x7)
    in(x1, x6)
    not [x8: requirement]
      in(x8, x6)
      of(x5, x8)
  when
    request(e1, specification.compile, subject: x9, object: x2)
    param(e1, compile target, x10)
    param(e1, operation, x7)
  response [x12: graph]
    return(e2, subject: x11, object: x12)
    name(e3, subject: x11, object: x4)
    name(e4, subject: x11, object: x5)
```

## r73
From: i1405 r73.

```reading
While a requirement in a specification requests an operation that has an operation outcome and a graph declaration of another operation holds the requirement and no requirement in the graph declaration handles the operation outcome, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph and name the operation outcome.
shall [x8: agent the person (constant), x9: compile target the langgraph target (constant), x10: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: operation outcome, x5: graph declaration, x6: operation]
    in(x1, x2)
    of(x4, x3)
    request(subject: x1, object: x3)
    distinct(x6, x3)
    of(x5, x6)
    in(x1, x5)
    not [x7: requirement]
      in(x7, x5)
      handle(subject: x7, object: x4)
  when
    request(e1, specification.compile, subject: x8, object: x2)
    param(e1, compile target, x9)
    param(e1, operation, x6)
  response [x11: graph]
    return(e2, subject: x10, object: x11)
    name(e3, subject: x10, object: x4)
```

## r74
From: i1405 r74.

```reading
While a requirement in a specification requests an operation that has an operation outcome that has a replied reason and a graph declaration of another operation holds the requirement and no requirement in the graph declaration has the replied reason, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph and name the operation outcome and the replied reason.
shall [x9: agent the person (constant), x10: compile target the langgraph target (constant), x11: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: operation outcome, x5: replied reason, x6: graph declaration, x7: operation]
    in(x1, x2)
    of(x5, x4)
    of(x4, x3)
    request(subject: x1, object: x3)
    distinct(x7, x3)
    of(x6, x7)
    in(x1, x6)
    not [x8: requirement]
      in(x8, x6)
      of(x5, x8)
  when
    request(e1, specification.compile, subject: x9, object: x2)
    param(e1, compile target, x10)
    param(e1, operation, x7)
  response [x12: graph]
    return(e2, subject: x11, object: x12)
    name(e3, subject: x11, object: x4)
    name(e4, subject: x11, object: x5)
```

## r75
Retires: r38. From: i1406 r75.

```reading
While an operation has a graph declaration and the operation has an operation outcome, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph that holds an exit node for the operation outcome and not name the operation outcome.
shall [x4: agent the person (constant), x6: compile target the graph target (constant), x7: service the specification service (constant)]
  while [x1: operation, x2: graph declaration, x3: operation outcome]
    of(x2, x1)
    of(x3, x1)
  when [x5: specification]
    request(e1, specification.compile, subject: x4, object: x5)
    param(e1, compile target, x6)
    param(e1, operation, x1)
  response [x8: graph, x9: exit node]
    for(x9, x3)
    in(x9, x8)
    return(e2, subject: x7, object: x8)
    not
      name(e3, subject: x7, object: x3)
```

## r76
Retires: r22. From: i1406 r76.

```reading
While an operation has a graph declaration, when the person compiles a specification with the graph target and the operation, the specification service shall not name a gap that does not conform to the gap form and return a graph whose entry node holds every operation outcome of the operation.
shall [x3: agent the person (constant), x5: compile target the graph target (constant), x6: service the specification service (constant), x8: artifact the gap form (constant)]
  while [x1: operation, x2: graph declaration]
    of(x2, x1)
  when [x4: specification]
    request(e1, specification.compile, subject: x3, object: x4)
    param(e1, compile target, x5)
    param(e1, operation, x1)
  response [x9: graph, x10: entry node]
    not [x7: gap]
      not
        conforms(x7, x8)
      name(e2, subject: x6, object: x7)
    of(x10, x9)
    every [x11: operation outcome]
      of(x11, x1)
      scope
        in(x11, x10)
    return(e3, subject: x6, object: x9)
```

## r77
From: i1276 r77.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement reaches an operation outcome that the operation does not have, when the person compiles the specification with the graph target and the operation, the specification service shall return a graph that holds a graph transition for the requirement that reaches an exit node for the operation outcome and name the operation outcome.
shall [x6: agent the person (constant), x7: compile target the graph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: operation outcome]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    not
      of(x5, x2)
    reach#3(subject: x3, object: x5)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: graph, x10: graph transition, x11: exit node]
    for(x10, x3)
    for(x11, x5)
    reach#2(subject: x10, object: x11)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x5)
```

## r78
From: i1276 r78.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement reaches an operation outcome that the operation does not have, when the person compiles the specification with the graph target and the operation and the Mermaid format, the specification service shall return a graph that conforms to the Mermaid flowchart and name the operation outcome.
shall [x6: agent the person (constant), x7: compile target the graph target (constant), x8: service the specification service (constant), x10: artifact the Mermaid flowchart (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: operation outcome]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    not
      of(x5, x2)
    reach#3(subject: x3, object: x5)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
    param(e1, Mermaid format, on)
  response [x9: graph]
    conforms(x9, x10)
    return(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x5)
```

## r81
From: i1546 r81.

```reading
While this specification holds a graph declaration for an operation, when the person renews a shipped graph for the operation, the specification service shall keep a shipped graph that does not differ from the graph declaration.
shall [x1: specification "the specification of this bounded context" (indexical), x4: agent the person (constant), x6: service the specification service (constant)]
  while [x2: graph declaration, x3: operation]
    for(x2, x3)
    in(x2, x1)
  when [x5: shipped graph]
    for(x5, x3)
    request(e1, specification.renew graph, subject: x4, object: x5)
  response [x7: shipped graph]
    not
      differ#2(subject: x7, from: x2)
    keep(e2, subject: x6, object: x7)
```

## r82
From: i1546 r82.

```reading
While this specification holds a graph declaration for an operation and a shipped graph for the operation differs from the graph declaration, if the person renews the shipped graph with the audit, then the specification service shall fail the check, name the shipped graph and change no file.
shall [x1: specification "the specification of this bounded context" (indexical), x5: agent the person (constant), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x2: graph declaration, x3: operation, x4: shipped graph]
    for(x2, x3)
    in(x2, x1)
    for(x4, x3)
    differ#2(subject: x4, from: x2)
  if
    request(e1, specification.renew graph, subject: x5, object: x4)
    param(e1, audit, on)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
    not [x8: file]
      change(e4, subject: x6, object: x8)
```

## r83
From: i1658 r83.

```reading
When the person starts a graph node for a request, the specification service shall run the graph node for the request.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: graph node, x3: request]
    request(e1, specification.start node, subject: x1, object: x2, for: x3)
  response
    request(e2, graph runner.run node, subject: x4, object: x2, for: x3)
```

## r84
From: i1659 r84.

```reading
When the graph runner completes the request to run a graph node for a request, the specification service shall return the node run.
shall [x1: service the graph runner (constant), x5: service the specification service (constant)]
  when [x2: request, x3: graph node, x4: request]
    request(x2, graph runner.run node, object: x3, for: x4)
    complete(e1, subject: x1, object: x2)
  response [x6: node run]
    of(x6, x3)
    return(e2, subject: x5, object: x6)
```

## r85
From: i1724 r85.

```reading
While an adapter contract holds a node binding for an operation and the node binding grants an agent tool and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent tool.
shall [x9: agent the person (constant), x10: compile target the langgraph target (constant), x11: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent tool, x5: requirement, x6: specification, x7: graph declaration, x8: operation]
    for(x2, x3)
    in(x2, x1)
    grant(subject: x2, object: x4)
    in(x5, x6)
    request(subject: x5, object: x3)
    distinct(x8, x3)
    of(x7, x8)
    in(x5, x7)
  when
    request(e1, specification.compile, subject: x9, object: x6)
    param(e1, compile target, x10)
    param(e1, operation, x8)
  response [x12: graph, x13: graph node, x14: operation]
    request(subject: x5, object: x14)
    for(x13, x14)
    of(x4, x13)
    in(x13, x12)
    return(e2, subject: x11, object: x12)
```

## r86
From: i1724 r86.

```reading
While an adapter contract holds a node binding for an operation and the node binding has a reviewer and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the reviewer.
shall [x9: agent the person (constant), x10: compile target the langgraph target (constant), x11: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: reviewer, x5: requirement, x6: specification, x7: graph declaration, x8: operation]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    in(x5, x6)
    request(subject: x5, object: x3)
    distinct(x8, x3)
    of(x7, x8)
    in(x5, x7)
  when
    request(e1, specification.compile, subject: x9, object: x6)
    param(e1, compile target, x10)
    param(e1, operation, x8)
  response [x12: graph, x13: graph node, x14: operation]
    request(subject: x5, object: x14)
    for(x13, x14)
    of(x4, x13)
    in(x13, x12)
    return(e2, subject: x11, object: x12)
```

## r87
From: i1724 r87.

```reading
While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has an agent model and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent model.
shall [x11: agent the person (constant), x12: compile target the langgraph target (constant), x13: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: settings file, x5: node setting, x6: agent model, x7: requirement, x8: specification, x9: graph declaration, x10: operation]
    for(x2, x3)
    in(x2, x1)
    in(x5, x4)
    override#2(subject: x5, object: x2)
    of(x6, x5)
    in(x7, x8)
    request(subject: x7, object: x3)
    distinct(x10, x3)
    of(x9, x10)
    in(x7, x9)
  when
    request(e1, specification.compile, subject: x11, object: x8)
    param(e1, compile target, x12)
    param(e1, operation, x10)
  response [x14: graph, x15: graph node, x16: operation]
    request(subject: x7, object: x16)
    for(x15, x16)
    of(x6, x15)
    in(x15, x14)
    return(e2, subject: x13, object: x14)
```

## r88
Retires: r79. From: i1724 r88.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has an agent model and no node setting that has an agent model overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent model.
shall [x13: agent the person (constant), x14: compile target the langgraph target (constant), x15: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x5: settings file, x6: agent model, x9: requirement, x10: specification, x11: graph declaration, x12: operation]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    in(x4, x5)
    of(x6, x4)
    not [x7: node setting, x8: agent model]
      of(x8, x7)
      override#2(subject: x7, object: x2)
    in(x9, x10)
    request(subject: x9, object: x3)
    distinct(x12, x3)
    of(x11, x12)
    in(x9, x11)
  when
    request(e1, specification.compile, subject: x13, object: x10)
    param(e1, compile target, x14)
    param(e1, operation, x12)
  response [x16: graph, x17: graph node, x18: operation]
    request(subject: x9, object: x18)
    for(x17, x18)
    of(x6, x17)
    in(x17, x16)
    return(e2, subject: x15, object: x16)
```

## r89
From: i1724 r89.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and no settings file holds the agent role and no node setting that has an agent model overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has an agent model whose variant is `opus`.
shall [x12: agent the person (constant), x13: compile target the langgraph target (constant), x14: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x8: requirement, x9: specification, x10: graph declaration, x11: operation]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    not [x5: settings file]
      in(x4, x5)
    not [x6: node setting, x7: agent model]
      of(x7, x6)
      override#2(subject: x6, object: x2)
    in(x8, x9)
    request(subject: x8, object: x3)
    distinct(x11, x3)
    of(x10, x11)
    in(x8, x10)
  when
    request(e1, specification.compile, subject: x12, object: x9)
    param(e1, compile target, x13)
    param(e1, operation, x11)
  response [x15: graph, x16: graph node, x17: operation, x18: agent model]
    request(subject: x8, object: x17)
    for(x16, x17)
    variant(x18) = `opus`
    of(x18, x16)
    in(x16, x15)
    return(e2, subject: x14, object: x15)
```

## r90
From: i1724 r90.

```reading
While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has an agent effort and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent effort.
shall [x11: agent the person (constant), x12: compile target the langgraph target (constant), x13: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: settings file, x5: node setting, x6: agent effort, x7: requirement, x8: specification, x9: graph declaration, x10: operation]
    for(x2, x3)
    in(x2, x1)
    in(x5, x4)
    override#2(subject: x5, object: x2)
    of(x6, x5)
    in(x7, x8)
    request(subject: x7, object: x3)
    distinct(x10, x3)
    of(x9, x10)
    in(x7, x9)
  when
    request(e1, specification.compile, subject: x11, object: x8)
    param(e1, compile target, x12)
    param(e1, operation, x10)
  response [x14: graph, x15: graph node, x16: operation]
    request(subject: x7, object: x16)
    for(x15, x16)
    of(x6, x15)
    in(x15, x14)
    return(e2, subject: x13, object: x14)
```

## r91
Retires: r80. From: i1724 r91.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has an agent effort and no node setting that has an agent effort overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the agent effort.
shall [x13: agent the person (constant), x14: compile target the langgraph target (constant), x15: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x5: settings file, x6: agent effort, x9: requirement, x10: specification, x11: graph declaration, x12: operation]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    in(x4, x5)
    of(x6, x4)
    not [x7: node setting, x8: agent effort]
      of(x8, x7)
      override#2(subject: x7, object: x2)
    in(x9, x10)
    request(subject: x9, object: x3)
    distinct(x12, x3)
    of(x11, x12)
    in(x9, x11)
  when
    request(e1, specification.compile, subject: x13, object: x10)
    param(e1, compile target, x14)
    param(e1, operation, x12)
  response [x16: graph, x17: graph node, x18: operation]
    request(subject: x9, object: x18)
    for(x17, x18)
    of(x6, x17)
    in(x17, x16)
    return(e2, subject: x15, object: x16)
```

## r92
From: i1724 r92.

```reading
While an adapter contract holds a node binding for an operation and a settings file holds a node setting and the node setting overrides the node binding and the node setting has a plugin agent and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the plugin agent.
shall [x11: agent the person (constant), x12: compile target the langgraph target (constant), x13: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: settings file, x5: node setting, x6: plugin agent, x7: requirement, x8: specification, x9: graph declaration, x10: operation]
    for(x2, x3)
    in(x2, x1)
    in(x5, x4)
    override#2(subject: x5, object: x2)
    of(x6, x5)
    in(x7, x8)
    request(subject: x7, object: x3)
    distinct(x10, x3)
    of(x9, x10)
    in(x7, x9)
  when
    request(e1, specification.compile, subject: x11, object: x8)
    param(e1, compile target, x12)
    param(e1, operation, x10)
  response [x14: graph, x15: graph node, x16: operation]
    request(subject: x7, object: x16)
    for(x15, x16)
    of(x6, x15)
    in(x15, x14)
    return(e2, subject: x13, object: x14)
```

## r93
From: i1724 r93.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and a settings file holds the agent role and the agent role has a plugin agent and no node setting that has a plugin agent overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the plugin agent.
shall [x13: agent the person (constant), x14: compile target the langgraph target (constant), x15: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x5: settings file, x6: plugin agent, x9: requirement, x10: specification, x11: graph declaration, x12: operation]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    in(x4, x5)
    of(x6, x4)
    not [x7: node setting, x8: plugin agent]
      of(x8, x7)
      override#2(subject: x7, object: x2)
    in(x9, x10)
    request(subject: x9, object: x3)
    distinct(x12, x3)
    of(x11, x12)
    in(x9, x11)
  when
    request(e1, specification.compile, subject: x13, object: x10)
    param(e1, compile target, x14)
    param(e1, operation, x12)
  response [x16: graph, x17: graph node, x18: operation]
    request(subject: x9, object: x18)
    for(x17, x18)
    of(x6, x17)
    in(x17, x16)
    return(e2, subject: x15, object: x16)
```

## r94
From: i1724 r94.

```reading
While an adapter contract holds a node binding for an operation and the node binding has an agent role and the node binding has a plugin agent and no settings file holds the agent role and no node setting that has a plugin agent overrides the node binding and a requirement in a specification requests the operation and a graph declaration of another operation holds the requirement, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a graph that holds a graph node for an operation that the requirement requests that has the plugin agent.
shall [x13: agent the person (constant), x14: compile target the langgraph target (constant), x15: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: agent role, x5: plugin agent, x9: requirement, x10: specification, x11: graph declaration, x12: operation]
    for(x2, x3)
    in(x2, x1)
    of(x4, x2)
    of(x5, x2)
    not [x6: settings file]
      in(x4, x6)
    not [x7: node setting, x8: plugin agent]
      of(x8, x7)
      override#2(subject: x7, object: x2)
    in(x9, x10)
    request(subject: x9, object: x3)
    distinct(x12, x3)
    of(x11, x12)
    in(x9, x11)
  when
    request(e1, specification.compile, subject: x13, object: x10)
    param(e1, compile target, x14)
    param(e1, operation, x12)
  response [x16: graph, x17: graph node, x18: operation]
    request(subject: x9, object: x18)
    for(x17, x18)
    of(x5, x17)
    in(x17, x16)
    return(e2, subject: x15, object: x16)
```

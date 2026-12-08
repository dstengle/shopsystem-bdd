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

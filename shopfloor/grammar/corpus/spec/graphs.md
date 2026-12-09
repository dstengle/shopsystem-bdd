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

## r22
From: i1256 r22.

```reading
While an operation has a graph declaration, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph whose entry node holds every operation outcome of the operation.
shall [x3: agent the person (constant), x5: compile target the graph target (constant), x6: service the specification service (constant)]
  while [x1: operation, x2: graph declaration]
    of(x2, x1)
  when [x4: specification]
    request(e1, specification.compile, subject: x3, object: x4)
    param(e1, compile target, x5)
    param(e1, operation, x1)
  response [x7: graph, x8: entry node]
    of(x8, x7)
    every [x9: operation outcome]
      of(x9, x1)
      scope
        in(x9, x8)
    return(e2, subject: x6, object: x7)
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

## r27
From: i1244 r27.

```reading
While a requirement in a specification requests an operation, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node for an operation that the requirement requests.
shall [x4: agent the person (constant), x5: compile target the langgraph target (constant), x8: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation]
    in(x1, x2)
    request(subject: x1, object: x3)
  when [x6: operation, x7: graph declaration]
    of(x7, x6)
    in(x1, x7)
    request(e1, specification.compile, subject: x4, object: x2)
    param(e1, compile target, x5)
    param(e1, operation, x6)
  response [x9: program, x10: graph node, x11: operation]
    request(subject: x1, object: x11)
    for(x10, x11)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
```

## r28
From: i1244 r28.

```reading
While a graph declaration of an operation holds a requirement in a specification, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement.
shall [x5: agent the person (constant), x6: compile target the langgraph target (constant), x7: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
  when
    request(e1, specification.compile, subject: x5, object: x4)
    param(e1, compile target, x6)
    param(e1, operation, x2)
  response [x8: program, x9: graph transition]
    for(x9, x3)
    in(x9, x8)
    return(e2, subject: x7, object: x8)
```

## r29
From: i1244 r29.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement handles an operation outcome, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement that holds the operation outcome.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: operation outcome]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    handle(subject: x3, object: x5)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: program, x10: graph transition]
    for(x10, x3)
    in(x5, x10)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
```

## r30
From: i1244 r30.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement has a replied reason, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement that holds the replied reason.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: replied reason]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    of(x5, x3)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: program, x10: graph transition]
    for(x10, x3)
    in(x5, x10)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
```

## r31
From: i1244 r31.

```reading
While a requirement in a specification requests an operation that has a node binding that invokes a script command, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that invokes the script command.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x10: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: node binding, x5: script command]
    in(x1, x2)
    invoke#2(subject: x4, object: x5)
    of(x4, x3)
    request(subject: x1, object: x3)
  when [x8: operation, x9: graph declaration]
    of(x9, x8)
    in(x1, x9)
    request(e1, specification.compile, subject: x6, object: x2)
    param(e1, compile target, x7)
    param(e1, operation, x8)
  response [x11: program, x12: graph node]
    invoke(subject: x12, object: x5)
    in(x12, x11)
    return(e2, subject: x10, object: x11)
```

## r32
From: i1244 r32.

```reading
While a requirement in a specification requests an operation that has a node binding that invokes a plugin agent, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that invokes the plugin agent.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x10: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: node binding, x5: plugin agent]
    in(x1, x2)
    invoke#2(subject: x4, object: x5)
    of(x4, x3)
    request(subject: x1, object: x3)
  when [x8: operation, x9: graph declaration]
    of(x9, x8)
    in(x1, x9)
    request(e1, specification.compile, subject: x6, object: x2)
    param(e1, compile target, x7)
    param(e1, operation, x8)
  response [x11: program, x12: graph node]
    invoke(subject: x12, object: x5)
    in(x12, x11)
    return(e2, subject: x10, object: x11)
```

## r33
From: i1244 r33.

```reading
While a requirement in a specification requests an operation that has no node binding, if the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, then the specification service shall refuse the request and name every operation that the requirement requests.
shall [x5: agent the person (constant), x6: compile target the langgraph target (constant), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: specification, x3: operation]
    in(x1, x2)
    not [x4: node binding]
      of(x4, x3)
    request(subject: x1, object: x3)
  if [x7: operation, x8: graph declaration]
    of(x8, x7)
    in(x1, x8)
    request(e1, specification.compile, subject: x5, object: x2)
    param(e1, compile target, x6)
    param(e1, operation, x7)
  response
    refuse(e2, subject: x9, object: x10)
    every [x11: operation]
      request(subject: x1, object: x11)
      scope
        name(e3, subject: x9, object: x11)
```

## r34
From: i1244 r34.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement has a precondition, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement that evaluates the logical form of the precondition.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: precondition]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    of(x5, x3)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: program, x10: graph transition, x11: logical form]
    for(x10, x3)
    of(x11, x5)
    evaluate(subject: x10, object: x11)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
```

## r35
From: i1244 r35.

```reading
If the person compiles a specification with the langgraph target and an operation whose graph declaration holds a requirement whose precondition refers to a model attribute that no read binding supplies, then the specification service shall refuse the request and name the model attribute.
shall [x1: agent the person (constant), x3: compile target the langgraph target (constant), x10: service the specification service (constant), x11: request "the request the trigger makes" (indexical)]
  if [x2: specification, x4: operation, x5: graph declaration, x6: requirement, x7: precondition, x8: model attribute]
    of(x5, x4)
    of(x7, x6)
    not [x9: read binding]
      supply(subject: x9, object: x8)
    refer#6(subject: x7, to: x8)
    in(x6, x5)
    request(e1, specification.compile, subject: x1, object: x2)
    param(e1, compile target, x3)
    param(e1, operation, x4)
  response
    refuse(e2, subject: x10, object: x11)
    name(e3, subject: x10, object: x8)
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

## r38
From: i1268 r38.

```reading
While an operation has a graph declaration and the operation has an operation outcome, when the person compiles a specification with the graph target and the operation, the specification service shall return a graph that holds an exit node for the operation outcome.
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
```

## r39
From: i1273 r39.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement has a shared referent, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement that binds the shared referent.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: shared referent]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    of(x5, x3)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: program, x10: graph transition]
    for(x10, x3)
    bind#2(subject: x10, object: x5)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
```

## r40
From: i1274 r40.

```reading
While the graph adapter contract holds a contract line that does not conform to the graph adapter contract form, if the person compiles a specification with the langgraph target, then the specification service shall refuse the request and name the contract line.
shall [x1: graph adapter contract "the graph adapter contract of the specification" (indexical), x3: artifact the graph adapter contract form (constant), x4: agent the person (constant), x6: compile target the langgraph target (constant), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: contract line]
    not
      conforms(x2, x3)
    in(x2, x1)
  if [x5: specification]
    request(e1, specification.compile, subject: x4, object: x5)
    param(e1, compile target, x6)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r43
From: i1277 r43.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement has a shared referent that the operation does not take, if the person compiles the specification with the langgraph target and the operation, then the specification service shall refuse the request and name the requirement and the shared referent.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: shared referent]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    not
      take#2(subject: x2, object: x5)
    of(x5, x3)
  if
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
    name(e4, subject: x8, object: x5)
```

## r44
From: i1277 r44.

```reading
While a program holds a graph transition for a requirement and the graph transition binds a shared referent, if the person runs the program without a shared referent, then the program runtime shall refuse the request and name the requirement and the shared referent.
shall [x5: agent the person (constant), x6: service the program runtime (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: program, x2: graph transition, x3: requirement, x4: shared referent]
    for(x2, x3)
    in(x2, x1)
    bind#2(subject: x2, object: x4)
  if
    request(e1, program runtime.run, subject: x5, object: x1)
    noparam(e1, shared referent)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
    name(e4, subject: x6, object: x4)
```

## r45
From: i1278 r45.

```reading
While the graph adapter contract holds a contract line that holds a read binding that supplies no model attribute, if the person compiles a specification with the langgraph target, then the specification service shall refuse the request and name the contract line.
shall [x1: graph adapter contract "the graph adapter contract of the specification" (indexical), x5: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x2: contract line, x3: read binding]
    not [x4: model attribute]
      supply(subject: x3, object: x4)
    in(x3, x2)
    in(x2, x1)
  if [x6: specification]
    request(e1, specification.compile, subject: x5, object: x6)
    param(e1, compile target, x7)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x2)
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

## r48
From: i1283 r48.

```reading
While a requirement in a specification requests an operation that has a node binding that grants a permission mode, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that grants the permission mode.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x10: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: node binding, x5: permission mode]
    in(x1, x2)
    grant(subject: x4, object: x5)
    of(x4, x3)
    request(subject: x1, object: x3)
  when [x8: operation, x9: graph declaration]
    of(x9, x8)
    in(x1, x9)
    request(e1, specification.compile, subject: x6, object: x2)
    param(e1, compile target, x7)
    param(e1, operation, x8)
  response [x11: program, x12: graph node]
    grant#2(subject: x12, object: x5)
    in(x12, x11)
    return(e2, subject: x10, object: x11)
```

## r49
From: i1283 r49.

```reading
While a requirement in a specification requests an operation that has a node binding that grants an allowed tool, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that grants the allowed tool.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x10: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: node binding, x5: allowed tool]
    in(x1, x2)
    grant(subject: x4, object: x5)
    of(x4, x3)
    request(subject: x1, object: x3)
  when [x8: operation, x9: graph declaration]
    of(x9, x8)
    in(x1, x9)
    request(e1, specification.compile, subject: x6, object: x2)
    param(e1, compile target, x7)
    param(e1, operation, x8)
  response [x11: program, x12: graph node]
    grant#2(subject: x12, object: x5)
    in(x12, x11)
    return(e2, subject: x10, object: x11)
```

## r51
From: i1286 r51.

```reading
While a program holds a graph transition that forwards a forwarded referent and the graph transition leaves a graph node that has a node run that takes a read object and the graph transition reaches another graph node, when the person runs the program, the program runtime shall keep a node run of the graph node that takes the read object.
shall [x8: agent the person (constant), x9: service the program runtime (constant)]
  while [x1: program, x2: graph transition, x3: forwarded referent, x4: graph node, x5: node run, x6: read object, x7: graph node]
    forward(subject: x2, object: x3)
    in(x2, x1)
    take#3(subject: x5, object: x6)
    of(x5, x4)
    leave(subject: x2, object: x4)
    distinct(x7, x4)
    reach#2(subject: x2, object: x7)
  when
    request(e1, program runtime.run, subject: x8, object: x1)
  response [x10: node run]
    of(x10, x7)
    take#3(subject: x10, object: x6)
    keep(e2, subject: x9, object: x10)
```

## r52
From: i1286 r52.

```reading
While a graph declaration of an operation holds a requirement in a specification and the logical form of the requirement holds a fan-out, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement that holds the fan-out.
shall [x7: agent the person (constant), x8: compile target the langgraph target (constant), x9: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: logical form, x6: fan-out]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    of(x5, x3)
    in(x6, x5)
  when
    request(e1, specification.compile, subject: x7, object: x4)
    param(e1, compile target, x8)
    param(e1, operation, x2)
  response [x10: program, x11: graph transition]
    for(x11, x3)
    in(x6, x11)
    in(x11, x10)
    return(e2, subject: x9, object: x10)
```

## r53
From: i1286 r53.

```reading
While a graph declaration of an operation holds a requirement in a specification and the requirement has a forwarded referent, when the person compiles the specification with the langgraph target and the operation, the specification service shall return a program that holds a graph transition for the requirement that forwards the forwarded referent.
shall [x6: agent the person (constant), x7: compile target the langgraph target (constant), x8: service the specification service (constant)]
  while [x1: graph declaration, x2: operation, x3: requirement, x4: specification, x5: forwarded referent]
    of(x1, x2)
    in(x3, x4)
    in(x3, x1)
    of(x5, x3)
  when
    request(e1, specification.compile, subject: x6, object: x4)
    param(e1, compile target, x7)
    param(e1, operation, x2)
  response [x9: program, x10: graph transition]
    for(x10, x3)
    forward(subject: x10, object: x5)
    in(x10, x9)
    return(e2, subject: x8, object: x9)
```

## r54
From: i1286 r54.

```reading
While a program holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds a read object, when the person runs the program, the program runtime shall keep a node run of the graph node that takes the read object.
shall [x6: agent the person (constant), x7: service the program runtime (constant)]
  while [x1: program, x2: graph transition, x3: fan-out, x4: graph node, x5: read object]
    in(x3, x2)
    in(x2, x1)
    reach#2(subject: x2, object: x4)
    in(x5, x3)
  when
    request(e1, program runtime.run, subject: x6, object: x1)
  response [x8: node run]
    of(x8, x4)
    take#3(subject: x8, object: x5)
    keep(e2, subject: x7, object: x8)
```

## r55
From: i1287 r55.

```reading
While a requirement in a specification requests an operation that has a node binding that invokes a plugin agent and the requirement has a trigger, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node for an operation that the requirement requests whose agent prompt holds the node reply of a graph transition for the requirement.
shall [x7: agent the person (constant), x8: compile target the langgraph target (constant), x11: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: node binding, x5: plugin agent, x6: trigger]
    in(x1, x2)
    invoke#2(subject: x4, object: x5)
    of(x4, x3)
    request(subject: x1, object: x3)
    of(x6, x1)
  when [x9: operation, x10: graph declaration]
    of(x10, x9)
    in(x1, x10)
    request(e1, specification.compile, subject: x7, object: x2)
    param(e1, compile target, x8)
    param(e1, operation, x9)
  response [x12: program, x13: graph node, x14: operation, x15: agent prompt, x16: graph transition, x17: node reply]
    request(subject: x1, object: x14)
    for(x13, x14)
    of(x15, x13)
    for(x16, x1)
    of(x17, x16)
    in(x17, x15)
    in(x13, x12)
    return(e2, subject: x11, object: x12)
```

## r56
From: i1287 r56.

```reading
While a requirement in a specification requests an operation that takes a referent and the operation has a node binding that invokes a plugin agent, when the person compiles the specification with the langgraph target and an operation whose graph declaration holds the requirement, the specification service shall return a program that holds a graph node that has an agent prompt for an operation that the requirement requests that holds the referent.
shall [x7: agent the person (constant), x8: compile target the langgraph target (constant), x11: service the specification service (constant)]
  while [x1: requirement, x2: specification, x3: operation, x4: referent, x5: node binding, x6: plugin agent]
    in(x1, x2)
    take#2(subject: x3, object: x4)
    request(subject: x1, object: x3)
    invoke#2(subject: x5, object: x6)
    of(x5, x3)
  when [x9: operation, x10: graph declaration]
    of(x10, x9)
    in(x1, x10)
    request(e1, specification.compile, subject: x7, object: x2)
    param(e1, compile target, x8)
    param(e1, operation, x9)
  response [x12: program, x13: graph node, x14: agent prompt, x15: operation]
    request(subject: x1, object: x15)
    for(x14, x15)
    in(x4, x14)
    of(x14, x13)
    in(x13, x12)
    return(e2, subject: x11, object: x12)
```

## r57
Retires: r50. From: i1290 r57.

```reading
While a program holds a graph node that ends with an operation outcome and no graph transition that leaves the graph node holds the operation outcome, if the person runs the program, then the program runtime shall refuse the request and name the graph node, the operation outcome, every node run of the program, the operation outcome of every node run of the program and the cost of every node run of the program.
shall [x5: agent the person (constant), x6: service the program runtime (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: program, x2: graph node, x3: operation outcome]
    end with(subject: x2, object: x3)
    in(x2, x1)
    not [x4: graph transition]
      leave(subject: x4, object: x2)
      in(x3, x4)
  if
    request(e1, program runtime.run, subject: x5, object: x1)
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

## r60
Retires: r58. From: i1294 r60.

```reading
While a program holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds a trigger referent, if the person runs the program without a trigger referent, then the program runtime shall refuse the request and name the graph node, the trigger referent, every node run of the program, the operation outcome of every node run of the program and the cost of every node run of the program.
shall [x6: agent the person (constant), x7: service the program runtime (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: program, x2: graph transition, x3: fan-out, x4: graph node, x5: trigger referent]
    in(x3, x2)
    in(x2, x1)
    reach#2(subject: x2, object: x4)
    in(x5, x3)
  if
    request(e1, program runtime.run, subject: x6, object: x1)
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

## r61
Retires: r59. From: i1294 r61.

```reading
While a program holds a graph transition that holds a fan-out and the graph transition reaches a graph node and the fan-out holds no read object, if the person runs the program, then the program runtime shall refuse the request and name the graph node, the fan-out, every node run of the program, the operation outcome of every node run of the program and the cost of every node run of the program.
shall [x6: agent the person (constant), x7: service the program runtime (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: program, x2: graph transition, x3: fan-out, x4: graph node]
    in(x3, x2)
    in(x2, x1)
    reach#2(subject: x2, object: x4)
    not [x5: read object]
      in(x5, x3)
  if
    request(e1, program runtime.run, subject: x6, object: x1)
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

## r62
From: i1284 r62.

```reading
While a read binding supplies a model attribute and the reply path of the read binding holds a read object that does not have the model attribute, if the program runtime reads the read binding with a shared referent, then the program runtime shall refuse the request and name the read binding, the read object and the model attribute.
shall [x5: service the program runtime (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: read binding, x2: model attribute, x3: reply path, x4: read object]
    supply(subject: x1, object: x2)
    of(x3, x1)
    not
      of(x2, x4)
    in(x4, x3)
  if [x6: shared referent]
    request(e1, program runtime.read, subject: x5, object: x1)
    param(e1, shared referent, x6)
  response
    refuse(e2, subject: x5, object: x7)
    name(e3, subject: x5, object: x1)
    name(e4, subject: x5, object: x4)
    name(e5, subject: x5, object: x2)
```

## r63
From: i1284 r63.

```reading
When the person runs a program with a shared referent, the program runtime shall read every read binding in the program with the shared referent.
shall [x1: agent the person (constant), x4: service the program runtime (constant)]
  when [x2: program, x3: shared referent]
    request(e1, program runtime.run, subject: x1, object: x2)
    param(e1, shared referent, x3)
  response
    every [x5: read binding]
      in(x5, x2)
      scope
        request(e2, program runtime.read, subject: x4, object: x5)
        param(e2, shared referent, x3)
```

## r64
From: i1284 r64.

```reading
When the program runtime reads a read binding with a shared referent, the program runtime shall return every read object in the reply path of the read binding.
shall [x1: service the program runtime (constant)]
  when [x2: read binding, x3: shared referent]
    request(e1, program runtime.read, subject: x1, object: x2)
    param(e1, shared referent, x3)
  response
    every [x4: read object, x5: reply path]
      of(x5, x2)
      in(x4, x5)
      scope
        return(e2, subject: x1, object: x4)
```

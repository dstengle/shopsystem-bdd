# product: every live line with its intended reading

## r1
From: b602 r1.

```reading
When the person declares a product with an id and a purpose, the product service shall keep the product and complete the request.
shall [x1: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  when [x2: product, x3: id, x4: purpose]
    request(e1, product.declare, subject: x1, object: x2)
    param(e1, id, x3)
    param(e1, purpose, x4)
  response
    keep(e2, subject: x5, object: x2)
    complete(e3, subject: x5, object: x6)
```

## r2
From: b602 r2.

```reading
When the person declares a product actor, the product service shall keep the product actor in the product and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: product "the product this bounded context belongs to" (indexical), x5: request "the request the trigger makes" (indexical)]
  when [x2: product actor]
    request(e1, product.declare actor, subject: x1, object: x2)
  response
    in(x2, x4)
    keep(e2, subject: x3, object: x2)
    complete(e3, subject: x3, object: x5)
```

## r3
From: b602 r3.

```reading
When the person declares a job with an id and a product actor and a job statement, the product service shall keep the job in the product and complete the request.
shall [x1: agent the person (constant), x6: service the product service (constant), x7: product "the product this bounded context belongs to" (indexical), x8: request "the request the trigger makes" (indexical)]
  when [x2: job, x3: id, x4: product actor, x5: job statement]
    request(e1, product.declare job, subject: x1, object: x2)
    param(e1, id, x3)
    param(e1, product actor, x4)
    param(e1, job statement, x5)
  response
    in(x2, x7)
    keep(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x8)
```

## r7
From: b602 r7.

```reading
If the person declares a job with a need that depends on the job, then the product service shall refuse the request and name the need.
shall [x1: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: need]
    depend on(subject: x3, object: x2)
    request(e1, product.declare job, subject: x1, object: x2)
    param(e1, need, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r8
From: b673 r8.

```reading
While this product holds a product detail, when the person declares a product with an id and a purpose, the product service shall keep the product detail in the product and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: product detail]
    in(x2, x1)
  when [x4: product, x5: id, x6: purpose]
    request(e1, product.declare, subject: x3, object: x4)
    param(e1, id, x5)
    param(e1, purpose, x6)
  response
    in(x2, x4)
    keep(e2, subject: x7, object: x2)
    complete(e3, subject: x7, object: x8)
```

## r9
From: b673 r9.

```reading
While this product holds a product detail, when the person declares a product actor, the product service shall keep the product detail in the product and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x2: product detail]
    in(x2, x1)
  when [x4: product actor]
    request(e1, product.declare actor, subject: x3, object: x4)
  response
    in(x2, x1)
    keep(e2, subject: x5, object: x2)
    complete(e3, subject: x5, object: x6)
```

## r10
From: b673 r10.

```reading
While this product holds a product detail, when the person declares a job with an id and a product actor and a job statement, the product service shall keep the product detail in the product and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x8: service the product service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x2: product detail]
    in(x2, x1)
  when [x4: job, x5: id, x6: product actor, x7: job statement]
    request(e1, product.declare job, subject: x3, object: x4)
    param(e1, id, x5)
    param(e1, product actor, x6)
    param(e1, job statement, x7)
  response
    in(x2, x1)
    keep(e2, subject: x8, object: x2)
    complete(e3, subject: x8, object: x9)
```

## r11
From: b673 r11.

```reading
While this product does not conform to the product form, if the person declares a product with an id and a purpose, then the product service shall refuse the request and name this product.
shall [x1: product "the product this bounded context belongs to" (indexical), x2: artifact the product form (constant), x3: agent the person (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  while
    not
      conforms(x1, x2)
  if [x4: product, x5: id, x6: purpose]
    request(e1, product.declare, subject: x3, object: x4)
    param(e1, id, x5)
    param(e1, purpose, x6)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x1)
```

## r12
From: b673 r12.

```reading
While this product does not conform to the product form, if the person declares a product actor, then the product service shall refuse the request and name this product.
shall [x1: product "the product this bounded context belongs to" (indexical), x2: artifact the product form (constant), x3: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    not
      conforms(x1, x2)
  if [x4: product actor]
    request(e1, product.declare actor, subject: x3, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r13
From: b673 r13.

```reading
While this product does not conform to the product form, if the person declares a job with an id and a product actor and a job statement, then the product service shall refuse the request and name this product.
shall [x1: product "the product this bounded context belongs to" (indexical), x2: artifact the product form (constant), x3: agent the person (constant), x8: service the product service (constant), x9: request "the request the trigger makes" (indexical)]
  while
    not
      conforms(x1, x2)
  if [x4: job, x5: id, x6: product actor, x7: job statement]
    request(e1, product.declare job, subject: x3, object: x4)
    param(e1, id, x5)
    param(e1, product actor, x6)
    param(e1, job statement, x7)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x1)
```

## r15
From: b642 r15.

```reading
When the person declares a subdomain with an id and a subdomain type and a job, the product service shall keep the subdomain in the product and complete the request.
shall [x1: agent the person (constant), x6: service the product service (constant), x7: product "the product this bounded context belongs to" (indexical), x8: request "the request the trigger makes" (indexical)]
  when [x2: subdomain, x3: id, x4: subdomain type, x5: job]
    request(e1, product.declare subdomain, subject: x1, object: x2)
    param(e1, id, x3)
    param(e1, subdomain type, x4)
    param(e1, job, x5)
  response
    in(x2, x7)
    keep(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x8)
```

## r19
From: b642 r19.

```reading
When the person declares a bounded context with an id and a subdomain and without a shop, the product service shall keep the bounded context in the product and complete the request.
shall [x1: agent the person (constant), x5: service the product service (constant), x6: product "the product this bounded context belongs to" (indexical), x7: request "the request the trigger makes" (indexical)]
  when [x2: bounded context, x3: id, x4: subdomain]
    request(e1, product.declare context, subject: x1, object: x2)
    param(e1, id, x3)
    param(e1, subdomain, x4)
    noparam(e1, shop)
  response
    in(x2, x6)
    keep(e2, subject: x5, object: x2)
    complete(e3, subject: x5, object: x7)
```

## r22
From: b675 r22.

```reading
When the person assigns a job to a bounded context, the product service shall keep the job in the bounded context and complete the request.
shall [x1: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: job, x3: bounded context]
    request(e1, product.assign, subject: x1, object: x2, to: x3)
  response
    in(x2, x3)
    keep(e2, subject: x4, object: x2)
    complete(e3, subject: x4, object: x5)
```

## r23
From: b675 r23.

```reading
While a bounded context holds a job, if the person assigns the job to a bounded context, then the product service shall refuse the request and name the job.
shall [x3: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: bounded context, x2: job]
    in(x2, x1)
  if [x4: bounded context]
    request(e1, product.assign, subject: x3, object: x2, to: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r24
From: b675 r24.

```reading
When the person maps a product actor with a bounded context and an actor, the product service shall keep the product actor in the bounded context and complete the request.
shall [x1: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  when [x2: product actor, x3: bounded context, x4: actor]
    request(e1, product.map, subject: x1, object: x2)
    param(e1, bounded context, x3)
    param(e1, actor, x4)
  response
    in(x2, x3)
    keep(e2, subject: x5, object: x2)
    complete(e3, subject: x5, object: x6)
```

## r25
From: b675 r25.

```reading
If the person maps a product actor that is not in the product, then the product service shall refuse the request and name the product actor.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: product actor]
    not
      in(x2, x3)
    request(e1, product.map, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r26
From: b644 r26.

```reading
While a requirement group serves a job and the requirement group has a requirement, when the person traces the job, the product service shall return the requirement.
shall [x4: agent the person (constant), x5: service the product service (constant)]
  while [x1: requirement group, x2: job, x3: requirement]
    serve(subject: x1, object: x2)
    of(x3, x1)
  when
    request(e1, product.trace, subject: x4, object: x2)
  response
    return(e2, subject: x5, object: x3)
```

## r27
From: b644 r27.

```reading
While a requirement group serves a job and a requirement of the requirement group uses an operation and a different requirement governs the operation, when the person traces the job, the product service shall return the requirement.
shall [x6: agent the person (constant), x7: service the product service (constant)]
  while [x1: requirement group, x2: job, x3: requirement, x4: operation, x5: requirement]
    serve(subject: x1, object: x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    distinct(x5, x3)
    govern(subject: x5, object: x4)
  when
    request(e1, product.trace, subject: x6, object: x2)
  response
    return(e2, subject: x7, object: x5)
```

## r28
From: b644 r28.

```reading
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line, when the person traces the job, the product service shall return the adapter spec.
shall [x8: agent the person (constant), x9: service the product service (constant)]
  while [x1: requirement group, x2: job, x3: requirement, x4: operation, x5: port line, x6: adapter spec, x7: requirement id]
    serve(subject: x1, object: x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    govern(subject: x5, object: x4)
    of(x7, x5)
    realise(subject: x6, object: x7)
  when
    request(e1, product.trace, subject: x8, object: x2)
  response
    return(e2, subject: x9, object: x6)
```

## r29
From: b644 r29.

```reading
While a requirement group serves a need and the requirement group has a requirement, when the person traces a job that needs the need, the product service shall return the requirement.
shall [x4: agent the person (constant), x6: service the product service (constant)]
  while [x1: requirement group, x2: need, x3: requirement]
    serve(subject: x1, object: x2)
    of(x3, x1)
  when [x5: job]
    need(subject: x5, object: x2)
    request(e1, product.trace, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x3)
```

## r30
From: b644 r30.

```reading
If the person traces a job that no requirement group serves, then the product service shall refuse the request and name the job.
shall [x1: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: job]
    not [x3: requirement group]
      serve(subject: x3, object: x2)
    request(e1, product.trace, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r31
From: b680 r31.

```reading
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and the operation has no property that refers to an operation and no requirement handles an operation outcome of the operation, when the person traces the job, the product service shall return the job whose coordination is `port request`.
shall [x10: agent the person (constant), x11: service the product service (constant)]
  while [x1: requirement group, x2: job, x3: requirement, x4: operation, x5: port line]
    serve(subject: x1, object: x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    govern(subject: x5, object: x4)
    not [x6: property, x7: operation]
      refer#2(subject: x6, to: x7)
      of(x6, x4)
    not [x8: requirement, x9: operation outcome]
      of(x9, x4)
      handle(subject: x8, object: x9)
  when
    request(e1, product.trace, subject: x10, object: x2)
  response
    coordination(x2) = `port request`
    return(e2, subject: x11, object: x2)
```

## r32
From: b680 r32.

```reading
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and a requirement that handles an operation outcome of the operation uses an operation that performs a transition, when the person traces the job, the product service shall return the job whose coordination is `long-running process`.
shall [x10: agent the person (constant), x11: service the product service (constant)]
  while [x1: requirement group, x2: job, x3: requirement, x4: operation, x5: port line, x6: requirement, x7: operation outcome, x8: operation, x9: transition]
    serve(subject: x1, object: x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    govern(subject: x5, object: x4)
    of(x7, x4)
    handle(subject: x6, object: x7)
    perform(subject: x8, object: x9)
    use(subject: x6, object: x8)
  when
    request(e1, product.trace, subject: x10, object: x2)
  response
    coordination(x2) = `long-running process`
    return(e2, subject: x11, object: x2)
```

## r33
From: b680 r33.

```reading
While a requirement group serves a job and a requirement of the requirement group uses two operations in a driven port that have a property that refers to an operation, when the person traces the job, the product service shall return the job whose coordination is `saga`.
shall [x9: agent the person (constant), x10: service the product service (constant)]
  while [x1: requirement group, x2: job, x3: requirement, x4: operation, x5: driven port, x6: property, x7: operation, x8: operation]
    serve(subject: x1, object: x2)
    of(x3, x1)
    in(x4, x5)
    refer#2(subject: x6, to: x7)
    of(x6, x4)
    use(subject: x3, object: x4)
    distinct(x8, x4)
    in(x8, x5)
    of(x6, x8)
    use(subject: x3, object: x8)
  when
    request(e1, product.trace, subject: x9, object: x2)
  response
    coordination(x2) = `saga`
    return(e2, subject: x10, object: x2)
```

## r34
Retires: r18. From: b706 r34.

```reading
While a shop has a product, when the person declares a bounded context with an id and a subdomain and the shop, the product service shall keep the bounded context in the product and complete the request.
shall [x3: agent the person (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: shop, x2: product]
    of(x2, x1)
  when [x4: bounded context, x5: id, x6: subdomain]
    request(e1, product.declare context, subject: x3, object: x4)
    param(e1, id, x5)
    param(e1, subdomain, x6)
    param(e1, shop, x1)
  response
    in(x4, x2)
    keep(e2, subject: x7, object: x4)
    complete(e3, subject: x7, object: x8)
```

## r35
From: b637 r35.

```reading
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line and the operation uses another operation and the adapter spec holds a contract that holds a requirement that governs the operation, when the person traces the job, the product service shall return the requirement.
shall [x11: agent the person (constant), x12: service the product service (constant)]
  while [x1: requirement group, x2: job, x3: requirement, x4: operation, x5: port line, x6: adapter spec, x7: requirement id, x8: operation, x9: contract, x10: requirement]
    serve(subject: x1, object: x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    govern(subject: x5, object: x4)
    of(x7, x5)
    realise(subject: x6, object: x7)
    distinct(x8, x4)
    use#2(subject: x4, object: x8)
    govern(subject: x10, object: x8)
    in(x10, x9)
    in(x9, x6)
  when
    request(e1, product.trace, subject: x11, object: x2)
  response
    return(e2, subject: x12, object: x10)
```

## r36
From: b738 r36.

```reading
While a requirement group serves a job and a requirement of the requirement group uses an operation and a port line governs the operation and an adapter spec realises the requirement id of the port line and the operation uses another operation and the adapter spec holds a contract that holds a different requirement that governs the operation and the requirement has the requirement id, when the person traces the job, the product service shall return the requirement.
shall [x11: agent the person (constant), x12: service the product service (constant)]
  while [x1: requirement group, x2: job, x3: requirement, x4: operation, x5: port line, x6: adapter spec, x7: requirement id, x8: operation, x9: contract, x10: requirement]
    serve(subject: x1, object: x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    govern(subject: x5, object: x4)
    of(x7, x5)
    realise(subject: x6, object: x7)
    distinct(x8, x4)
    use#2(subject: x4, object: x8)
    distinct(x10, x5)
    govern(subject: x10, object: x8)
    in(x10, x9)
    in(x9, x6)
    of(x7, x10)
  when
    request(e1, product.trace, subject: x11, object: x2)
  response
    return(e2, subject: x12, object: x10)
```

## r38
From: b793 r38.

```reading
If the person assigns a job to a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.
shall [x1: agent the person (constant), x5: artifact the context id form (constant), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: bounded context, x4: id]
    of(x4, x3)
    not
      conforms(x4, x5)
    request(e1, product.assign, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r39
From: b793 r39.

```reading
If the person assigns a job to a bounded context that is not in the product, then the product service shall refuse the request and name the bounded context.
shall [x1: agent the person (constant), x4: product "the product this bounded context belongs to" (indexical), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: bounded context]
    not
      in(x3, x4)
    request(e1, product.assign, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r41
From: b798 r41.

```reading
If the person maps a product actor with a bounded context whose id does not conform to the context id form and an actor, then the product service shall refuse the request and name the id.
shall [x1: agent the person (constant), x5: artifact the context id form (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  if [x2: product actor, x3: bounded context, x4: id, x6: actor]
    of(x4, x3)
    not
      conforms(x4, x5)
    request(e1, product.map, subject: x1, object: x2)
    param(e1, bounded context, x3)
    param(e1, actor, x6)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
```

## r42
From: b798 r42.

```reading
If the person declares a job with a job statement that mentions a product actor that is not in the product, then the product service shall refuse the request and name the product actor.
shall [x1: agent the person (constant), x5: product "the product this bounded context belongs to" (indexical), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: job statement, x4: product actor]
    not
      in(x4, x5)
    mention(subject: x3, object: x4)
    request(e1, product.declare job, subject: x1, object: x2)
    param(e1, job statement, x3)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r44
From: b798 r44.

```reading
When the person declares a job with a product actor and a job statement that conforms to the job statement form, the product service shall keep the job in the product and complete the request.
shall [x1: agent the person (constant), x5: artifact the job statement form (constant), x6: service the product service (constant), x7: product "the product this bounded context belongs to" (indexical), x8: request "the request the trigger makes" (indexical)]
  when [x2: job, x3: product actor, x4: job statement]
    conforms(x4, x5)
    request(e1, product.declare job, subject: x1, object: x2)
    param(e1, product actor, x3)
    param(e1, job statement, x4)
  response
    in(x2, x7)
    keep(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x8)
```

## r46
From: b795 r46.

```reading
When the person drops a subdomain, the product service shall not keep the subdomain in the product and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: product "the product this bounded context belongs to" (indexical), x5: request "the request the trigger makes" (indexical)]
  when [x2: subdomain]
    request(e1, product.drop subdomain, subject: x1, object: x2)
  response
    not
      in(x2, x4)
      keep(e2, subject: x3, object: x2)
    complete(e3, subject: x3, object: x5)
```

## r48
From: b795 r48.

```reading
When the person drops a bounded context, the product service shall not keep the bounded context in the product and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: product "the product this bounded context belongs to" (indexical), x5: request "the request the trigger makes" (indexical)]
  when [x2: bounded context]
    request(e1, product.drop context, subject: x1, object: x2)
  response
    not
      in(x2, x4)
      keep(e2, subject: x3, object: x2)
    complete(e3, subject: x3, object: x5)
```

## r50
From: b795 r50.

```reading
When the person unassigns a job from a bounded context, the product service shall not keep the job in the bounded context and complete the request.
shall [x1: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: job, x3: bounded context]
    request(e1, product.unassign, subject: x1, object: x2, from: x3)
  response
    not
      in(x2, x3)
      keep(e2, subject: x4, object: x2)
    complete(e3, subject: x4, object: x5)
```

## r51
From: b795 r51.

```reading
If the person unassigns a job from a bounded context that does not hold the job, then the product service shall refuse the request and name the job.
shall [x1: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: bounded context]
    not
      in(x2, x3)
    request(e1, product.unassign, subject: x1, object: x2, from: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r52
From: b795 r52.

```reading
When the person drops a job, the product service shall not keep the job in the product and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: product "the product this bounded context belongs to" (indexical), x5: request "the request the trigger makes" (indexical)]
  when [x2: job]
    request(e1, product.drop job, subject: x1, object: x2)
  response
    not
      in(x2, x4)
      keep(e2, subject: x3, object: x2)
    complete(e3, subject: x3, object: x5)
```

## r56
From: b795 r56.

```reading
When the person drops a product actor, the product service shall not keep the product actor in the product and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: product "the product this bounded context belongs to" (indexical), x5: request "the request the trigger makes" (indexical)]
  when [x2: product actor]
    request(e1, product.drop actor, subject: x1, object: x2)
  response
    not
      in(x2, x4)
      keep(e2, subject: x3, object: x2)
    complete(e3, subject: x3, object: x5)
```

## r58
From: b797 r58.

```reading
While an item holds a requirement group and the requirement group serves a job and the requirement group has a requirement, when the person traces the job with the item, the product service shall return the requirement.
shall [x5: agent the person (constant), x6: service the product service (constant)]
  while [x1: item, x2: requirement group, x3: job, x4: requirement]
    in(x2, x1)
    serve(subject: x2, object: x3)
    of(x4, x2)
  when
    request(e1, product.trace, subject: x5, object: x3)
    param(e1, item, x1)
  response
    return(e2, subject: x6, object: x4)
```

## r59
From: b809 r59.

```reading
If the person assigns a job that is not in the product to a bounded context, then the product service shall refuse the request and name the job.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: job, x4: bounded context]
    not
      in(x2, x3)
    request(e1, product.assign, subject: x1, object: x2, to: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r60
Retires: r43. From: b813 r60.

```reading
If the person declares a job with a product actor that is in the product and a job statement that mentions a different product actor that is in the product, then the product service shall refuse the request and name the job statement.
shall [x1: agent the person (constant), x4: product "the product this bounded context belongs to" (indexical), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: product actor, x5: job statement, x6: product actor]
    in(x3, x4)
    distinct(x6, x3)
    in(x6, x4)
    mention(subject: x5, object: x6)
    request(e1, product.declare job, subject: x1, object: x2)
    param(e1, product actor, x3)
    param(e1, job statement, x5)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x5)
```

## r61
Retires: r40. From: b813 r61.

```reading
If the person maps a product actor that is in the product with this bounded context and an actor that the domain model does not hold, then the product service shall refuse the request and name the actor.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x4: bounded context "the bounded context the request is made in" (indexical), x6: domain model "the domain model of this bounded context" (indexical), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  if [x2: product actor, x5: actor]
    in(x2, x3)
    not
      in(x5, x6)
    request(e1, product.map, subject: x1, object: x2)
    param(e1, bounded context, x4)
    param(e1, actor, x5)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x5)
```

## r63
From: b812 r63.

```reading
If the person drops a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.
shall [x1: agent the person (constant), x4: artifact the context id form (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: bounded context, x3: id]
    of(x3, x2)
    not
      conforms(x3, x4)
    request(e1, product.drop context, subject: x1, object: x2)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r68
From: b814 r68.

```reading
While an item holds a requirement group that serves a job and no capability has a requirement group that serves the job, if the person traces the job without an item, then the product service shall refuse the request and name the item.
shall [x6: agent the person (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement group, x3: job]
    serve(subject: x2, object: x3)
    in(x2, x1)
    not [x4: capability, x5: requirement group]
      serve(subject: x5, object: x3)
      of(x5, x4)
  if
    request(e1, product.trace, subject: x6, object: x3)
    noparam(e1, item)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x1)
```

## r69
From: b824 r69.

```reading
If the person maps a product actor that is in the product with a bounded context that is not in the product and an actor, then the product service shall refuse the request and name the bounded context.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  if [x2: product actor, x4: bounded context, x5: actor]
    in(x2, x3)
    not
      in(x4, x3)
    request(e1, product.map, subject: x1, object: x2)
    param(e1, bounded context, x4)
    param(e1, actor, x5)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r70
From: b827 r70.

```reading
While this product has an id, if the person declares a product with an id that this product does not have, then the product service shall refuse the request and name the id.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: id]
    of(x2, x1)
  if [x4: product, x5: id]
    not
      of(x5, x1)
    request(e1, product.declare, subject: x3, object: x4)
    param(e1, id, x5)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x5)
```

## r71
From: b827 r71.

```reading
If the person declares a product with an id that does not conform to the product id form, then the product service shall refuse the request and name the id.
shall [x1: agent the person (constant), x4: artifact the product id form (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: product, x3: id]
    not
      conforms(x3, x4)
    request(e1, product.declare, subject: x1, object: x2)
    param(e1, id, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r74
From: b827 r74.

```reading
While this product has no id, if the person declares a product actor, then the product service shall refuse the request and name this product.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    not [x2: id]
      of(x2, x1)
  if [x4: product actor]
    request(e1, product.declare actor, subject: x3, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r75
From: b678 r75.

```reading
While this product holds a product detail, when the person declares a subdomain with an id and a subdomain type, the product service shall keep the product detail in the product and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: product detail]
    in(x2, x1)
  when [x4: subdomain, x5: id, x6: subdomain type]
    request(e1, product.declare subdomain, subject: x3, object: x4)
    param(e1, id, x5)
    param(e1, subdomain type, x6)
  response
    in(x2, x1)
    keep(e2, subject: x7, object: x2)
    complete(e3, subject: x7, object: x8)
```

## r76
From: b678 r76.

```reading
While this product holds a product detail, when the person declares a bounded context with an id and a subdomain, the product service shall keep the product detail in the product and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: product detail]
    in(x2, x1)
  when [x4: bounded context, x5: id, x6: subdomain]
    request(e1, product.declare context, subject: x3, object: x4)
    param(e1, id, x5)
    param(e1, subdomain, x6)
  response
    in(x2, x1)
    keep(e2, subject: x7, object: x2)
    complete(e3, subject: x7, object: x8)
```

## r78
Retires: r20. From: b681 r78.

```reading
While this product has an id, if the person declares a bounded context with another id that the id does not cover, then the product service shall refuse the request and name the id.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: id]
    of(x2, x1)
  if [x4: bounded context, x5: id]
    distinct(x5, x2)
    not
      cover(subject: x2, object: x5)
    request(e1, product.declare context, subject: x3, object: x4)
    param(e1, id, x5)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x5)
```

## r79
From: b677 r79.

```reading
If the person reassigns a job to a bounded context that holds the job, then the product service shall refuse the request and name the bounded context.
shall [x1: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: bounded context]
    in(x2, x3)
    request(e1, product.reassign, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r80
From: b677 r80.

```reading
If the person reassigns a job to a bounded context that is not in the product, then the product service shall refuse the request and name the bounded context.
shall [x1: agent the person (constant), x4: product "the product this bounded context belongs to" (indexical), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: bounded context]
    not
      in(x3, x4)
    request(e1, product.reassign, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r81
From: b677 r81.

```reading
If the person reassigns a job to a bounded context whose id does not conform to the context id form, then the product service shall refuse the request and name the id.
shall [x1: agent the person (constant), x5: artifact the context id form (constant), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: bounded context, x4: id]
    of(x4, x3)
    not
      conforms(x4, x5)
    request(e1, product.reassign, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r82
From: b677 r82.

```reading
If the person reassigns a job that is not in the product to a bounded context, then the product service shall refuse the request and name the job.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: job, x4: bounded context]
    not
      in(x2, x3)
    request(e1, product.reassign, subject: x1, object: x2, to: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r83
From: b677 r83.

```reading
While a bounded context holds a job, when the person reassigns the job to a different bounded context, the product service shall keep the job in the bounded context and complete the request.
shall [x3: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: bounded context, x2: job]
    in(x2, x1)
  when [x4: bounded context]
    distinct(x4, x1)
    request(e1, product.reassign, subject: x3, object: x2, to: x4)
  response
    in(x2, x4)
    keep(e2, subject: x5, object: x2)
    complete(e3, subject: x5, object: x6)
```

## r84
From: b677 r84.

```reading
While a job has a holder, when the person reassigns the job to a bounded context that does not hold the job, the product service shall not keep the job in the holder and keep an earlier assignment of the job that holds the holder.
shall [x3: agent the person (constant), x5: service the product service (constant)]
  while [x1: job, x2: holder]
    of(x2, x1)
  when [x4: bounded context]
    not
      in(x1, x4)
    request(e1, product.reassign, subject: x3, object: x1, to: x4)
  response [x6: earlier assignment]
    not
      in(x1, x2)
      keep(e2, subject: x5, object: x1)
    of(x6, x1)
    in(x2, x6)
    keep(e3, subject: x5, object: x6)
```

## r85
From: b677 r85.

```reading
While a job has an earlier assignment and a bounded context holds the job, when the person reassigns the job to a different bounded context, the product service shall keep the earlier assignment and complete the request.
shall [x4: agent the person (constant), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: job, x2: earlier assignment, x3: bounded context]
    of(x2, x1)
    in(x1, x3)
  when [x5: bounded context]
    distinct(x5, x3)
    request(e1, product.reassign, subject: x4, object: x1, to: x5)
  response
    keep(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x7)
```

## r86
From: b677 r86.

```reading
If the person reassigns a job that no bounded context holds to a bounded context, then the product service shall refuse the request and name the job.
shall [x1: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: job, x4: bounded context]
    not [x3: bounded context]
      in(x2, x3)
    request(e1, product.reassign, subject: x1, object: x2, to: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r87
From: b978 r87.

```reading
While this product has no id, if the person declares a bounded context, then the product service shall refuse the request and name this product.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    not [x2: id]
      of(x2, x1)
  if [x4: bounded context]
    request(e1, product.declare context, subject: x3, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r88
From: b842 r88.

```reading
While this product has no id, if the person declares a subdomain, then the product service shall refuse the request and name this product.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    not [x2: id]
      of(x2, x1)
  if [x4: subdomain]
    request(e1, product.declare subdomain, subject: x3, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r89
From: b842 r89.

```reading
If the person declares a job with an id that does not conform to the job id form, then the product service shall refuse the request and name the id.
shall [x1: agent the person (constant), x4: artifact the job id form (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: job, x3: id]
    not
      conforms(x3, x4)
    request(e1, product.declare job, subject: x1, object: x2)
    param(e1, id, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r91
From: b842 r91.

```reading
While a job is not in the product and no requirement group serves the job, if the person traces the job, then the product service shall refuse the request and name the job and the `job outside the product` reason.
shall [x2: product "the product this bounded context belongs to" (indexical), x4: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical), x7: reason `job outside the product` (parameter)]
  while [x1: job]
    not
      in(x1, x2)
    not [x3: requirement group]
      serve(subject: x3, object: x1)
  if
    request(e1, product.trace, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    name(e4, subject: x5, object: x7)
```

## r92
From: b842 r92.

```reading
While a job needs a need and a bounded context holds the need and a subdomain serves the need, if the person drops the need, then the product service shall refuse the request, name every job that needs the need, name the bounded context and name every subdomain that serves the need.
shall [x5: agent the person (constant), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: job, x2: need, x3: bounded context, x4: subdomain]
    need(subject: x1, object: x2)
    in(x2, x3)
    serve#2(subject: x4, object: x2)
  if
    request(e1, product.drop job, subject: x5, object: x2)
  response
    refuse(e2, subject: x6, object: x7)
    every [x8: job]
      need(subject: x8, object: x2)
      scope
        name(e3, subject: x6, object: x8)
    name(e4, subject: x6, object: x3)
    every [x9: subdomain]
      serve#2(subject: x9, object: x2)
      scope
        name(e5, subject: x6, object: x9)
```

## r93
From: b842 r93.

```reading
While a job has a product actor and a bounded context holds the product actor, if the person drops the product actor, then the product service shall refuse the request and name every job that has the product actor and every bounded context that holds the product actor.
shall [x4: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: job, x2: product actor, x3: bounded context]
    of(x2, x1)
    in(x2, x3)
  if
    request(e1, product.drop actor, subject: x4, object: x2)
  response
    refuse(e2, subject: x5, object: x6)
    every [x7: job]
      of(x2, x7)
      scope
        name(e3, subject: x5, object: x7)
    every [x8: bounded context]
      in(x2, x8)
      scope
        name(e4, subject: x5, object: x8)
```

## r94
Retires: r47. From: b842 r94.

```reading
While a bounded context addresses a subdomain, if the person drops the subdomain, then the product service shall refuse the request and name every bounded context that addresses the subdomain.
shall [x3: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: bounded context, x2: subdomain]
    address(subject: x1, object: x2)
  if
    request(e1, product.drop subdomain, subject: x3, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    every [x6: bounded context]
      address(subject: x6, object: x2)
      scope
        name(e3, subject: x4, object: x6)
```

## r95
Retires: r49. From: b842 r95.

```reading
While a bounded context holds a job, if the person drops the bounded context, then the product service shall refuse the request and name every job that the bounded context holds.
shall [x3: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: bounded context, x2: job]
    in(x2, x1)
  if
    request(e1, product.drop context, subject: x3, object: x1)
  response
    refuse(e2, subject: x4, object: x5)
    every [x6: job]
      in(x6, x1)
      scope
        name(e3, subject: x4, object: x6)
```

## r96
From: b988 r96.

```reading
While a bounded context holds a job that is not in the product, when the person unassigns the job from the bounded context, the product service shall not keep the job in the bounded context and complete the request.
shall [x3: product "the product this bounded context belongs to" (indexical), x4: agent the person (constant), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: bounded context, x2: job]
    not
      in(x2, x3)
    in(x2, x1)
  when
    request(e1, product.unassign, subject: x4, object: x2, from: x1)
  response
    not
      in(x2, x1)
      keep(e2, subject: x5, object: x2)
    complete(e3, subject: x5, object: x6)
```

## r97
Retires: r90. From: b988 r97.

```reading
If the person unassigns a job that is not in the product from a bounded context that does not hold the job, then the product service shall refuse the request and name the job and the `job outside the product` reason.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical), x7: reason `job outside the product` (parameter)]
  if [x2: job, x4: bounded context]
    not
      in(x2, x3)
    not
      in(x2, x4)
    request(e1, product.unassign, subject: x1, object: x2, from: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
    name(e4, subject: x5, object: x7)
```

## r100
Retires: r37. From: b987 r100.

```reading
While this product has an id, if the person declares a bounded context with another id that does not conform to the context id form, then the product service shall refuse the request and name the id.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x6: artifact the context id form (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: id]
    of(x2, x1)
  if [x4: bounded context, x5: id]
    distinct(x5, x2)
    not
      conforms(x5, x6)
    request(e1, product.declare context, subject: x3, object: x4)
    param(e1, id, x5)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x5)
```

## r102
Retires: r77. From: b987 r102.

```reading
While this product has an id, if the person declares a bounded context with another id and without a subdomain, then the product service shall refuse the request and name the bounded context.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x6: service the product service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: id]
    of(x2, x1)
  if [x4: bounded context, x5: id]
    distinct(x5, x2)
    request(e1, product.declare context, subject: x3, object: x4)
    param(e1, id, x5)
    noparam(e1, subdomain)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r104
Retires: r73. From: b987 r104.

```reading
While this product has an id, if the person declares a subdomain with another id that does not conform to the subdomain id form, then the product service shall refuse the request and name the id.
shall [x1: product "the product this bounded context belongs to" (indexical), x3: agent the person (constant), x6: artifact the subdomain id form (constant), x7: service the product service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: id]
    of(x2, x1)
  if [x4: subdomain, x5: id]
    distinct(x5, x2)
    not
      conforms(x5, x6)
    request(e1, product.declare subdomain, subject: x3, object: x4)
    param(e1, id, x5)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x5)
```

## r115
From: i1679 r115.

```reading
While a session works in a project folder and a shop folder holds a shop file that holds the project folder, when the person declares a product with an id and a purpose, the product service shall keep the product in a product file in the shop folder and complete the request.
shall [x5: agent the person (constant), x9: service the product service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x1: session, x2: project folder, x3: shop folder, x4: shop file]
    work(subject: x1, in: x2)
    in(x2, x4)
    in(x4, x3)
  when [x6: product, x7: id, x8: purpose]
    request(e1, product.declare, subject: x5, object: x6)
    param(e1, id, x7)
    param(e1, purpose, x8)
  response [x10: product file]
    in(x10, x3)
    in(x6, x10)
    keep(e2, subject: x9, object: x6)
    complete(e3, subject: x9, object: x11)
```

## r116
From: i1679 r116.

```reading
While a session works in a project folder and a shop folder holds a shop file that holds the project folder and the shop folder holds a product file that holds a product and the product holds a job, when the person assigns the job to a bounded context, the product service shall keep the job in the bounded context and complete the request.
shall [x8: agent the person (constant), x10: service the product service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x1: session, x2: project folder, x3: shop folder, x4: shop file, x5: product file, x6: product, x7: job]
    work(subject: x1, in: x2)
    in(x2, x4)
    in(x4, x3)
    in(x6, x5)
    in(x5, x3)
    in(x7, x6)
  when [x9: bounded context]
    request(e1, product.assign, subject: x8, object: x7, to: x9)
  response
    in(x7, x9)
    keep(e2, subject: x10, object: x7)
    complete(e3, subject: x10, object: x11)
```

## r119
From: i1687 r119.

```reading
If the person marks a slice that is not in the product, then the product service shall refuse the request and name the slice.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: slice]
    not
      in(x2, x3)
    request(e1, product.mark slice, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r120
From: i1687 r120.

```reading
While a slice is `marked`, when the person unmarks the slice, the product service shall set the mark of the slice to `unmarked` and complete the request.
shall [x2: agent the person (constant), x3: service the product service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: slice]
    mark(x1) = `marked`
  when
    request(e1, product.unmark slice, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, mark(x1) = `unmarked`)
    complete(e3, subject: x3, object: x4)
```

## r121
From: i1687 r121.

```reading
If the person unmarks a slice that is not in the product, then the product service shall refuse the request and name the slice.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: slice]
    not
      in(x2, x3)
    request(e1, product.unmark slice, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r123
From: i1687 r123.

```reading
If the person declares a slice with a job that is not in the product, then the product service shall refuse the request and name the job.
shall [x1: agent the person (constant), x4: product "the product this bounded context belongs to" (indexical), x5: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: slice, x3: job]
    not
      in(x3, x4)
    request(e1, product.declare slice, subject: x1, object: x2)
    param(e1, job, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r126
From: i1689 r126.

```reading
When the transactions service completes the request to open a transaction, the product service shall read the state of the transaction.
shall [x1: service the transactions service (constant), x4: service the product service (constant)]
  when [x2: request, x3: transaction]
    request(x2, transactions.open, object: x3)
    complete(e1, subject: x1, object: x2)
  response
    request(e2, transactions.read state, subject: x4, the state of: x3)
```

## r127
From: i1689 r127.

```reading
While a transaction is `open`, when the transactions service completes the request to read the state of the transaction, the product service shall read the state of the transaction.
shall [x2: service the transactions service (constant), x4: service the product service (constant)]
  while [x1: transaction]
    status(x1) = `open`
  when [x3: request]
    request(x3, transactions.read state, the state of: x1)
    complete(e1, subject: x2, object: x3)
  response
    request(e2, transactions.read state, subject: x4, the state of: x1)
```

## r128
From: i1689 r128.

```reading
While a transaction is `accepted`, when the transactions service completes the request to read the state of the transaction, the product service shall read the state of the transaction.
shall [x2: service the transactions service (constant), x4: service the product service (constant)]
  while [x1: transaction]
    status(x1) = `accepted`
  when [x3: request]
    request(x3, transactions.read state, the state of: x1)
    complete(e1, subject: x2, object: x3)
  response
    request(e2, transactions.read state, subject: x4, the state of: x1)
```

## r130
From: i1689 r130.

```reading
When the product service completes the request to close a slice, the product service shall complete the request to run the slice.
shall [x1: service the product service (constant)]
  when [x2: request, x3: slice]
    request(x2, product.close slice, object: x3)
    complete(e1, subject: x1, object: x2)
  response [x4: request]
    request(x4, product.run, object: x3)
    complete(e2, subject: x1, object: x4)
```

## r131
From: i1689 r131.

```reading
When the product service closes a slice with a transaction, the product service shall set the status of the slice to `closed`, keep the resolution of the transaction and complete the request.
shall [x1: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: slice, x3: transaction]
    request(e1, product.close slice, subject: x1, object: x2)
    param(e1, transaction, x3)
  response [x4: resolution]
    initiates(e2, subject: x1, status(x2) = `closed`)
    of(x4, x3)
    keep(e3, subject: x1, object: x4)
    complete(e4, subject: x1, object: x5)
```

## r132
From: i1689 r132.

```reading
While a transaction for a slice is `countered`, when the transactions service completes the request to read the state of the transaction, the product service shall refuse the request to run the slice and name the slice and the status of the transaction.
shall [x3: service the transactions service (constant), x5: service the product service (constant)]
  while [x1: transaction, x2: slice]
    for(x1, x2)
    status(x1) = `countered`
  when [x4: request]
    request(x4, transactions.read state, the state of: x1)
    complete(e1, subject: x3, object: x4)
  response [x6: request, x7: status]
    request(x6, product.run, object: x2)
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
    status(x1) = x7
    name(e4, subject: x5, object: x7)
```

## r133
From: i1689 r133.

```reading
While a transaction for a slice is `withdrawn`, when the transactions service completes the request to read the state of the transaction, the product service shall refuse the request to run the slice and name the slice and the status of the transaction.
shall [x3: service the transactions service (constant), x5: service the product service (constant)]
  while [x1: transaction, x2: slice]
    for(x1, x2)
    status(x1) = `withdrawn`
  when [x4: request]
    request(x4, transactions.read state, the state of: x1)
    complete(e1, subject: x3, object: x4)
  response [x6: request, x7: status]
    request(x6, product.run, object: x2)
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
    status(x1) = x7
    name(e4, subject: x5, object: x7)
```

## r134
Retires: r122. From: i1689 r134.

```reading
When the person declares a slice with an id and a job and a use case name and a bounded context, the product service shall keep the slice in the product, keep the slice of the job, set the mark of the slice to `unmarked`, set the status of the slice to `open` and complete the request.
shall [x1: agent the person (constant), x7: service the product service (constant), x8: product "the product this bounded context belongs to" (indexical), x10: request "the request the trigger makes" (indexical)]
  when [x2: slice, x3: id, x4: job, x5: use case name, x6: bounded context]
    request(e1, product.declare slice, subject: x1, object: x2)
    param(e1, id, x3)
    param(e1, job, x4)
    param(e1, use case name, x5)
    param(e1, bounded context, x6)
  response [x9: slice]
    in(x2, x8)
    keep(e2, subject: x7, object: x2)
    of(x9, x4)
    keep(e3, subject: x7, object: x9)
    initiates(e4, subject: x7, mark(x9) = `unmarked`)
    initiates(e5, subject: x7, status(x9) = `open`)
    complete(e6, subject: x7, object: x10)
```

## r136
Retires: r129. From: i1697 r136.

```reading
While a transaction for a slice is `delivered`, when the transactions service completes the request to read the state of the transaction, the product service shall check the slice with the transaction.
shall [x3: service the transactions service (constant), x5: service the product service (constant)]
  while [x1: transaction, x2: slice]
    for(x1, x2)
    status(x1) = `delivered`
  when [x4: request]
    request(x4, transactions.read state, the state of: x1)
    complete(e1, subject: x3, object: x4)
  response
    request(e2, product.check slice, subject: x5, object: x2)
    param(e2, transaction, x1)
```

## r137
From: i1697 r137.

```reading
While a transaction for a slice is `delivered`, when the product service completes the request to check the slice, the product service shall close the slice with the transaction.
shall [x3: service the product service (constant)]
  while [x1: transaction, x2: slice]
    for(x1, x2)
    status(x1) = `delivered`
  when [x4: request]
    request(x4, product.check slice, object: x2)
    complete(e1, subject: x3, object: x4)
  response
    request(e2, product.close slice, subject: x3, object: x2)
    param(e2, transaction, x1)
```

## r138
From: i1697 r138.

```reading
If the product service refuses the request to check a slice with an item, then the product service shall report a defect in the item.
shall [x1: service the product service (constant)]
  if [x2: request, x3: slice, x4: item]
    request(x2, product.check slice, object: x3)
    refuse(e1, subject: x1, object: x2)
    result(x2, x4)
  response [x5: defect]
    request(e2, measurement.report, subject: x1, object: x5, in: x4)
```

## r139
From: i1697 r139.

```reading
When the measurement service completes the request to report a defect in an item, the product service shall remedy the item.
shall [x1: service the measurement service (constant), x5: service the product service (constant)]
  when [x2: request, x3: defect, x4: item]
    request(x2, measurement.report, object: x3, in: x4)
    complete(e1, subject: x1, object: x2)
  response
    request(e2, shapers.remedy, subject: x5, object: x4)
```

## r140
From: i1697 r140.

```reading
When the shapers service completes the request to remedy an item that serves a transaction for a slice, the product service shall refuse the request to run the slice and name the slice and the item.
shall [x1: service the shapers service (constant), x6: service the product service (constant)]
  when [x2: request, x3: item, x4: transaction, x5: slice]
    for(x4, x5)
    serve#5(subject: x3, object: x4)
    request(x2, shapers.remedy, object: x3)
    complete(e1, subject: x1, object: x2)
  response [x7: request]
    request(x7, product.run, object: x5)
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x5)
    name(e4, subject: x6, object: x3)
```

## r141
From: i1697 r141.

```reading
If the shapers service fails the request to remedy an item that serves a transaction for a slice, then the product service shall refuse the request to run the slice and name the slice and the item.
shall [x1: service the shapers service (constant), x6: service the product service (constant)]
  if [x2: request, x3: item, x4: transaction, x5: slice]
    for(x4, x5)
    serve#5(subject: x3, object: x4)
    request(x2, shapers.remedy, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x7: request]
    request(x7, product.run, object: x5)
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x5)
    name(e4, subject: x6, object: x3)
```

## r142
From: i1696 r142.

```reading
When the person orders a slice after an earlier slice, the product service shall keep the earlier slice of the slice and complete the request.
shall [x1: agent the person (constant), x4: service the product service (constant), x6: request "the request the trigger makes" (indexical)]
  when [x2: slice, x3: earlier slice]
    request(e1, product.order slice, subject: x1, object: x2, after: x3)
  response [x5: earlier slice]
    of(x5, x3)
    keep(e2, subject: x4, object: x5)
    complete(e3, subject: x4, object: x6)
```

## r144
From: i1696 r144.

```reading
While a later slice has an earlier slice and the status of the later slice is `open` and the later slice waits for no earlier slice, when the product service completes the request to run the earlier slice, the product service shall run the later slice.
shall [x4: service the product service (constant)]
  while [x1: later slice, x2: earlier slice]
    of(x2, x1)
    status(x1) = `open`
    not [x3: earlier slice]
      wait for(subject: x1, object: x3)
  when [x5: request]
    request(x5, product.run, object: x2)
    complete(e1, subject: x4, object: x5)
  response
    request(e2, product.run, subject: x4, object: x1)
```

## r145
From: i1696 r145.

```reading
While a job has no slice whose status is `open`, when the product service completes the request to run a slice of the job, the product service shall complete the request to pursue the job.
shall [x3: service the product service (constant)]
  while [x1: job]
    not [x2: slice]
      status(x2) = `open`
      of(x2, x1)
  when [x4: request, x5: slice]
    of(x5, x1)
    request(x4, product.run, object: x5)
    complete(e1, subject: x3, object: x4)
  response [x6: request]
    request(x6, product.pursue, object: x1)
    complete(e2, subject: x3, object: x6)
```

## r146
From: i1696 r146.

```reading
If the product service refuses the request to run a slice of a job, then the product service shall refuse the request to pursue the job and name the slice.
shall [x1: service the product service (constant)]
  if [x2: request, x3: slice, x4: job]
    of(x3, x4)
    request(x2, product.run, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, product.pursue, object: x4)
    refuse(e2, subject: x1, object: x5)
    name(e3, subject: x1, object: x3)
```

## r147
From: i1696 r147.

```reading
While a job has no slice whose status is `open`, when the person pursues the job, the product service shall complete the request.
shall [x3: agent the person (constant), x4: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: job]
    not [x2: slice]
      status(x2) = `open`
      of(x2, x1)
  when
    request(e1, product.pursue, subject: x3, object: x1)
  response
    complete(e2, subject: x4, object: x5)
```

## r148
From: i1698 r148.

```reading
When the person enters a design-decision over a design-decision, the product service shall name every requirement that cites the design-decision, name every item that cites the design-decision, name every use case that cites the design-decision and name every design-decision that cites the design-decision.
shall [x1: agent the person (constant), x4: service the product service (constant)]
  when [x2: design-decision, x3: design-decision]
    request(e1, decisions.enter, subject: x1, object: x2, over: x3)
  response
    every [x5: requirement]
      cite#4(subject: x5, object: x3)
      scope
        name(e2, subject: x4, object: x5)
    every [x6: item]
      cite#6(subject: x6, object: x3)
      scope
        name(e3, subject: x4, object: x6)
    every [x7: use case]
      cite#5(subject: x7, object: x3)
      scope
        name(e4, subject: x4, object: x7)
    every [x8: design-decision]
      cite#3(subject: x8, object: x3)
      scope
        name(e5, subject: x4, object: x8)
```

## r149
From: i1698 r149.

```reading
While a use case serves a job, when the person enters a design-decision over a design-decision that the use case cites, the product service shall declare a slice that reworks the design-decision with the job and the use case name of the use case and the bounded context that holds the use case, set the mark of the slice to `unmarked` and set the status of the slice to `open`.
shall [x3: agent the person (constant), x6: service the product service (constant)]
  while [x1: use case, x2: job]
    serve#3(subject: x1, object: x2)
  when [x4: design-decision, x5: design-decision]
    cite#5(subject: x1, object: x5)
    request(e1, decisions.enter, subject: x3, object: x4, over: x5)
  response [x7: slice, x8: use case name, x9: bounded context]
    rework(subject: x7, object: x5)
    of(x8, x1)
    of(x9, x7)
    in(x1, x9)
    request(e2, product.declare slice, subject: x6, object: x7)
    param(e2, job, x2)
    param(e2, use case name, x8)
    param(e2, bounded context, x9)
    initiates(e3, subject: x6, mark(x7) = `unmarked`)
    initiates(e4, subject: x6, status(x7) = `open`)
```

## r150
From: i1698 r150.

```reading
When the person enters a design-decision over a design-decision that no use case cites, the product service shall not keep a slice and name the design-decision.
shall [x1: agent the person (constant), x5: service the product service (constant)]
  when [x2: design-decision, x3: design-decision]
    not [x4: use case]
      cite#5(subject: x4, object: x3)
    request(e1, decisions.enter, subject: x1, object: x2, over: x3)
  response
    not [x6: slice]
      keep(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r152
From: i1694 r152.

```reading
When the person marks a slice with the mode `involved`, the product service shall set the mark of the slice to `marked`, set the mode of the slice to `involved`, run the slice and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: slice]
    request(e1, product.mark slice, subject: x1, object: x2)
    param(e1, mode, `involved`)
  response
    initiates(e2, subject: x3, mark(x2) = `marked`)
    initiates(e3, subject: x3, mode(x2) = `involved`)
    request(e4, product.run, subject: x3, object: x2)
    complete(e5, subject: x3, object: x4)
```

## r154
From: i1694 r154.

```reading
When the person pursues a job with the mode `involved`, the product service shall set the mode of the job to `involved`, set the mode of every slice of the job whose status is `open` to `involved` and run every slice of the job whose status is `open` that waits for no earlier slice.
shall [x1: agent the person (constant), x3: service the product service (constant)]
  when [x2: job]
    request(e1, product.pursue, subject: x1, object: x2)
    param(e1, mode, `involved`)
  response
    initiates(e2, subject: x3, mode(x2) = `involved`)
    every [x4: slice]
      of(x4, x2)
      status(x4) = `open`
      scope
        initiates(e3, subject: x3, mode(x4) = `involved`)
    every [x5: slice]
      of(x5, x2)
      status(x5) = `open`
      not [x6: earlier slice]
        wait for(subject: x5, object: x6)
      scope
        request(e4, product.run, subject: x3, object: x5)
```

## r155
From: i1694 r155.

```reading
When the person changes the mode of a job with the mode `involved`, the product service shall set the mode of the job to `involved`, set the mode of every slice of the job whose status is `open` to `involved` and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: job]
    request(e1, product.change mode, subject: x1, the mode of: x2)
    param(e1, mode, `involved`)
  response
    initiates(e2, subject: x3, mode(x2) = `involved`)
    every [x4: slice]
      of(x4, x2)
      status(x4) = `open`
      scope
        initiates(e3, subject: x3, mode(x4) = `involved`)
    complete(e4, subject: x3, object: x5)
```

## r156
From: i1694 r156.

```reading
When the person changes the mode of a job with the mode `delegated`, the product service shall set the mode of the job to `delegated`, set the mode of every slice of the job whose status is `open` to `delegated` and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x2: job]
    request(e1, product.change mode, subject: x1, the mode of: x2)
    param(e1, mode, `delegated`)
  response
    initiates(e2, subject: x3, mode(x2) = `delegated`)
    every [x4: slice]
      of(x4, x2)
      status(x4) = `open`
      scope
        initiates(e3, subject: x3, mode(x4) = `delegated`)
    complete(e4, subject: x3, object: x5)
```

## r157
From: i1694 r157.

```reading
When the person changes the mode of a slice with the mode `involved`, the product service shall set the mode of the slice to `involved` and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: slice]
    request(e1, product.change slice mode, subject: x1, the mode of: x2)
    param(e1, mode, `involved`)
  response
    initiates(e2, subject: x3, mode(x2) = `involved`)
    complete(e3, subject: x3, object: x4)
```

## r158
From: i1694 r158.

```reading
When the person changes the mode of a slice with the mode `delegated`, the product service shall set the mode of the slice to `delegated` and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: slice]
    request(e1, product.change slice mode, subject: x1, the mode of: x2)
    param(e1, mode, `delegated`)
  response
    initiates(e2, subject: x3, mode(x2) = `delegated`)
    complete(e3, subject: x3, object: x4)
```

## r159
Retires: r125. From: i1694 r159.

```reading
While a slice is `delegated`, when the product service runs the slice, the product service shall design the slice.
shall [x2: service the product service (constant)]
  while [x1: slice]
    mode(x1) = `delegated`
  when
    request(e1, product.run, subject: x2, object: x1)
  response
    request(e2, designers.design slice, subject: x2, object: x1)
```

## r160
From: i1694 r160.

```reading
When the designers service completes the request to design a slice, the product service shall open a transaction for the slice with the use case name of the slice and the bounded context of the slice.
shall [x1: service the designers service (constant), x4: service the product service (constant)]
  when [x2: request, x3: slice]
    request(x2, designers.design slice, object: x3)
    complete(e1, subject: x1, object: x2)
  response [x5: transaction, x6: use case name, x7: bounded context]
    for(x5, x3)
    of(x6, x3)
    of(x7, x3)
    request(e2, transactions.open, subject: x4, object: x5)
    param(e2, use case name, x6)
    param(e2, bounded context, x7)
```

## r161
From: i1694 r161.

```reading
If the designers service fails the request to design a slice, then the product service shall refuse the request to run the slice and name the slice.
shall [x1: service the designers service (constant), x4: service the product service (constant)]
  if [x2: request, x3: slice]
    request(x2, designers.design slice, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, product.run, object: x3)
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r162
From: i1695 r162.

```reading
While a slice is `involved`, when the product service runs the slice, the product service shall ask the person about the slice.
shall [x2: service the product service (constant)]
  while [x1: slice]
    mode(x1) = `involved`
  when
    request(e1, product.run, subject: x2, object: x1)
  response
    request(e2, questions.ask about slice, subject: x2, the person about: x1)
```

## r163
From: i1695 r163.

```reading
When the questions service completes the request to ask the person about a slice, the product service shall open a transaction for the slice with the use case name of the slice and the bounded context of the slice.
shall [x1: service the questions service (constant), x4: service the product service (constant)]
  when [x2: request, x3: slice]
    request(x2, questions.ask about slice, the person about: x3)
    complete(e1, subject: x1, object: x2)
  response [x5: transaction, x6: use case name, x7: bounded context]
    for(x5, x3)
    of(x6, x3)
    of(x7, x3)
    request(e2, transactions.open, subject: x4, object: x5)
    param(e2, use case name, x6)
    param(e2, bounded context, x7)
```

## r164
Retires: r153. From: i1717 r164.

```reading
When the person pursues a job without a mode, the product service shall set the mode of the job to `involved`, set the mode of every slice of the job whose status is `open` to `involved` and run every slice of the job whose status is `open` that waits for no earlier slice.
shall [x1: agent the person (constant), x3: service the product service (constant)]
  when [x2: job]
    request(e1, product.pursue, subject: x1, object: x2)
    noparam(e1, mode)
  response
    initiates(e2, subject: x3, mode(x2) = `involved`)
    every [x4: slice]
      of(x4, x2)
      status(x4) = `open`
      scope
        initiates(e3, subject: x3, mode(x4) = `involved`)
    every [x5: slice]
      of(x5, x2)
      status(x5) = `open`
      not [x6: earlier slice]
        wait for(subject: x5, object: x6)
      scope
        request(e4, product.run, subject: x3, object: x5)
```

## r165
From: i1717 r165.

```reading
When the person pursues a job with the mode `delegated`, the product service shall set the mode of the job to `delegated`, set the mode of every slice of the job whose status is `open` to `delegated` and run every slice of the job whose status is `open` that waits for no earlier slice.
shall [x1: agent the person (constant), x3: service the product service (constant)]
  when [x2: job]
    request(e1, product.pursue, subject: x1, object: x2)
    param(e1, mode, `delegated`)
  response
    initiates(e2, subject: x3, mode(x2) = `delegated`)
    every [x4: slice]
      of(x4, x2)
      status(x4) = `open`
      scope
        initiates(e3, subject: x3, mode(x4) = `delegated`)
    every [x5: slice]
      of(x5, x2)
      status(x5) = `open`
      not [x6: earlier slice]
        wait for(subject: x5, object: x6)
      scope
        request(e4, product.run, subject: x3, object: x5)
```

## r166
Retires: r151. From: i1717 r166.

```reading
When the person marks a slice without a mode, the product service shall set the mark of the slice to `marked`, set the mode of the slice to `involved`, run the slice and complete the request.
shall [x1: agent the person (constant), x3: service the product service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: slice]
    request(e1, product.mark slice, subject: x1, object: x2)
    noparam(e1, mode)
  response
    initiates(e2, subject: x3, mark(x2) = `marked`)
    initiates(e3, subject: x3, mode(x2) = `involved`)
    request(e4, product.run, subject: x3, object: x2)
    complete(e5, subject: x3, object: x4)
```

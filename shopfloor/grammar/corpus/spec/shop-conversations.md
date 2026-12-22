# shop-conversations: every live line with its intended reading

## r2
From: i1711 r2.

```reading
When the shop agent completes the request to answer a conversation message and returns a conversation answer, the shop service shall complete the request to take forward the conversation message and return the conversation answer.
shall [x1: service the shop agent (constant), x5: service the shop service (constant)]
  when [x2: request, x3: conversation message, x4: conversation answer]
    request(x2, shop agent.answer, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response [x6: request]
    request(x6, shop.converse, object: x3)
    complete(e2, subject: x5, object: x6)
    return(e3, subject: x5, object: x4)
```

## r3
From: i1711 r3.

```reading
If the shop agent fails the request to answer a conversation message, then the shop service shall fail the request to take forward the conversation message and name the conversation message.
shall [x1: service the shop agent (constant), x4: service the shop service (constant)]
  if [x2: request, x3: conversation message]
    request(x2, shop agent.answer, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, shop.converse, object: x3)
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r5
Retires: r4. From: i1871 r5.

```reading
When the person takes forward a conversation message with a conversation handoff, the shop service shall route the conversation message with the conversation handoff.
shall [x1: agent the person (constant), x4: service the shop service (constant)]
  when [x2: conversation message, x3: conversation handoff]
    request(e1, shop.converse, subject: x1, object: x2)
    param(e1, conversation handoff, x3)
  response
    request(e2, shop.route, subject: x4, object: x2)
    param(e2, conversation handoff, x3)
```

## r6
From: i1871 r6.

```reading
While a route rule matches a conversation message, when the shop service routes the conversation message, the shop service shall keep the conversation route of the route rule.
shall [x3: service the shop service (constant)]
  while [x1: route rule, x2: conversation message]
    match#2(subject: x1, object: x2)
  when
    request(e1, shop.route, subject: x3, object: x2)
  response [x4: conversation route]
    of(x4, x1)
    keep(e2, subject: x3, object: x4)
```

## r8
From: i1871 r8.

```reading
While a conversation message exists and no route rule matches the conversation message, when the shop service completes the request to route the conversation message, the shop service shall judge the conversation message with the conversation handoff of the conversation message and keep a node run that denies every tool call whose effect is `writing`.
shall [x3: service the shop service (constant)]
  while [x1: conversation message]
    exists(x1)
    not [x2: route rule]
      match#2(subject: x2, object: x1)
  when [x4: request]
    request(x4, shop.route, object: x1)
    complete(e1, subject: x3, object: x4)
  response [x5: conversation handoff, x6: node run]
    of(x5, x1)
    request(e2, shop agent.judge, subject: x3, object: x1)
    param(e2, conversation handoff, x5)
    every [x7: tool call]
      effect(x7) = `writing`
      scope
        deny(subject: x6, object: x7)
    keep(e3, subject: x3, object: x6)
```

## r10
From: i1871 r10.

```reading
If the shop agent fails the request to judge a conversation message, then the shop service shall keep a conversation route whose destination is `answer`, answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
shall [x1: service the shop agent (constant), x4: service the shop service (constant)]
  if [x2: request, x3: conversation message]
    request(x2, shop agent.judge, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x5: conversation route, x6: conversation handoff, x7: node run]
    destination(x5) = `answer`
    keep(e2, subject: x4, object: x5)
    of(x6, x3)
    request(e3, shop agent.answer, subject: x4, object: x3)
    param(e3, conversation handoff, x6)
    not [x8: tool call]
      deny(subject: x7, object: x8)
    keep(e4, subject: x4, object: x7)
```

## r12
Retires: r7. From: i1874 r12.

```reading
While a route rule matches a conversation message and the route rule has a conversation route and the destination of the conversation route is not `shape` or `build`, when the shop service completes the request to route the conversation message, the shop service shall answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
shall [x4: service the shop service (constant)]
  while [x1: route rule, x2: conversation message, x3: conversation route]
    match#2(subject: x1, object: x2)
    of(x3, x1)
    not
      destination(x3) = `shape`
    not
      destination(x3) = `build`
  when [x5: request]
    request(x5, shop.route, object: x2)
    complete(e1, subject: x4, object: x5)
  response [x6: conversation handoff, x7: node run]
    of(x6, x2)
    request(e2, shop agent.answer, subject: x4, object: x2)
    param(e2, conversation handoff, x6)
    not [x8: tool call]
      deny(subject: x7, object: x8)
    keep(e3, subject: x4, object: x7)
```

## r13
From: i1874 r13.

```reading
While a route rule matches a conversation message and the route rule has a conversation route whose destination is `shape`, when the shop service completes the request to route the conversation message, the shop service shall shape the items of the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
shall [x4: service the shop service (constant)]
  while [x1: route rule, x2: conversation message, x3: conversation route]
    match#2(subject: x1, object: x2)
    destination(x3) = `shape`
    of(x3, x1)
  when [x5: request]
    request(x5, shop.route, object: x2)
    complete(e1, subject: x4, object: x5)
  response [x6: conversation handoff, x7: node run]
    of(x6, x2)
    request(e2, shop agent.shape items, subject: x4, the items of: x2)
    param(e2, conversation handoff, x6)
    not [x8: tool call]
      deny(subject: x7, object: x8)
    keep(e3, subject: x4, object: x7)
```

## r14
From: i1874 r14.

```reading
While a route rule matches a conversation message and the route rule has a conversation route whose destination is `build`, when the shop service completes the request to route the conversation message, the shop service shall pick the items of the conversation message with the conversation handoff of the conversation message and keep a node run that denies every tool call whose effect is `writing`.
shall [x4: service the shop service (constant)]
  while [x1: route rule, x2: conversation message, x3: conversation route]
    match#2(subject: x1, object: x2)
    destination(x3) = `build`
    of(x3, x1)
  when [x5: request]
    request(x5, shop.route, object: x2)
    complete(e1, subject: x4, object: x5)
  response [x6: conversation handoff, x7: node run]
    of(x6, x2)
    request(e2, shop agent.pick items, subject: x4, the items of: x2)
    param(e2, conversation handoff, x6)
    every [x8: tool call]
      effect(x8) = `writing`
      scope
        deny(subject: x7, object: x8)
    keep(e3, subject: x4, object: x7)
```

## r15
Retires: r9. From: i1874 r15.

```reading
When the shop agent completes the request to judge a conversation message and returns a conversation route whose destination is not `shape` and whose destination is not `build`, the shop service shall keep the conversation route, answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
shall [x1: service the shop agent (constant), x5: service the shop service (constant)]
  when [x2: request, x3: conversation message, x4: conversation route]
    request(x2, shop agent.judge, object: x3)
    complete(e1, subject: x1, object: x2)
    not
      destination(x4) = `shape`
    not
      destination(x4) = `build`
    result(x2, x4)
  response [x6: conversation handoff, x7: node run]
    keep(e2, subject: x5, object: x4)
    of(x6, x3)
    request(e3, shop agent.answer, subject: x5, object: x3)
    param(e3, conversation handoff, x6)
    not [x8: tool call]
      deny(subject: x7, object: x8)
    keep(e4, subject: x5, object: x7)
```

## r16
From: i1874 r16.

```reading
When the shop agent completes the request to judge a conversation message and returns a conversation route whose destination is `shape`, the shop service shall keep the conversation route, shape the items of the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
shall [x1: service the shop agent (constant), x5: service the shop service (constant)]
  when [x2: request, x3: conversation message, x4: conversation route]
    request(x2, shop agent.judge, object: x3)
    complete(e1, subject: x1, object: x2)
    destination(x4) = `shape`
    result(x2, x4)
  response [x6: conversation handoff, x7: node run]
    keep(e2, subject: x5, object: x4)
    of(x6, x3)
    request(e3, shop agent.shape items, subject: x5, the items of: x3)
    param(e3, conversation handoff, x6)
    not [x8: tool call]
      deny(subject: x7, object: x8)
    keep(e4, subject: x5, object: x7)
```

## r17
From: i1874 r17.

```reading
When the shop agent completes the request to judge a conversation message and returns a conversation route whose destination is `build`, the shop service shall keep the conversation route, pick the items of the conversation message with the conversation handoff of the conversation message and keep a node run that denies every tool call whose effect is `writing`.
shall [x1: service the shop agent (constant), x5: service the shop service (constant)]
  when [x2: request, x3: conversation message, x4: conversation route]
    request(x2, shop agent.judge, object: x3)
    complete(e1, subject: x1, object: x2)
    destination(x4) = `build`
    result(x2, x4)
  response [x6: conversation handoff, x7: node run]
    keep(e2, subject: x5, object: x4)
    of(x6, x3)
    request(e3, shop agent.pick items, subject: x5, the items of: x3)
    param(e3, conversation handoff, x6)
    every [x8: tool call]
      effect(x8) = `writing`
      scope
        deny(subject: x7, object: x8)
    keep(e4, subject: x5, object: x7)
```

## r18
From: i1874 r18.

```reading
When the shop agent completes the request to shape the items of a conversation message and returns a conversation answer, the shop service shall complete the request to take forward the conversation message and return the conversation answer.
shall [x1: service the shop agent (constant), x5: service the shop service (constant)]
  when [x2: request, x3: conversation message, x4: conversation answer]
    request(x2, shop agent.shape items, the items of: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response [x6: request]
    request(x6, shop.converse, object: x3)
    complete(e2, subject: x5, object: x6)
    return(e3, subject: x5, object: x4)
```

## r19
From: i1874 r19.

```reading
If the shop agent fails the request to shape the items of a conversation message, then the shop service shall fail the request to take forward the conversation message and name the conversation message.
shall [x1: service the shop agent (constant), x4: service the shop service (constant)]
  if [x2: request, x3: conversation message]
    request(x2, shop agent.shape items, the items of: x3)
    fail(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, shop.converse, object: x3)
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r20
From: i1874 r20.

```reading
When the shop agent completes the request to pick the items of a conversation message and returns an item, the shop service shall give the go-ahead to the item and open a batch.
shall [x1: service the shop agent (constant), x5: service the shop service (constant)]
  when [x2: request, x3: conversation message, x4: item]
    request(x2, shop agent.pick items, the items of: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response [x6: batch]
    request(e2, backlog.give go-ahead, subject: x5, the go-ahead to: x4)
    request(e3, batches.open, subject: x5, object: x6)
```

## r21
From: i1874 r21.

```reading
If the shop agent refuses the request to pick the items of a conversation message with a question, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds the question and not open a batch.
shall [x1: service the shop agent (constant), x5: service the shop service (constant)]
  if [x2: request, x3: conversation message, x4: question]
    request(x2, shop agent.pick items, the items of: x3)
    refuse(e1, subject: x1, object: x2)
    result(x2, x4)
  response [x6: request, x7: conversation answer]
    request(x6, shop.converse, object: x3)
    complete(e2, subject: x5, object: x6)
    in(x4, x7)
    return(e3, subject: x5, object: x7)
    not [x8: batch]
      request(e4, batches.open, subject: x5, object: x8)
```

## r22
From: i1874 r22.

```reading
If the shop agent fails the request to pick the items of a conversation message, then the shop service shall fail the request to take forward the conversation message and name the conversation message.
shall [x1: service the shop agent (constant), x4: service the shop service (constant)]
  if [x2: request, x3: conversation message]
    request(x2, shop agent.pick items, the items of: x3)
    fail(e1, subject: x1, object: x2)
  response [x5: request]
    request(x5, shop.converse, object: x3)
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r23
From: i1874 r23.

```reading
While a conversation message has a conversation route whose destination is `build`, when the batches service completes the request to open a batch, the shop service shall start the run of the batch.
shall [x3: service the batches service (constant), x6: service the shop service (constant)]
  while [x1: conversation message, x2: conversation route]
    destination(x2) = `build`
    of(x2, x1)
  when [x4: request, x5: batch]
    request(x4, batches.open, object: x5)
    complete(e1, subject: x3, object: x4)
  response
    request(e2, shop.start run, subject: x6, the run of: x5)
```

## r24
From: i1874 r24.

```reading
While a conversation message has a conversation route whose destination is `build`, when the shop service completes the request to start the run of a batch, the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds the batch and name every item in the batch.
shall [x3: service the shop service (constant)]
  while [x1: conversation message, x2: conversation route]
    destination(x2) = `build`
    of(x2, x1)
  when [x4: request, x5: batch]
    request(x4, shop.start run, the run of: x5)
    complete(e1, subject: x3, object: x4)
  response [x6: request, x7: conversation answer]
    request(x6, shop.converse, object: x1)
    complete(e2, subject: x3, object: x6)
    in(x5, x7)
    return(e3, subject: x3, object: x7)
    every [x8: item]
      in(x8, x5)
      scope
        name(e4, subject: x3, object: x8)
```

## r25
From: i1874 r25.

```reading
While a conversation message has a conversation route whose destination is `build` and a batch is `building`, if the batches service refuses the request to open another batch with the `batch being built` reason, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds the batch and not start the run of a batch.
shall [x4: service the batches service (constant), x7: service the shop service (constant)]
  while [x1: conversation message, x2: conversation route, x3: batch]
    destination(x2) = `build`
    of(x2, x1)
    status(x3) = `building`
  if [x5: request, x6: batch]
    distinct(x6, x3)
    request(x5, batches.open, object: x6)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "batch being built")
  response [x8: request, x9: conversation answer]
    request(x8, shop.converse, object: x1)
    complete(e2, subject: x7, object: x8)
    in(x6, x9)
    return(e3, subject: x7, object: x9)
    not [x10: batch]
      request(e4, shop.start run, subject: x7, the run of: x10)
```

## r26
From: i1874 r26.

```reading
While a conversation message has a conversation route whose destination is `build` and a batch is `in-review`, if the batches service refuses the request to open another batch with the `batch in review` reason, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds the batch and not start the run of a batch.
shall [x4: service the batches service (constant), x7: service the shop service (constant)]
  while [x1: conversation message, x2: conversation route, x3: batch]
    destination(x2) = `build`
    of(x2, x1)
    status(x3) = `in-review`
  if [x5: request, x6: batch]
    distinct(x6, x3)
    request(x5, batches.open, object: x6)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "batch in review")
  response [x8: request, x9: conversation answer]
    request(x8, shop.converse, object: x1)
    complete(e2, subject: x7, object: x8)
    in(x6, x9)
    return(e3, subject: x7, object: x9)
    not [x10: batch]
      request(e4, shop.start run, subject: x7, the run of: x10)
```

## r27
From: i1874 r27.

```reading
While a conversation message has a conversation route whose destination is `build`, if the batches service refuses the request to open a batch, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds a reason and not start the run of the batch.
shall [x3: service the batches service (constant), x6: service the shop service (constant)]
  while [x1: conversation message, x2: conversation route]
    destination(x2) = `build`
    of(x2, x1)
  if [x4: request, x5: batch]
    request(x4, batches.open, object: x5)
    refuse(e1, subject: x3, object: x4)
  response [x7: request, x8: conversation answer, x9: reason]
    request(x7, shop.converse, object: x1)
    complete(e2, subject: x6, object: x7)
    in(x9, x8)
    return(e3, subject: x6, object: x8)
    not
      request(e4, shop.start run, subject: x6, the run of: x5)
```

## r28
From: i1888 r28.

```reading
While `langgraph` is `missing`, if the shop agent completes the request to pick the items of a conversation message and returns an item, then the shop service shall complete the request to take forward the conversation message, return a conversation answer, name `langgraph` and the installation of the toolchain and not open a batch.
shall [x1: graph library `langgraph` (constant), x2: service the shop agent (constant), x6: service the shop service (constant), x9: toolchain "the toolchain of this repository" (indexical)]
  while
    presence(x1) = `missing`
  if [x3: request, x4: conversation message, x5: item]
    request(x3, shop agent.pick items, the items of: x4)
    complete(e1, subject: x2, object: x3)
    result(x3, x5)
  response [x7: request, x8: conversation answer, x10: installation]
    request(x7, shop.converse, object: x4)
    complete(e2, subject: x6, object: x7)
    return(e3, subject: x6, object: x8)
    name(e4, subject: x6, object: x1)
    of(x10, x9)
    name(e5, subject: x6, object: x10)
    not [x11: batch]
      request(e6, batches.open, subject: x6, object: x11)
```

## r29
From: i1888 r29.

```reading
While a conversation message asks for an item and the conversation message asks for no item whose status is `ready`, if the shop agent completes the request to pick the items of the conversation message and returns the item, then the shop service shall complete the request to take forward the conversation message, return a conversation answer that holds a question, name the item and the status of the item and not open a batch.
shall [x4: service the shop agent (constant), x6: service the shop service (constant)]
  while [x1: conversation message, x2: item]
    ask for(subject: x1, object: x2)
    not [x3: item]
      status(x3) = `ready`
      ask for(subject: x1, object: x3)
  if [x5: request]
    request(x5, shop agent.pick items, the items of: x1)
    complete(e1, subject: x4, object: x5)
    result(x5, x2)
  response [x7: request, x8: conversation answer, x9: question, x10: status]
    request(x7, shop.converse, object: x1)
    complete(e2, subject: x6, object: x7)
    in(x9, x8)
    return(e3, subject: x6, object: x8)
    name(e4, subject: x6, object: x2)
    status(x2) = x10
    name(e5, subject: x6, object: x10)
    not [x11: batch]
      request(e6, batches.open, subject: x6, object: x11)
```

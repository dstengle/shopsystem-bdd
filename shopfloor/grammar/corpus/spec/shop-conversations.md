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

## r7
From: i1871 r7.

```reading
While a route rule matches a conversation message, when the shop service completes the request to route the conversation message, the shop service shall answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
shall [x3: service the shop service (constant)]
  while [x1: route rule, x2: conversation message]
    match#2(subject: x1, object: x2)
  when [x4: request]
    request(x4, shop.route, object: x2)
    complete(e1, subject: x3, object: x4)
  response [x5: conversation handoff, x6: node run]
    of(x5, x2)
    request(e2, shop agent.answer, subject: x3, object: x2)
    param(e2, conversation handoff, x5)
    not [x7: tool call]
      deny(subject: x6, object: x7)
    keep(e3, subject: x3, object: x6)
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

## r9
From: i1871 r9.

```reading
When the shop agent completes the request to judge a conversation message and returns a conversation route, the shop service shall keep the conversation route, answer the conversation message with the conversation handoff of the conversation message and keep a node run that denies no tool call.
shall [x1: service the shop agent (constant), x5: service the shop service (constant)]
  when [x2: request, x3: conversation message, x4: conversation route]
    request(x2, shop agent.judge, object: x3)
    complete(e1, subject: x1, object: x2)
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

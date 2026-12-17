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

## r4
Retires: r1. From: i1714 r4.

```reading
When the person takes forward a conversation message with a conversation handoff, the shop service shall answer the conversation message with the conversation handoff and keep a node run that denies no tool call.
shall [x1: agent the person (constant), x4: service the shop service (constant)]
  when [x2: conversation message, x3: conversation handoff]
    request(e1, shop.converse, subject: x1, object: x2)
    param(e1, conversation handoff, x3)
  response [x5: node run]
    request(e2, shop agent.answer, subject: x4, object: x2)
    param(e2, conversation handoff, x3)
    not [x6: tool call]
      deny(subject: x5, object: x6)
    keep(e3, subject: x4, object: x5)
```

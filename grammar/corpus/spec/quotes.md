# quotes: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: conversation#r1, reworded in request words (0.38.0).

```reading
When a session quotes a message, the conversation service shall keep a quote from the session that cites the message.
shall [x3: service the conversation service (constant)]
  when [x1: session, x2: message]
    request(e1, conversation.quote, subject: x1, object: x2)
  response [x4: quote]
    from(x4, x1)
    cite(subject: x4, object: x2)
    keep(e2, subject: x3, object: x4)
```

## r2
From: conversation#r6, reworded in request words (0.38.0).

```reading
When the person prompts a session, the conversation service shall keep the transcript of the session.
shall [x1: agent the person (constant), x3: service the conversation service (constant)]
  when [x2: session]
    request(e1, conversation.prompt, subject: x1, object: x2)
  response [x4: transcript]
    of(x4, x2)
    keep(e2, subject: x3, object: x4)
```

## r3
From: conversation#r7, reworded in request words (0.38.0).

```reading
When the person reads a quote, the conversation service shall return every message that the quote cites.
shall [x1: agent the person (constant), x3: service the conversation service (constant)]
  when [x2: quote]
    request(e1, conversation.read, subject: x1, object: x2)
  response
    every [x4: message]
      cite(subject: x2, object: x4)
      scope
        return(e2, subject: x3, object: x4)
```

## r4
From: conversation#r9, reworded in request words (0.38.0).

```reading
When a session quotes a queued message, the conversation service shall keep a quote that cites the queued message and return the quote.
shall [x3: service the conversation service (constant)]
  when [x1: session, x2: queued message]
    request(e1, conversation.quote, subject: x1, object: x2)
  response [x4: quote]
    cite(subject: x4, object: x2)
    keep(e2, subject: x3, object: x4)
    return(e3, subject: x3, object: x4)
```

## r5
From: b1042 r5.

```reading
While a session works in a shop folder and a record context records the shop folder, when the session quotes a message, the conversation service shall keep a quote that cites the message and keep the quote in the record context.
shall [x5: service the conversation service (constant)]
  while [x1: session, x2: shop folder, x3: record context]
    work(subject: x1, in: x2)
    record(subject: x3, object: x2)
  when [x4: message]
    request(e1, conversation.quote, subject: x1, object: x4)
  response [x6: quote]
    cite(subject: x6, object: x4)
    keep(e2, subject: x5, object: x6)
    in(x6, x3)
    keep(e3, subject: x5, object: x6)
```

## r6
From: b1043 r6.

```reading
While a context folder holds a layout file that has a shop directory, when a session quotes a message, the conversation service shall keep a quote in the shop directory of the layout file.
shall [x6: service the conversation service (constant)]
  while [x1: context folder, x2: layout file, x3: shop directory]
    of(x3, x2)
    in(x2, x1)
  when [x4: session, x5: message]
    request(e1, conversation.quote, subject: x4, object: x5)
  response [x7: quote, x8: shop directory]
    of(x8, x2)
    in(x7, x8)
    keep(e2, subject: x6, object: x7)
```

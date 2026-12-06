# directives: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: conversation#r16, reworded in request words (0.38.0).

```reading
When a session gives a directive, the conversation service shall keep a directive whose quote cites a message.
shall [x3: service the conversation service (constant)]
  when [x1: session, x2: directive]
    request(e1, conversation.give, subject: x1, object: x2)
  response [x4: directive, x5: quote, x6: message]
    of(x5, x4)
    cite(subject: x5, object: x6)
    keep(e2, subject: x3, object: x4)
```

## r3
From: conversation#r11, reworded in request words (0.38.0).

```reading
When a session promotes a directive whose status is `live` to an item, the conversation service shall set the status of the directive to `promoted` and keep the directive.
shall [x4: service the conversation service (constant)]
  when [x1: session, x2: directive, x3: item]
    status(x2) = `live`
    request(e1, conversation.promote, subject: x1, object: x2, to: x3)
  response
    initiates(e2, subject: x4, status(x2) = `promoted`)
    keep(e3, subject: x4, object: x2)
```

## r4
From: conversation#r14, reworded in request words (0.38.0).

```reading
When a session drops a directive whose status is `live` with a reason, the conversation service shall set the status of the directive to `dropped` and keep the directive.
shall [x4: service the conversation service (constant)]
  when [x1: session, x2: directive, x3: reason]
    status(x2) = `live`
    request(e1, conversation.drop, subject: x1, object: x2)
    param(e1, reason, x3)
  response
    initiates(e2, subject: x4, status(x2) = `dropped`)
    keep(e3, subject: x4, object: x2)
```

## r5
From: conversation#r12, reworded in request words (0.38.0).

```reading
When a session promotes a directive whose status is not `live` to an item, the conversation service shall refuse the request and name the directive.
shall [x4: service the conversation service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x1: session, x2: directive, x3: item]
    not
      status(x2) = `live`
    request(e1, conversation.promote, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r6
From: conversation#r13, reworded in request words (0.38.0).

```reading
When a session promotes a directive to an item that does not exist, the conversation service shall refuse the request and name the item.
shall [x4: service the conversation service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x1: session, x2: directive, x3: item]
    not
      exists(x3)
    request(e1, conversation.promote, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r7
From: conversation#r15, reworded in request words (0.38.0).

```reading
When a session drops a directive whose status is not `live` with a reason, the conversation service shall refuse the request and name the directive.
shall [x4: service the conversation service (constant), x5: request "the request the trigger makes" (indexical)]
  when [x1: session, x2: directive, x3: reason]
    not
      status(x2) = `live`
    request(e1, conversation.drop, subject: x1, object: x2)
    param(e1, reason, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r8
From: b1042 r8.

```reading
While a session works in a shop folder and a record context records the shop folder, when the session gives a directive, the conversation service shall keep the directive in the record context.
shall [x5: service the conversation service (constant)]
  while [x1: session, x2: shop folder, x3: record context]
    work(subject: x1, in: x2)
    record(subject: x3, object: x2)
  when [x4: directive]
    request(e1, conversation.give, subject: x1, object: x4)
  response
    in(x4, x3)
    keep(e2, subject: x5, object: x4)
```

## r9
From: b1043 r9.

```reading
While a context folder holds a layout file that has a shop directory, when a session gives a directive, the conversation service shall keep a directive in the shop directory of the layout file.
shall [x6: service the conversation service (constant)]
  while [x1: context folder, x2: layout file, x3: shop directory]
    of(x3, x2)
    in(x2, x1)
  when [x4: session, x5: directive]
    request(e1, conversation.give, subject: x4, object: x5)
  response [x7: directive, x8: shop directory]
    of(x8, x2)
    in(x7, x8)
    keep(e2, subject: x6, object: x7)
```

## r11
From: b1107 r11.

```reading
While the number of directives whose status is `live` is more than ten, when a session starts, the conversation service shall notify the session of the directive review.
shall [x3: service the conversation service (constant), x4: agent the directive review (constant)]
  while
    count more than 10 [x1: directive]
      status(x1) = `live`
  when [x2: session]
    start(e1, subject: x2)
  response
    notify(e2, subject: x3, object: x2, of: x4)
```

## r12
From: b1107 r12.

```reading
While a directive is `live` and the directive outlasts the directive age limit, when a session starts, the conversation service shall notify the session of the directive and the directive review.
shall [x2: agent the directive age limit (constant), x4: service the conversation service (constant), x5: agent the directive review (constant)]
  while [x1: directive]
    status(x1) = `live`
    outlast(subject: x1, object: x2)
  when [x3: session]
    start(e1, subject: x3)
  response
    notify(e2, subject: x4, object: x3, of: x1)
    notify(e3, subject: x4, object: x3, of: x5)
```

## r13
Retires: r2. From: b1107 r13.

```reading
When a session starts, the conversation service shall notify the session of the quote of every directive whose status is `live` and notify the person of the number of directives whose status is `live`.
shall [x2: service the conversation service (constant), x5: agent the person (constant)]
  when [x1: session]
    start(e1, subject: x1)
  response [x6: number]
    every [x3: directive]
      status(x3) = `live`
      scope [x4: quote]
        of(x4, x3)
        notify(e2, subject: x2, object: x1, of: x4)
    number x6 of [x7: directive]
      status(x7) = `live`
    notify(e3, subject: x2, object: x5, of: x6)
```

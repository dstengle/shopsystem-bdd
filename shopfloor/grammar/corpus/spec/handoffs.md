# handoffs: every live line with its intended reading

## r1
From: b1191 r1.

```reading
When a session hands off a handoff with a summary, the conversation service shall keep a handoff that holds the summary, the number of directives whose status is `live`, the plugin that the session runs and the installed plugin.
shall [x4: service the conversation service (constant), x8: plugin "the plugin the request is made with" (indexical), x9: installed plugin "the plugin that Claude Code has installed" (indexical)]
  when [x1: session, x2: handoff, x3: summary]
    request(e1, conversation.hand off, subject: x1, object: x2)
    param(e1, summary, x3)
  response [x5: handoff, x6: number]
    in(x3, x5)
    keep(e2, subject: x4, object: x5)
    number x6 of [x7: directive]
      status(x7) = `live`
    keep(e3, subject: x4, object: x6)
    run#5(subject: x1, object: x8)
    keep(e4, subject: x4, object: x8)
    keep(e5, subject: x4, object: x9)
```

## r2
From: b1191 r2.

```reading
While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when a session hands off a handoff, the conversation service shall keep a handoff that holds the batch.
shall [x4: service the conversation service (constant)]
  while [x1: batch]
    not
      status(x1) = `merged`
    not
      status(x1) = `abandoned`
  when [x2: session, x3: handoff]
    request(e1, conversation.hand off, subject: x2, object: x3)
  response [x5: handoff]
    in(x1, x5)
    keep(e2, subject: x4, object: x5)
```

## r3
From: b1191 r3.

```reading
While the status of an item is `needs-input`, when a session hands off a handoff, the conversation service shall keep a handoff that holds the item.
shall [x4: service the conversation service (constant)]
  while [x1: item]
    status(x1) = `needs-input`
  when [x2: session, x3: handoff]
    request(e1, conversation.hand off, subject: x2, object: x3)
  response [x5: handoff]
    in(x1, x5)
    keep(e2, subject: x4, object: x5)
```

## r5
From: b1191 r5.

```reading
While an earlier handoff is `open`, when a session hands off a handoff, the conversation service shall set the status of the earlier handoff to `superseded` and keep the handoff.
shall [x4: service the conversation service (constant)]
  while [x1: earlier handoff]
    status(x1) = `open`
  when [x2: session, x3: handoff]
    request(e1, conversation.hand off, subject: x2, object: x3)
  response
    initiates(e2, subject: x4, status(x1) = `superseded`)
    keep(e3, subject: x4, object: x3)
```

## r6
From: b1191 r6.

```reading
While a handoff is `open`, when a session starts, the conversation service shall notify the session of the handoff.
shall [x3: service the conversation service (constant)]
  while [x1: handoff]
    status(x1) = `open`
  when [x2: session]
    start(e1, subject: x2)
  response
    notify(e2, subject: x3, object: x2, of: x1)
```

## r7
From: b1191 r7.

```reading
When a session takes up a handoff whose status is `open`, the conversation service shall set the status of the handoff to `taken` and keep the handoff.
shall [x3: service the conversation service (constant)]
  when [x1: session, x2: handoff]
    status(x2) = `open`
    request(e1, conversation.take up, subject: x1, object: x2)
  response
    initiates(e2, subject: x3, status(x2) = `taken`)
    keep(e3, subject: x3, object: x2)
```

## r8
From: b1191 r8.

```reading
When a session takes up a handoff whose status is not `open`, the conversation service shall refuse the request and name the handoff.
shall [x3: service the conversation service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x1: session, x2: handoff]
    not
      status(x2) = `open`
    request(e1, conversation.take up, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r10
Retires: r9. From: i1521 r10.

```reading
If a session takes up a handoff that does not exist, then the conversation service shall refuse the request and name the handoff.
shall [x3: service the conversation service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: handoff]
    not
      exists(x2)
    request(e1, conversation.take up, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r11
Retires: r4. From: i1615 r11.

```reading
While an epic is `started`, when a session hands off a handoff, the conversation service shall keep a handoff that holds the epic, the number of items in the epic whose status is not `delivered` and the number of items in the epic whose status is `withdrawn`.
shall [x4: service the conversation service (constant)]
  while [x1: epic]
    status(x1) = `started`
  when [x2: session, x3: handoff]
    request(e1, conversation.hand off, subject: x2, object: x3)
  response [x5: handoff, x6: number, x8: number]
    in(x1, x5)
    keep(e2, subject: x4, object: x5)
    number x6 of [x7: item]
      in(x7, x1)
      not
        status(x7) = `delivered`
    keep(e3, subject: x4, object: x6)
    number x8 of [x9: item]
      in(x9, x1)
      status(x9) = `withdrawn`
    keep(e4, subject: x4, object: x8)
```

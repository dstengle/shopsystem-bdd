# items: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: readiness#r23, reworded in request words (0.38.0).

```reading
While an item is `shaped` and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `shaped`
    meet(subject: x1, object: x2)
  when
    request(e1, backlog.ready, subject: x3, object: x1)
  response
    initiates(e2, subject: x4, status(x1) = `ready`)
```

## r2
From: readiness#r24, reworded in request words (0.38.0).

```reading
While an item is `shaped` and the item does not meet the readiness bar, if the person readies the item, then the backlog service shall refuse the request and name every bar check that the item does not meet.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x3: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: item]
    status(x1) = `shaped`
    not
      meet(subject: x1, object: x2)
  if
    request(e1, backlog.ready, subject: x3, object: x1)
  response
    refuse(e2, subject: x4, object: x5)
    every [x6: bar check]
      not
        meet(subject: x1, object: x6)
      scope
        name(e3, subject: x4, object: x6)
```

## r4
From: readiness#r4, reworded in request words (0.38.0).

```reading
When the person readies an item, the backlog service shall not ask a question.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: item]
    request(e1, backlog.ready, subject: x1, object: x2)
  response
    not [x4: question]
      request(e2, context requests.ask, subject: x3, object: x4)
```

## r5
From: readiness#r36, reworded in request words (0.38.0).

```reading
While an item is `shaped` and a term in the item violates a rule, if the person readies the item, then the backlog service shall refuse the request and name the term and the rule.
shall [x4: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: term, x3: rule]
    status(x1) = `shaped`
    in(x2, x1)
    violate(subject: x2, object: x3)
  if
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
    name(e4, subject: x5, object: x3)
```

## r6
From: readiness#r41, reworded in request words (0.38.0).

```reading
While an item is `shaped` and a requirement in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name the requirement.
shall [x4: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement]
    status(x1) = `shaped`
    in(x2, x1)
    not [x3: translation]
      of(x3, x2)
  if
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r7
From: readiness#r46, reworded in request words (0.38.0).

```reading
While `universal` does not exist and an item is `shaped` and a universal condition in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name the universal condition.
shall [x1: capability `universal` (constant), x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: item, x3: universal condition]
    not
      exists(x1)
    status(x2) = `shaped`
    in(x3, x2)
    not [x4: translation]
      of(x4, x3)
  if
    request(e1, backlog.ready, subject: x5, object: x2)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r8
From: readiness#r50, reworded in request words (0.38.0).

```reading
While an item is `shaped` and a requirement in the item has no parse and a different requirement in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name every requirement in the item that has no parse and every requirement in the item that has no translation.
shall [x6: agent the person (constant), x7: service the backlog service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x4: requirement]
    status(x1) = `shaped`
    in(x2, x1)
    not [x3: parse]
      of(x3, x2)
    distinct(x4, x2)
    in(x4, x1)
    not [x5: translation]
      of(x5, x4)
  if
    request(e1, backlog.ready, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    every [x9: requirement]
      in(x9, x1)
      not [x10: parse]
        of(x10, x9)
      scope
        name(e3, subject: x7, object: x9)
    every [x11: requirement]
      in(x11, x1)
      not [x12: translation]
        of(x12, x11)
      scope
        name(e4, subject: x7, object: x11)
```

## r9
From: readiness#r54, reworded in request words (0.38.0).

```reading
While an item is `shaped` and the item holds a chore and the item holds no requirement, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: chore]
    status(x1) = `shaped`
    in(x2, x1)
    not [x3: requirement]
      in(x3, x1)
  when
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    initiates(e2, subject: x5, status(x1) = `ready`)
```

## r11
From: backlog#r5, reworded in request words (0.38.0).

```reading
When the person links an item, the backlog service shall keep a dependency on the item.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: item]
    request(e1, backlog.link, subject: x1, object: x2)
  response [x4: dependency]
    on(x4, x2)
    keep(e2, subject: x3, object: x4)
```

## r13
From: backlog#r22, reworded in request words (0.38.0).

```reading
When the person notes an idea, the backlog service shall keep an item whose status is `idea`.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: idea]
    request(e1, backlog.note idea, subject: x1, object: x2)
  response [x4: item]
    status(x4) = `idea`
    keep(e2, subject: x3, object: x4)
```

## r16
From: backlog#r25, reworded in request words (0.38.0).

```reading
When the person rates an item with the value `high-value` and the urgency `low-urgency` and the size `small`, the backlog service shall set the value of the item to `high-value`, set the urgency of the item to `low-urgency`, set the size of the item to `small` and keep the item.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: item]
    request(e1, backlog.rate, subject: x1, object: x2)
    param(e1, value, `high-value`)
    param(e1, urgency, `low-urgency`)
    param(e1, size, `small`)
  response
    initiates(e2, subject: x3, value(x2) = `high-value`)
    initiates(e3, subject: x3, urgency(x2) = `low-urgency`)
    initiates(e4, subject: x3, size(x2) = `small`)
    keep(e5, subject: x3, object: x2)
```

## r17
From: backlog#r26, reworded in request words (0.38.0).

```reading
While an item is not `delivered` and a dependency on the item exists and another item has the dependency, when the person lists the backlog, the backlog service shall return the item and the dependency.
shall [x4: agent the person (constant), x5: backlog "the backlog of this bounded context" (indexical), x6: service the backlog service (constant)]
  while [x1: item, x2: dependency, x3: item]
    not
      status(x1) = `delivered`
    on(x2, x1)
    exists(x2)
    distinct(x3, x1)
    of(x2, x3)
  when
    request(e1, backlog.list, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x3)
    return(e3, subject: x6, object: x2)
```

## r20
From: backlog#r41, reworded in request words (0.38.0).

```reading
While the status of an item is `needs-input`, when the person answers the item, the backlog service shall set the status of the item to `shaped` and keep the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `needs-input`
  when
    request(e1, backlog.answer, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `shaped`)
    keep(e3, subject: x3, object: x1)
```

## r21
From: backlog#r42, reworded in request words (0.38.0).

```reading
While the status of an item is `needs-input`, when the person lists the backlog, the backlog service shall return the item and every question on the item.
shall [x2: agent the person (constant), x3: backlog "the backlog of this bounded context" (indexical), x4: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `needs-input`
  when
    request(e1, backlog.list, subject: x2, object: x3)
  response
    return(e2, subject: x4, object: x1)
    every [x5: question]
      on(x5, x1)
      scope
        return(e3, subject: x4, object: x5)
```

## r23
From: backlog#r33, reworded in request words (0.38.0).

```reading
While the shared store is `unreachable`, when the person notes an idea, the backlog service shall keep an item whose status is `idea`, name the shared store and complete the request.
shall [x1: shared store "the shared store of this repository" (indexical), x2: agent the person (constant), x4: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    availability(x1) = `unreachable`
  when [x3: idea]
    request(e1, backlog.note idea, subject: x2, object: x3)
  response [x5: item]
    status(x5) = `idea`
    keep(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    complete(e4, subject: x4, object: x6)
```

## r24
From: backlog#r34, reworded in request words (0.38.0).

```reading
While this repository is in the workspace of a task, if the person notes an idea, then the backlog service shall refuse the request and name the task.
shall [x1: repository "the repository the request is made in" (indexical), x4: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: task, x3: workspace]
    of(x3, x2)
    in(x1, x3)
  if [x5: idea]
    request(e1, backlog.note idea, subject: x4, object: x5)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r25
From: backlog#r35, reworded in request words (0.38.0).

```reading
While this repository is in a workspace that has a workspace name and the shared workspace of the workspace has a different workspace name, when the person notes an idea, the backlog service shall keep an item whose status is `idea` and keep the shared workspace.
shall [x1: repository "the repository the request is made in" (indexical), x6: agent the person (constant), x8: service the backlog service (constant)]
  while [x2: workspace, x3: workspace name, x4: shared workspace, x5: workspace name]
    of(x3, x2)
    in(x1, x2)
    of(x4, x2)
    distinct(x5, x3)
    of(x5, x4)
  when [x7: idea]
    request(e1, backlog.note idea, subject: x6, object: x7)
  response [x9: item]
    status(x9) = `idea`
    keep(e2, subject: x8, object: x9)
    keep(e3, subject: x8, object: x4)
```

## r26
From: backlog#r36, reworded in request words (0.38.0).

```reading
While an item exists, when the person lists the backlog, the backlog service shall return the item, the title of the item, the status of the item, the provenance of the item, the value of the item, the urgency of the item and the size of the item.
shall [x2: agent the person (constant), x3: backlog "the backlog of this bounded context" (indexical), x4: service the backlog service (constant)]
  while [x1: item]
    exists(x1)
  when
    request(e1, backlog.list, subject: x2, object: x3)
  response [x5: title, x6: status, x7: provenance, x8: value, x9: urgency, x10: size]
    return(e2, subject: x4, object: x1)
    of(x5, x1)
    return(e3, subject: x4, object: x5)
    status(x1) = x6
    return(e4, subject: x4, object: x6)
    provenance(x1) = x7
    return(e5, subject: x4, object: x7)
    value(x1) = x8
    return(e6, subject: x4, object: x8)
    urgency(x1) = x9
    return(e7, subject: x4, object: x9)
    size(x1) = x10
    return(e8, subject: x4, object: x10)
```

## r28
From: backlog#r44, reworded in request words (0.38.0).

```reading
While the status of an item is `idea` and the item has no shaping note, when the person lists the backlog, the backlog service shall return the item and name the note.
shall [x3: agent the person (constant), x4: backlog "the backlog of this bounded context" (indexical), x5: service the backlog service (constant), x6: parameter note (constant)]
  while [x1: item]
    status(x1) = `idea`
    not [x2: shaping note]
      of(x2, x1)
  when
    request(e1, backlog.list, subject: x3, object: x4)
  response
    return(e2, subject: x5, object: x1)
    name(e3, subject: x5, object: x6)
```

## r30
From: intake#r10, reworded in request words (0.38.0).

```reading
While an item is `shaped` and a request line of the item is not `accepted`, `refused` or `withdrawn`, if a session readies the item, then the backlog service shall refuse the request and name the request line.
shall [x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: request line]
    status(x1) = `shaped`
    of(x2, x1)
    not
      line outcome(x2) = `accepted`
    not
      line outcome(x2) = `refused`
    not
      line outcome(x2) = `withdrawn`
  if [x3: session]
    request(e1, backlog.ready, subject: x3, object: x1)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r31
From: b431 r31.

```reading
While an item is `ready`, when the person reopens the item, the backlog service shall set the status of the item to `shaped` and keep the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `ready`
  when
    request(e1, backlog.reopen, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `shaped`)
    keep(e3, subject: x3, object: x1)
```

## r32
From: b431 r32.

```reading
While an item is not `ready`, if the person reopens the item, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    not
      status(x1) = `ready`
  if
    request(e1, backlog.reopen, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r34
From: b281 r34.

```reading
While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person merges the item, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    or
      case
        status(x1) = `delivered`
      case
        status(x1) = `refused`
      case
        status(x1) = `withdrawn`
  if
    request(e1, backlog.merge, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r35
From: b281 r35.

```reading
While an item is `ready` and the item meets the readiness bar, when the person readies the item, the backlog service shall complete the request and keep the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x3: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: item]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
  when
    request(e1, backlog.ready, subject: x3, object: x1)
  response
    complete(e2, subject: x4, object: x5)
    keep(e3, subject: x4, object: x1)
```

## r36
From: b281 r36.

```reading
While an item is `ready` and the item does not meet the readiness bar, if the person readies the item, then the backlog service shall refuse the request and name every bar check that the item does not meet.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x3: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: item]
    status(x1) = `ready`
    not
      meet(subject: x1, object: x2)
  if
    request(e1, backlog.ready, subject: x3, object: x1)
  response
    refuse(e2, subject: x4, object: x5)
    every [x6: bar check]
      not
        meet(subject: x1, object: x6)
      scope
        name(e3, subject: x4, object: x6)
```

## r37
Retires: r3. From: b281 r37.

```reading
While an item is not `shaped` and the item is not `ready`, if the person readies the item, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    not
      status(x1) = `shaped`
    not
      status(x1) = `ready`
  if
    request(e1, backlog.ready, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r39
From: b281 r39.

```reading
While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person annotates the item, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    or
      case
        status(x1) = `delivered`
      case
        status(x1) = `refused`
      case
        status(x1) = `withdrawn`
  if
    request(e1, backlog.annotate, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r40
From: b444 r40.

```reading
While an item is `shaped` and a requirement in the item uses a construct that has no catalogue entry, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the construct.
shall [x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x3: construct]
    status(x1) = `shaped`
    in(x2, x1)
    not [x4: catalogue entry]
      of(x4, x3)
    use(subject: x2, object: x3)
  if
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x3)
```

## r41
From: b477 r41.

```reading
While an item is `shaped` and a model line in the item violates a rule, if the person readies the item, then the backlog service shall refuse the request and name the model line and the rule.
shall [x4: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: model line, x3: rule]
    status(x1) = `shaped`
    in(x2, x1)
    violate(subject: x2, object: x3)
  if
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
    name(e4, subject: x5, object: x3)
```

## r43
From: b484 r43.

```reading
If the person merges a successor with the successor and a reason, then the backlog service shall refuse the request and name the successor.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: successor, x3: reason]
    request(e1, backlog.merge, subject: x1, object: x2)
    param(e1, successor, x2)
    param(e1, reason, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r45
From: b484 r45.

```reading
While the status of a successor is one of `delivered`, `refused` or `withdrawn` and the status of an item is one of `idea`, `shaped`, `ready` or `needs-input`, if the person merges the item with the successor and a reason, then the backlog service shall refuse the request and name the successor.
shall [x3: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: successor, x2: item]
    or
      case
        status(x1) = `delivered`
      case
        status(x1) = `refused`
      case
        status(x1) = `withdrawn`
    or
      case
        status(x2) = `idea`
      case
        status(x2) = `shaped`
      case
        status(x2) = `ready`
      case
        status(x2) = `needs-input`
  if [x4: reason]
    request(e1, backlog.merge, subject: x3, object: x2)
    param(e1, successor, x1)
    param(e1, reason, x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r46
From: b480 r46.

```reading
While the status of an item is `in-batch`, if the person merges the item, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    status(x1) = `in-batch`
  if
    request(e1, backlog.merge, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r47
From: b480 r47.

```reading
While the status of an item is `in-batch`, if the person annotates the item, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    status(x1) = `in-batch`
  if
    request(e1, backlog.annotate, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r49
From: b459 r49.

```reading
While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person retitles the item, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    or
      case
        status(x1) = `delivered`
      case
        status(x1) = `refused`
      case
        status(x1) = `withdrawn`
  if
    request(e1, backlog.retitle, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r50
From: b459 r50.

```reading
While the status of an item is one of `idea` or `shaped` and the item holds a requirement, when the person splits the item with the requirement, the backlog service shall keep another item that holds the requirement and name the item.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item, x2: requirement]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `shaped`
    in(x2, x1)
  when
    request(e1, backlog.split, subject: x3, object: x1)
    param(e1, requirement, x2)
  response [x5: item]
    distinct(x5, x1)
    in(x2, x5)
    keep(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x5)
```

## r51
From: b459 r51.

```reading
While a requirement is in an item and the status of another item is one of `idea` or `shaped`, if the person splits the item with the requirement, then the backlog service shall refuse the request and name the requirement.
shall [x4: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: item, x3: item]
    in(x1, x2)
    distinct(x3, x2)
    or
      case
        status(x3) = `idea`
      case
        status(x3) = `shaped`
  if
    request(e1, backlog.split, subject: x4, object: x3)
    param(e1, requirement, x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r52
From: b459 r52.

```reading
While the status of an item is not `idea` or `shaped`, if the person splits the item, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    not
      status(x1) = `idea`
    not
      status(x1) = `shaped`
  if
    request(e1, backlog.split, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r53
From: b516 r53.

```reading
While an item is `shaped` and the item holds a universal condition and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: universal condition]
    status(x1) = `shaped`
    in(x2, x1)
    not [x3: requirement]
      in(x3, x1)
    meet(subject: x1, object: x4)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    initiates(e2, subject: x6, status(x1) = `ready`)
```

## r54
From: b516 r54.

```reading
While an item is `shaped` and the item holds no requirement and a universal condition in the item has no translation, if the person readies the item, then the backlog service shall refuse the request and name the universal condition.
shall [x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: universal condition]
    status(x1) = `shaped`
    not [x2: requirement]
      in(x2, x1)
    in(x3, x1)
    not [x4: translation]
      of(x4, x3)
  if
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r56
From: b578 r56.

```reading
While an item is `in-batch`, when a session delivers the item, the backlog service shall set the status of the item to `delivered`.
shall [x3: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `in-batch`
  when [x2: session]
    request(e1, backlog.deliver, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `delivered`)
```

## r57
From: b578 r57.

```reading
While an item is `in-batch`, when a session restores the item, the backlog service shall set the status of the item to `ready`.
shall [x3: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `in-batch`
  when [x2: session]
    request(e1, backlog.restore, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `ready`)
```

## r58
From: b578 r58.

```reading
While an item is `in-batch`, when a session suspends the item with a question, the backlog service shall set the status of the item to `needs-input` and keep the question on the item.
shall [x4: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `in-batch`
  when [x2: session, x3: question]
    request(e1, backlog.suspend, subject: x2, object: x1)
    param(e1, question, x3)
  response
    initiates(e2, subject: x4, status(x1) = `needs-input`)
    on(x3, x1)
    keep(e3, subject: x4, object: x3)
```

## r59
From: b578 r59.

```reading
While an item is `ready`, when a session allocates the item, the backlog service shall set the status of the item to `in-batch`.
shall [x3: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `ready`
  when [x2: session]
    request(e1, backlog.allocate, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `in-batch`)
```

## r60
From: b585 r60.

```reading
While an item is not `ready`, if a session allocates the item, then the backlog service shall refuse the request and name the item and the `item not ready` reason.
shall [x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical), x5: reason `item not ready` (parameter)]
  while [x1: item]
    not
      status(x1) = `ready`
  if [x2: session]
    request(e1, backlog.allocate, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
    name(e4, subject: x3, object: x5)
```

## r61
From: b585 r61.

```reading
While an item is not `in-batch`, if a session delivers the item, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.
shall [x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical), x5: reason `item not in-batch` (parameter)]
  while [x1: item]
    not
      status(x1) = `in-batch`
  if [x2: session]
    request(e1, backlog.deliver, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
    name(e4, subject: x3, object: x5)
```

## r62
From: b585 r62.

```reading
While an item is not `in-batch`, if a session restores the item, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.
shall [x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical), x5: reason `item not in-batch` (parameter)]
  while [x1: item]
    not
      status(x1) = `in-batch`
  if [x2: session]
    request(e1, backlog.restore, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
    name(e4, subject: x3, object: x5)
```

## r63
From: b585 r63.

```reading
While an item is not `in-batch`, if a session suspends the item with a question, then the backlog service shall refuse the request and name the item and the `item not in-batch` reason.
shall [x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical), x6: reason `item not in-batch` (parameter)]
  while [x1: item]
    not
      status(x1) = `in-batch`
  if [x2: session, x3: question]
    request(e1, backlog.suspend, subject: x2, object: x1)
    param(e1, question, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    name(e4, subject: x4, object: x6)
```

## r65
From: b654 r65.

```reading
While an item is `shaped` and the item moves a term and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: term]
    status(x1) = `shaped`
    move(subject: x1, object: x2)
    not [x3: requirement]
      in(x3, x1)
    meet(subject: x1, object: x4)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    initiates(e2, subject: x6, status(x1) = `ready`)
```

## r66
From: b648 r66.

```reading
While an item is `shaped` and the item meets the readiness bar and a capability holds a requirement id that the item holds, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x3: capability, x4: requirement id]
    status(x1) = `shaped`
    meet(subject: x1, object: x2)
    in(x4, x1)
    in(x4, x3)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    initiates(e2, subject: x6, status(x1) = `ready`)
```

## r67
From: b648 r67.

```reading
While an item is `ready` and the item meets the readiness bar and a capability holds a requirement id that the item holds, when the person readies the item, the backlog service shall complete the request and keep the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: capability, x4: requirement id]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x4, x1)
    in(x4, x3)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    complete(e2, subject: x6, object: x7)
    keep(e3, subject: x6, object: x1)
```

## r68
From: b688 r68.

```reading
While an item is `shaped` and the item imports a pack and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: pack]
    status(x1) = `shaped`
    import#4(subject: x1, object: x2)
    not [x3: requirement]
      in(x3, x1)
    meet(subject: x1, object: x4)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    initiates(e2, subject: x6, status(x1) = `ready`)
```

## r69
From: b688 r69.

```reading
While an item is `shaped` and the item retires a term and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: term]
    status(x1) = `shaped`
    retire#7(subject: x1, object: x2)
    not [x3: requirement]
      in(x3, x1)
    meet(subject: x1, object: x4)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    initiates(e2, subject: x6, status(x1) = `ready`)
```

## r70
From: b694 r70.

```reading
While an item is `shaped` and the item imports a pack and the pack has a term and an element refers to the term and the term spells another element and the item retires another term that means the element and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x7: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the person (constant), x9: service the backlog service (constant)]
  while [x1: item, x2: pack, x3: term, x4: element, x5: element, x6: term]
    status(x1) = `shaped`
    import#4(subject: x1, object: x2)
    of(x3, x2)
    refer#3(subject: x4, to: x3)
    distinct(x5, x4)
    spell(subject: x3, object: x5)
    distinct(x6, x3)
    mean(subject: x6, object: x5)
    retire#7(subject: x1, object: x6)
    meet(subject: x1, object: x7)
  when
    request(e1, backlog.ready, subject: x8, object: x1)
  response
    initiates(e2, subject: x9, status(x1) = `ready`)
```

## r71
From: b705 r71.

```reading
While an item is `shaped` and the item holds a port line and the item holds a core line and the port line supports the requirement id of the core line, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: port line, x3: core line, x4: requirement id]
    status(x1) = `shaped`
    in(x2, x1)
    in(x3, x1)
    of(x4, x3)
    support(subject: x2, object: x4)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    initiates(e2, subject: x6, status(x1) = `ready`)
```

## r72
From: b721 r72.

```reading
While an item is `shaped` and the item holds a port line that governs an operation and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, if the person readies the item, then the backlog service shall refuse the request and name the operation outcome and `v_pb2`.
shall [x7: agent the person (constant), x8: service the backlog service (constant), x9: request "the request the trigger makes" (indexical), x10: thing `v_pb2` (parameter)]
  while [x1: item, x2: port line, x3: operation, x4: operation outcome]
    status(x1) = `shaped`
    govern(subject: x2, object: x3)
    in(x2, x1)
    of(x4, x3)
    not [x5: core line]
      handle(subject: x5, object: x4)
    not [x6: port line]
      exclude(subject: x6, object: x4)
  if
    request(e1, backlog.ready, subject: x7, object: x1)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x4)
    name(e4, subject: x8, object: x10)
```

## r75
Retires: r64. From: b790 r75.

```reading
While an item is `shaped` and the item holds a model line that moves to a module and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x5: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x6: agent the person (constant), x7: service the backlog service (constant)]
  while [x1: item, x2: model line, x3: module]
    status(x1) = `shaped`
    move#4(subject: x2, to: x3)
    in(x2, x1)
    not [x4: requirement]
      in(x4, x1)
    meet(subject: x1, object: x5)
  when
    request(e1, backlog.ready, subject: x6, object: x1)
  response
    initiates(e2, subject: x7, status(x1) = `ready`)
```

## r76
Retires: r73. From: b790 r76.

```reading
While an item is `shaped` and a module holds a lifecycle and the lifecycle has a transition and another module holds an operation that performs the transition and the item holds a core line that uses the operation, if the person readies the item, then the backlog service shall refuse the request and name the core line and `v_m9`.
shall [x8: agent the person (constant), x9: service the backlog service (constant), x10: request "the request the trigger makes" (indexical), x11: thing `v_m9` (parameter)]
  while [x1: item, x2: module, x3: lifecycle, x4: transition, x5: module, x6: operation, x7: core line]
    status(x1) = `shaped`
    in(x3, x2)
    of(x4, x3)
    distinct(x5, x2)
    perform(subject: x6, object: x4)
    in(x6, x5)
    use(subject: x7, object: x6)
    in(x7, x1)
  if
    request(e1, backlog.ready, subject: x8, object: x1)
  response
    refuse(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x7)
    name(e4, subject: x9, object: x11)
```

## r77
From: b1043 r77.

```reading
While a context folder holds a layout file that has a shop directory, when the person notes an idea, the backlog service shall keep an item in the shop directory of the layout file.
shall [x4: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: context folder, x2: layout file, x3: shop directory]
    of(x3, x2)
    in(x2, x1)
  when [x5: idea]
    request(e1, backlog.note idea, subject: x4, object: x5)
  response [x7: item, x8: shop directory]
    of(x8, x2)
    in(x7, x8)
    keep(e2, subject: x6, object: x7)
```

## r78
From: b1061 r78.

```reading
While an item is `shaped` and the item imports a module and the module holds a term and the item holds a requirement that uses the term, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: module, x3: term, x4: requirement]
    status(x1) = `shaped`
    import#7(subject: x1, object: x2)
    in(x3, x2)
    use(subject: x4, object: x3)
    in(x4, x1)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    initiates(e2, subject: x6, status(x1) = `ready`)
```

## r80
From: b1121 r80.

```reading
While an item is one of `delivered`, `refused` or `withdrawn`, when a session starts, the backlog service shall not notify the session of the item.
shall [x3: service the backlog service (constant)]
  while [x1: item]
    or
      case
        status(x1) = `delivered`
      case
        status(x1) = `refused`
      case
        status(x1) = `withdrawn`
  when [x2: session]
    start(e1, subject: x2)
  response
    not
      notify(e2, subject: x3, object: x2, of: x1)
```

## r82
From: b1121 r82.

```reading
While a batch is not `merged` or `abandoned`, when a session starts, the backlog service shall notify the session of the batch.
shall [x3: service the backlog service (constant)]
  while [x1: batch]
    not
      status(x1) = `merged`
    not
      status(x1) = `abandoned`
  when [x2: session]
    start(e1, subject: x2)
  response
    notify(e2, subject: x3, object: x2, of: x1)
```

## r83
From: b1121 r83.

```reading
While a batch is one of `merged` or `abandoned`, when a session starts, the backlog service shall not notify the session of the batch.
shall [x3: service the backlog service (constant)]
  while [x1: batch]
    or
      case
        status(x1) = `merged`
      case
        status(x1) = `abandoned`
  when [x2: session]
    start(e1, subject: x2)
  response
    not
      notify(e2, subject: x3, object: x2, of: x1)
```

## r84
From: b1094 r84.

```reading
When the person links an item to a report, the backlog service shall keep the item that refers to the report and keep the report that refers to the item.
shall [x1: agent the person (constant), x4: service the backlog service (constant)]
  when [x2: item, x3: report]
    request(e1, backlog.link report, subject: x1, object: x2, to: x3)
  response
    refer#6(subject: x2, to: x3)
    keep(e2, subject: x4, object: x2)
    refer#7(subject: x3, to: x2)
    keep(e3, subject: x4, object: x3)
```

## r85
From: b1094 r85.

```reading
If the person links an item that does not exist to a report, then the backlog service shall refuse the request and name the item.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: report]
    not
      exists(x2)
    request(e1, backlog.link report, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r87
From: b1094 r87.

```reading
While a report refers to an item, when the person unlinks the item from the report, the backlog service shall keep a report that does not refer to the item.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: report, x2: item]
    refer#7(subject: x1, to: x2)
  when
    request(e1, backlog.unlink, subject: x3, object: x2, from: x1)
  response [x5: report]
    not
      refer#7(subject: x5, to: x2)
    keep(e2, subject: x4, object: x5)
```

## r88
From: b1094 r88.

```reading
While an item refers to a report, when the person unlinks the item from the report, the backlog service shall keep an item that does not refer to the report.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item, x2: report]
    refer#6(subject: x1, to: x2)
  when
    request(e1, backlog.unlink, subject: x3, object: x1, from: x2)
  response [x5: item]
    not
      refer#6(subject: x5, to: x2)
    keep(e2, subject: x4, object: x5)
```

## r90
From: b1095 r90.

```reading
While an item refers to a report and the item is `shaped` and the item meets the readiness bar, when the person readies the item, the backlog service shall keep an entry on the report.
shall [x3: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: report]
    refer#6(subject: x1, to: x2)
    status(x1) = `shaped`
    meet(subject: x1, object: x3)
  when
    request(e1, backlog.ready, subject: x4, object: x1)
  response [x6: entry]
    on(x6, x2)
    keep(e2, subject: x5, object: x6)
```

## r91
From: b1095 r91.

```reading
While an item refers to a report and the item is `ready`, when a session allocates the item, the backlog service shall keep an entry on the report.
shall [x4: service the backlog service (constant)]
  while [x1: item, x2: report]
    refer#6(subject: x1, to: x2)
    status(x1) = `ready`
  when [x3: session]
    request(e1, backlog.allocate, subject: x3, object: x1)
  response [x5: entry]
    on(x5, x2)
    keep(e2, subject: x4, object: x5)
```

## r92
From: b1095 r92.

```reading
While an item refers to a report and the item is `in-batch`, when a session delivers the item, the backlog service shall keep an entry on the report.
shall [x4: service the backlog service (constant)]
  while [x1: item, x2: report]
    refer#6(subject: x1, to: x2)
    status(x1) = `in-batch`
  when [x3: session]
    request(e1, backlog.deliver, subject: x3, object: x1)
  response [x5: entry]
    on(x5, x2)
    keep(e2, subject: x4, object: x5)
```

## r93
From: b1095 r93.

```reading
While an item refers to a report and the status of the item is one of `idea`, `shaped`, `ready` or `needs-input`, when the person withdraws the item with a reason, the backlog service shall keep an entry on the report that holds the reason.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: report]
    refer#6(subject: x1, to: x2)
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `needs-input`
  when [x4: reason]
    request(e1, backlog.withdraw, subject: x3, object: x1)
    param(e1, reason, x4)
  response [x6: entry]
    on(x6, x2)
    in(x4, x6)
    keep(e2, subject: x5, object: x6)
```

## r94
From: b1095 r94.

```reading
While an item is `in-batch` and the item refers to a report and one item that the report refers to is not `delivered` or `withdrawn`, when a session delivers the item, the backlog service shall set the status of the report to `closed`.
shall [x5: service the backlog service (constant)]
  while [x1: item, x2: report]
    status(x1) = `in-batch`
    refer#6(subject: x1, to: x2)
    count exactly 1 [x3: item]
      refer#7(subject: x2, to: x3)
      scope
        not
          status(x3) = `delivered`
        not
          status(x3) = `withdrawn`
  when [x4: session]
    request(e1, backlog.deliver, subject: x4, object: x1)
  response
    initiates(e2, subject: x5, status(x2) = `closed`)
```

## r95
From: b1095 r95.

```reading
While the status of an item is one of `idea`, `shaped`, `ready` or `needs-input` and the item refers to a report and one item that the report refers to is not `delivered` or `withdrawn`, when the person withdraws the item with a reason, the backlog service shall set the status of the report to `closed`.
shall [x4: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: report]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `needs-input`
    refer#6(subject: x1, to: x2)
    count exactly 1 [x3: item]
      refer#7(subject: x2, to: x3)
      scope
        not
          status(x3) = `delivered`
        not
          status(x3) = `withdrawn`
  when [x5: reason]
    request(e1, backlog.withdraw, subject: x4, object: x1)
    param(e1, reason, x5)
  response
    initiates(e2, subject: x6, status(x2) = `closed`)
```

## r96
From: b1095 r96.

```reading
While an item is `in-batch` and the item refers to a report and at least two items that the report refers to are not `delivered` or `withdrawn`, when a session delivers the item, the backlog service shall not set the status of the report to `closed`.
shall [x5: service the backlog service (constant)]
  while [x1: item, x2: report]
    status(x1) = `in-batch`
    refer#6(subject: x1, to: x2)
    count at least 2 [x3: item]
      refer#7(subject: x2, to: x3)
      scope
        not
          status(x3) = `delivered`
        not
          status(x3) = `withdrawn`
  when [x4: session]
    request(e1, backlog.deliver, subject: x4, object: x1)
  response
    not
      initiates(e2, subject: x5, status(x2) = `closed`)
```

## r97
From: b1093 r97.

```reading
While a report is `open` and the report refers to no item, when the person lists the reports, the backlog service shall return the report.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: report]
    status(x1) = `open`
    not [x2: item]
      refer#7(subject: x1, to: x2)
  when
    request(e1, backlog.list reports, subject: x3, the reports)
  response
    return(e2, subject: x4, object: x1)
```

## r98
From: b1093 r98.

```reading
While a report is `open`, when the person answers the report with an answer, the backlog service shall keep the answer of the report and not set the status of the report to `closed`.
shall [x2: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: report]
    status(x1) = `open`
  when [x3: answer]
    request(e1, backlog.answer report, subject: x2, object: x1)
    param(e1, answer, x3)
  response [x5: answer]
    of(x5, x1)
    keep(e2, subject: x4, object: x5)
    not
      initiates(e3, subject: x4, status(x1) = `closed`)
```

## r99
From: b1093 r99.

```reading
While a report is `open`, when the person declines the report with a reason, the backlog service shall set the status of the report to `closed` and keep the reason of the report.
shall [x2: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: report]
    status(x1) = `open`
  when [x3: reason]
    request(e1, backlog.decline report, subject: x2, object: x1)
    param(e1, reason, x3)
  response [x5: reason]
    initiates(e2, subject: x4, status(x1) = `closed`)
    of(x5, x1)
    keep(e3, subject: x4, object: x5)
```

## r100
From: b1093 r100.

```reading
While a report is `open`, when the person declines the report with a reason and an original, the backlog service shall set the status of the report to `closed` and keep the report that duplicates the original.
shall [x2: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: report]
    status(x1) = `open`
  when [x3: reason, x4: original]
    request(e1, backlog.decline report, subject: x2, object: x1)
    param(e1, reason, x3)
    param(e1, original, x4)
  response
    initiates(e2, subject: x5, status(x1) = `closed`)
    duplicate(subject: x1, object: x4)
    keep(e3, subject: x5, object: x1)
```

## r101
From: b1093 r101.

```reading
When the person takes in a report, the backlog service shall keep an item that refers to the report and keep the report that refers to the item.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: report]
    request(e1, backlog.take in, subject: x1, object: x2)
  response [x4: item]
    refer#6(subject: x4, to: x2)
    keep(e2, subject: x3, object: x4)
    refer#7(subject: x2, to: x4)
    keep(e3, subject: x3, object: x2)
```

## r102
From: b1093 r102.

```reading
When the person takes in a report to an item with a shaping note, the backlog service shall keep the item that refers to the report, keep the report that refers to the item and keep the item that has the shaping note.
shall [x1: agent the person (constant), x5: service the backlog service (constant)]
  when [x2: report, x3: item, x4: shaping note]
    request(e1, backlog.take in to, subject: x1, object: x2, to: x3)
    param(e1, shaping note, x4)
  response
    refer#6(subject: x3, to: x2)
    keep(e2, subject: x5, object: x3)
    refer#7(subject: x2, to: x3)
    keep(e3, subject: x5, object: x2)
    of(x4, x3)
    keep(e4, subject: x5, object: x3)
```

## r105
From: b870 r105.

```reading
While an item does not exist, when a session displays a message that mentions the item, the backlog service shall return the message and not change the message.
shall [x4: service the backlog service (constant)]
  while [x1: item]
    not
      exists(x1)
  when [x2: session, x3: message]
    mention#2(subject: x3, object: x1)
    request(e1, backlog.display, subject: x2, object: x3)
  response
    return(e2, subject: x4, object: x3)
    not
      change(e3, subject: x4, object: x3)
```

## r106
Retires: r103. From: b1169 r106.

```reading
While an item exists and a message holds a first mention of the item, when a session displays the message, the backlog service shall return the message and one short title of the item that follows the first mention.
shall [x5: service the backlog service (constant)]
  while [x1: item, x2: message, x3: first mention]
    exists(x1)
    of(x3, x1)
    in(x3, x2)
  when [x4: session]
    request(e1, backlog.display, subject: x4, object: x2)
  response
    return(e2, subject: x5, object: x2)
    count exactly 1 [x6: short title]
      of(x6, x1)
      follow#5(subject: x6, object: x3)
      scope
        return(e3, subject: x5, object: x6)
```

## r108
From: b168 r108.

```reading
While an item is `shaped` and a term in the item violates a rule and a module holds a different term that violates the rule, if the person readies the item, then the backlog service shall refuse the request and name the term and the rule.
shall [x6: agent the person (constant), x7: service the backlog service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: term, x3: rule, x4: module, x5: term]
    status(x1) = `shaped`
    in(x2, x1)
    violate(subject: x2, object: x3)
    distinct(x5, x2)
    violate(subject: x5, object: x3)
    in(x5, x4)
  if
    request(e1, backlog.ready, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x5)
    name(e4, subject: x7, object: x3)
```

## r109
From: b398 r109.

```reading
While an item is `shaped` and the item holds a term of the shared vocabulary and the item holds a requirement that uses the term and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x3: shared vocabulary "the shared vocabulary of this bounded context" (indexical), x5: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x6: agent the person (constant), x7: service the backlog service (constant)]
  while [x1: item, x2: term, x4: requirement]
    status(x1) = `shaped`
    of(x2, x3)
    in(x2, x1)
    use(subject: x4, object: x2)
    in(x4, x1)
    meet(subject: x1, object: x5)
  when
    request(e1, backlog.ready, subject: x6, object: x1)
  response
    initiates(e2, subject: x7, status(x1) = `ready`)
```

## r114
From: b17 r114.

```reading
While a context request is not `delivered`, `refused` or `withdrawn`, when a session starts, the backlog service shall notify the session of the context request and every title of the context request.
shall [x3: service the backlog service (constant)]
  while [x1: context request]
    not
      status(x1) = `delivered`
    not
      status(x1) = `refused`
    not
      status(x1) = `withdrawn`
  when [x2: session]
    start(e1, subject: x2)
  response
    notify(e2, subject: x3, object: x2, of: x1)
    every [x4: title]
      of(x4, x1)
      scope
        notify(e3, subject: x3, object: x2, of: x4)
```

## r116
From: b17 r116.

```reading
While a context request exists and a message holds a first mention of the context request, when a session displays the message, the backlog service shall return the message and one short title of the context request that follows the first mention.
shall [x5: service the backlog service (constant)]
  while [x1: context request, x2: message, x3: first mention]
    exists(x1)
    of(x3, x1)
    in(x3, x2)
  when [x4: session]
    request(e1, backlog.display, subject: x4, object: x2)
  response
    return(e2, subject: x5, object: x2)
    count exactly 1 [x6: short title]
      of(x6, x1)
      follow#5(subject: x6, object: x3)
      scope
        return(e3, subject: x5, object: x6)
```

## r117
From: b18 r117.

```reading
While the git identity does not exist, if the person notes an idea, then the backlog service shall refuse the request and name the git identity.
shall [x1: git identity "the git identity of this repository" (indexical), x2: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  while
    not
      exists(x1)
  if [x3: idea]
    request(e1, backlog.note idea, subject: x2, object: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r118
From: b1176 r118.

```reading
When a session displays a message that holds a code block, the backlog service shall return the message and not change the code block.
shall [x4: service the backlog service (constant)]
  when [x1: session, x2: message, x3: code block]
    in(x3, x2)
    request(e1, backlog.display, subject: x1, object: x2)
  response
    return(e2, subject: x4, object: x2)
    not
      change(e3, subject: x4, object: x3)
```

## r119
From: b1176 r119.

```reading
When a session displays a message that holds a code span, the backlog service shall return the message and not change the code span.
shall [x4: service the backlog service (constant)]
  when [x1: session, x2: message, x3: code span]
    in(x3, x2)
    request(e1, backlog.display, subject: x1, object: x2)
  response
    return(e2, subject: x4, object: x2)
    not
      change(e3, subject: x4, object: x3)
```

## r120
Retires: r22. From: b1177 r120.

```reading
While the shared store is `rejecting`, when the person notes an idea, the backlog service shall keep an item whose status is `idea`, name the shared store and the rejection of the shared store and complete the request.
shall [x1: shared store "the shared store of this repository" (indexical), x2: agent the person (constant), x4: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while
    availability(x1) = `rejecting`
  when [x3: idea]
    request(e1, backlog.note idea, subject: x2, object: x3)
  response [x5: item, x6: rejection]
    status(x5) = `idea`
    keep(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    of(x6, x1)
    name(e4, subject: x4, object: x6)
    complete(e5, subject: x4, object: x7)
```

## r121
From: b1177 r121.

```reading
While the shared store is `rejecting` and the shared store holds a kept change that this repository does not hold, when the person notes an idea, the backlog service shall keep an item whose status is `idea`, name the shared store, the rejection of the shared store and `pull first` and complete the request.
shall [x1: shared store "the shared store of this repository" (indexical), x3: repository "the repository the request is made in" (indexical), x4: agent the person (constant), x6: service the backlog service (constant), x9: remedy `pull first` (constant), x10: request "the request the trigger makes" (indexical)]
  while [x2: kept change]
    availability(x1) = `rejecting`
    not
      in(x2, x3)
    in(x2, x1)
  when [x5: idea]
    request(e1, backlog.note idea, subject: x4, object: x5)
  response [x7: item, x8: rejection]
    status(x7) = `idea`
    keep(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    of(x8, x1)
    name(e4, subject: x6, object: x8)
    name(e5, subject: x6, object: x9)
    complete(e6, subject: x6, object: x10)
```

## r122
From: b1214 r122.

```reading
While a capability exists and the status of an item is one of `idea`, `shaped`, `ready`, `in-batch` or `needs-input`, when the person places the item in the capability, the backlog service shall keep the item that belongs to the capability.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: capability, x2: item]
    exists(x1)
    or
      case
        status(x2) = `idea`
      case
        status(x2) = `shaped`
      case
        status(x2) = `ready`
      case
        status(x2) = `in-batch`
      case
        status(x2) = `needs-input`
  when
    request(e1, backlog.place, subject: x3, object: x2, in: x1)
  response
    belong#2(subject: x2, to: x1)
    keep(e2, subject: x4, object: x2)
```

## r123
From: b1214 r123.

```reading
If the person places an item in a capability that does not exist, then the backlog service shall refuse the request and name the capability.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: capability]
    not
      exists(x3)
    request(e1, backlog.place, subject: x1, object: x2, in: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r124
From: b1214 r124.

```reading
While the status of an item is one of `delivered`, `refused` or `withdrawn`, if the person places the item in a capability, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: item]
    or
      case
        status(x1) = `delivered`
      case
        status(x1) = `refused`
      case
        status(x1) = `withdrawn`
  if [x3: capability]
    request(e1, backlog.place, subject: x2, object: x1, in: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r125
From: b1214 r125.

```reading
While an item belongs to a capability, when the person lists the backlog, the backlog service shall return the item and the capability that the item belongs to.
shall [x3: agent the person (constant), x4: backlog "the backlog of this bounded context" (indexical), x5: service the backlog service (constant)]
  while [x1: item, x2: capability]
    belong#2(subject: x1, to: x2)
  when
    request(e1, backlog.list, subject: x3, object: x4)
  response
    return(e2, subject: x5, object: x1)
    belong#2(subject: x1, to: x2)
    return(e3, subject: x5, object: x2)
```

## r126
From: b1214 r126.

```reading
While an item belongs to a capability, when the person shows the item, the backlog service shall return the capability that the item belongs to.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item, x2: capability]
    belong#2(subject: x1, to: x2)
  when
    request(e1, backlog.show, subject: x3, object: x1)
  response
    belong#2(subject: x1, to: x2)
    return(e2, subject: x4, object: x2)
```

## r128
From: b1097 r128.

```reading
While an item has an item id, when the person notes an idea, the backlog service shall keep another item whose item id exceeds the item id of the item.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: item id]
    of(x2, x1)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
  response [x6: item, x7: item id, x8: item id]
    distinct(x6, x1)
    of(x7, x6)
    of(x8, x1)
    exceed#7(subject: x7, object: x8)
    keep(e2, subject: x5, object: x6)
```

## r129
From: b1097 r129.

```reading
While an item has an item id that conforms to the item id form, when the person shows the item, the backlog service shall return the item.
shall [x3: artifact the item id form (constant), x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: item id]
    conforms(x2, x3)
    of(x2, x1)
  when
    request(e1, backlog.show, subject: x4, object: x1)
  response
    return(e2, subject: x5, object: x1)
```

## r130
From: b1097 r130.

```reading
While an item has an item id that conforms to the earlier item id form, when the person notes an idea, the backlog service shall keep another item whose item id conforms to the item id form and not change the item id of the item.
shall [x3: artifact the earlier item id form (constant), x4: agent the person (constant), x6: service the backlog service (constant), x9: artifact the item id form (constant)]
  while [x1: item, x2: item id]
    conforms(x2, x3)
    of(x2, x1)
  when [x5: idea]
    request(e1, backlog.note idea, subject: x4, object: x5)
  response [x7: item, x8: item id]
    distinct(x7, x1)
    of(x8, x7)
    conforms(x8, x9)
    keep(e2, subject: x6, object: x7)
    not
      change(e3, subject: x6, object: x8)
```

## r135
From: i1522 r135.

```reading
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement overrides another requirement and the requirement is in the item, when the person readies the item, the backlog service shall name the requirement and every requirement that overrides the requirement and complete the request.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: requirement, x4: requirement]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
    meet(subject: x1, object: x2)
    distinct(x4, x3)
    override(subject: x3, object: x4)
    in(x4, x1)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    name(e2, subject: x6, object: x4)
    every [x7: requirement]
      override(subject: x7, object: x4)
      scope
        name(e3, subject: x6, object: x7)
    complete(e4, subject: x6, object: x8)
```

## r136
From: i1522 r136.

```reading
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item overrides another requirement, when the person readies the item, the backlog service shall name the requirement and every requirement in the item that overrides the requirement and complete the request.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: requirement, x4: requirement]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    distinct(x4, x3)
    override(subject: x3, object: x4)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    name(e2, subject: x6, object: x4)
    every [x7: requirement]
      in(x7, x1)
      override(subject: x7, object: x4)
      scope
        name(e3, subject: x6, object: x7)
    complete(e4, subject: x6, object: x8)
```

## r137
From: i1522 r137.

```reading
While the status of an item is one of `shaped` or `ready` and a requirement covers another requirement and the requirement is in the item, if the person readies the item, then the backlog service shall refuse the request and name the requirement and every requirement that covers the requirement.
shall [x4: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x3: requirement]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
    distinct(x3, x2)
    cover#2(subject: x2, object: x3)
    in(x3, x1)
  if
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
    every [x7: requirement]
      cover#2(subject: x7, object: x3)
      scope
        name(e4, subject: x5, object: x7)
```

## r138
From: i1522 r138.

```reading
While the status of an item is one of `shaped` or `ready` and a requirement in the item covers another requirement, if the person readies the item, then the backlog service shall refuse the request and name the requirement and every requirement in the item that covers the requirement.
shall [x4: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x3: requirement]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
    in(x2, x1)
    distinct(x3, x2)
    cover#2(subject: x2, object: x3)
  if
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
    every [x7: requirement]
      in(x7, x1)
      cover#2(subject: x7, object: x3)
      scope
        name(e4, subject: x5, object: x7)
```

## r144
Retires: r79. From: i1616 r144.

```reading
While the status of an item is one of `shaped`, `ready` or `needs-input` and the item does not overflow the names limit, when a session starts, the backlog service shall notify the session of the item and every title of the item.
shall [x2: agent the names limit (constant), x4: service the backlog service (constant)]
  while [x1: item]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `needs-input`
    not
      overflow(subject: x1, object: x2)
  when [x3: session]
    start(e1, subject: x3)
  response
    notify(e2, subject: x4, object: x3, of: x1)
    every [x5: title]
      of(x5, x1)
      scope
        notify(e3, subject: x4, object: x3, of: x5)
```

## r145
Retires: r134. From: i1616 r145.

```reading
While the status of an item is one of `shaped`, `ready` or `needs-input` and the item overflows the names limit, when a session starts, the backlog service shall not notify the session of the item and notify the session of the names listing.
shall [x2: agent the names limit (constant), x4: service the backlog service (constant), x5: text the names listing (constant)]
  while [x1: item]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `needs-input`
    overflow(subject: x1, object: x2)
  when [x3: session]
    start(e1, subject: x3)
  response
    not
      notify(e2, subject: x4, object: x3, of: x1)
    notify(e3, subject: x4, object: x3, of: x5)
```

## r146
From: i1616 r146.

```reading
While the status of an item is one of `idea` or `in-batch`, when a session starts, the backlog service shall not notify the session of the item and notify the session of the names listing.
shall [x3: service the backlog service (constant), x4: text the names listing (constant)]
  while [x1: item]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `in-batch`
  when [x2: session]
    start(e1, subject: x2)
  response
    not
      notify(e2, subject: x3, object: x2, of: x1)
    notify(e3, subject: x3, object: x2, of: x4)
```

## r147
From: i1621 r147.

```reading
When the person describes an item with a plain title and a benefit, the backlog service shall keep the plain title of the item and the benefit of the item.
shall [x1: agent the person (constant), x5: service the backlog service (constant)]
  when [x2: item, x3: plain title, x4: benefit]
    request(e1, backlog.describe, subject: x1, object: x2)
    param(e1, plain title, x3)
    param(e1, benefit, x4)
  response [x6: plain title, x7: benefit]
    of(x6, x2)
    keep(e2, subject: x5, object: x6)
    of(x7, x2)
    keep(e3, subject: x5, object: x7)
```

## r148
From: i1621 r148.

```reading
If the person describes an item with a plain title that exceeds the plain title limit, then the backlog service shall refuse the request and name the plain title and the plain title limit.
shall [x1: agent the person (constant), x4: agent the plain title limit (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: plain title]
    exceed#8(subject: x3, object: x4)
    request(e1, backlog.describe, subject: x1, object: x2)
    param(e1, plain title, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
    name(e4, subject: x5, object: x4)
```

## r149
From: i1621 r149.

```reading
While an item has a plain title and the item has a benefit, when the person shows the item, the backlog service shall return the plain title of the item and the benefit of the item.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: plain title, x3: benefit]
    of(x2, x1)
    of(x3, x1)
  when
    request(e1, backlog.show, subject: x4, object: x1)
  response [x6: plain title, x7: benefit]
    of(x6, x1)
    return(e2, subject: x5, object: x6)
    of(x7, x1)
    return(e3, subject: x5, object: x7)
```

## r150
From: i1632 r150.

```reading
When the person gives the go-ahead to an item, the backlog service shall set the go-ahead of the item to `granted` and complete the request.
shall [x1: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: item]
    request(e1, backlog.give go-ahead, subject: x1, the go-ahead to: x2)
  response
    initiates(e2, subject: x3, go-ahead(x2) = `granted`)
    complete(e3, subject: x3, object: x4)
```

## r151
From: i1632 r151.

```reading
While the go-ahead of an item is `granted`, when the person withdraws the go-ahead of the item, the backlog service shall set the go-ahead of the item to `withheld` and complete the request.
shall [x2: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    go-ahead(x1) = `granted`
  when
    request(e1, backlog.withdraw go-ahead, subject: x2, the go-ahead of: x1)
  response
    initiates(e2, subject: x3, go-ahead(x1) = `withheld`)
    complete(e3, subject: x3, object: x4)
```

## r153
From: i1631 r153.

```reading
While the status of an item is not `idea`, if a session refines the item, then the backlog service shall refuse the request and name the item.
shall [x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    not
      status(x1) = `idea`
  if [x2: session]
    request(e1, backlog.refine, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r154
From: i1631 r154.

```reading
While the status of an item is `idea`, if a session refines the item without a note, then the backlog service shall refuse the request and name the note.
shall [x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical), x5: parameter note (constant)]
  while [x1: item]
    status(x1) = `idea`
  if [x2: session]
    request(e1, backlog.refine, subject: x2, object: x1)
    noparam(e1, note)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x5)
```

## r155
From: i1631 r155.

```reading
While the status of an item is one of `refined` or `shaped`, when a session sends back the item with a question, the backlog service shall set the status of the item to `idea` and keep the question on the item.
shall [x4: service the backlog service (constant)]
  while [x1: item]
    or
      case
        status(x1) = `refined`
      case
        status(x1) = `shaped`
  when [x2: session, x3: question]
    request(e1, backlog.send back, subject: x2, object: x1)
    param(e1, question, x3)
  response
    initiates(e2, subject: x4, status(x1) = `idea`)
    on(x3, x1)
    keep(e3, subject: x4, object: x3)
```

## r156
From: i1631 r156.

```reading
While the status of an item is not `refined` or `shaped`, if a session sends back the item, then the backlog service shall refuse the request and name the item.
shall [x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    not
      status(x1) = `refined`
    not
      status(x1) = `shaped`
  if [x2: session]
    request(e1, backlog.send back, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r157
Retires: r19. From: i1631 r157.

```reading
While the status of an item is one of `idea`, `refined` or `shaped`, when the person declines the item, the backlog service shall set the status of the item to `refused`.
shall [x2: agent the person (constant), x3: service the backlog service (constant)]
  while [x1: item]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `refined`
      case
        status(x1) = `shaped`
  when
    request(e1, backlog.decline, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `refused`)
```

## r158
Retires: r38. From: i1631 r158.

```reading
While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person annotates the item with a note, the backlog service shall keep the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant)]
  while [x1: item]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `refined`
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `needs-input`
  when
    request(e1, backlog.annotate, subject: x2, object: x1)
    param(e1, note, some)
  response
    keep(e2, subject: x3, object: x1)
```

## r159
Retires: r42. From: i1631 r159.

```reading
While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person withdraws the item with a reason, the backlog service shall set the status of the item to `withdrawn` and keep the item.
shall [x2: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `refined`
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `needs-input`
  when [x3: reason]
    request(e1, backlog.withdraw, subject: x2, object: x1)
    param(e1, reason, x3)
  response
    initiates(e2, subject: x4, status(x1) = `withdrawn`)
    keep(e3, subject: x4, object: x1)
```

## r160
Retires: r44. From: i1631 r160.

```reading
While a successor exists and the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person merges the item with the successor and a reason, the backlog service shall set the status of the item to `withdrawn` and keep the item.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: successor, x2: item]
    exists(x1)
    or
      case
        status(x2) = `idea`
      case
        status(x2) = `refined`
      case
        status(x2) = `shaped`
      case
        status(x2) = `ready`
      case
        status(x2) = `needs-input`
  when [x4: reason]
    request(e1, backlog.merge, subject: x3, object: x2)
    param(e1, successor, x1)
    param(e1, reason, x4)
  response
    initiates(e2, subject: x5, status(x2) = `withdrawn`)
    keep(e3, subject: x5, object: x2)
```

## r161
Retires: r48. From: i1631 r161.

```reading
While the status of an item is one of `idea`, `refined`, `shaped`, `ready`, `in-batch` or `needs-input`, when the person retitles the item with a title, the backlog service shall keep the item and the title of the item.
shall [x2: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `refined`
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `in-batch`
      case
        status(x1) = `needs-input`
  when [x3: title]
    request(e1, backlog.retitle, subject: x2, object: x1)
    param(e1, title, x3)
  response [x5: title]
    keep(e2, subject: x4, object: x1)
    of(x5, x1)
    keep(e3, subject: x4, object: x5)
```

## r162
Retires: r89. From: i1631 r162.

```reading
While an item refers to a report and the item is `refined`, when a session shapes the item, the backlog service shall keep an entry on the report.
shall [x4: service the backlog service (constant)]
  while [x1: item, x2: report]
    refer#6(subject: x1, to: x2)
    status(x1) = `refined`
  when [x3: session]
    request(e1, backlog.shape, subject: x3, object: x1)
  response [x5: entry]
    on(x5, x2)
    keep(e2, subject: x4, object: x5)
```

## r163
Retires: r14. From: i1631 r163.

```reading
While an item is `refined`, when a session shapes the item, the backlog service shall set the status of the item to `shaped`.
shall [x3: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `refined`
  when [x2: session]
    request(e1, backlog.shape, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `shaped`)
```

## r164
Retires: r15. From: i1631 r164.

```reading
While an item is not `refined`, if a session shapes the item, then the backlog service shall refuse the request and name the item.
shall [x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    not
      status(x1) = `refined`
  if [x2: session]
    request(e1, backlog.shape, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r165
From: i1631 r165.

```reading
While the status of an item is `idea`, when a session refines the item with a note, the backlog service shall set the status of the item to `refined` and keep the item.
shall [x3: service the backlog service (constant)]
  while [x1: item]
    status(x1) = `idea`
  when [x2: session]
    request(e1, backlog.refine, subject: x2, object: x1)
    param(e1, note, some)
  response
    initiates(e2, subject: x3, status(x1) = `refined`)
    keep(e3, subject: x3, object: x1)
```

## r166
From: i1657 r166.

```reading
While an item is `shaped` and the item holds an upstream entry and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: upstream entry]
    status(x1) = `shaped`
    in(x2, x1)
    not [x3: requirement]
      in(x3, x1)
    meet(subject: x1, object: x4)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    initiates(e2, subject: x6, status(x1) = `ready`)
```

## r167
Retires: r133. From: i1668 r167.

```reading
While an item is `shaped` and the cli of this bounded context is `present` and the item holds a model line that specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation and the item does not hold the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.
shall [x2: bounded context "the bounded context the request is made in" (indexical), x5: domain model "the domain model of this bounded context" (indexical), x7: agent the person (constant), x8: service the backlog service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: model line, x4: operation]
    status(x1) = `shaped`
    cli(x2) = `present`
    specify#2(subject: x3, object: x4)
    in(x3, x1)
    not
      in(x4, x5)
    not [x6: operation table]
      of(x6, x4)
      in(x6, x1)
    not
      in(x4, x1)
  if
    request(e1, backlog.ready, subject: x7, object: x1)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x4)
```

## r168
From: i1668 r168.

```reading
While an item is `shaped` and the item meets the readiness bar and the cli of this bounded context is `absent` and the item holds a model line that specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x3: bounded context "the bounded context the request is made in" (indexical), x6: domain model "the domain model of this bounded context" (indexical), x8: agent the person (constant), x9: service the backlog service (constant)]
  while [x1: item, x4: model line, x5: operation]
    status(x1) = `shaped`
    meet(subject: x1, object: x2)
    cli(x3) = `absent`
    specify#2(subject: x4, object: x5)
    in(x4, x1)
    not
      in(x5, x6)
    not [x7: operation table]
      of(x7, x5)
      in(x7, x1)
  when
    request(e1, backlog.ready, subject: x8, object: x1)
  response
    initiates(e2, subject: x9, status(x1) = `ready`)
```

## r169
From: i1685 r169.

```reading
While an item is `shaped` and the item meets the readiness bar and an intervening change touches the item, when the person readies the item, the backlog service shall set the status of the item to `ready` and keep the intervening change.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x3: intervening change]
    status(x1) = `shaped`
    meet(subject: x1, object: x2)
    touch(subject: x3, object: x1)
  when
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    initiates(e2, subject: x5, status(x1) = `ready`)
    keep(e3, subject: x5, object: x3)
```

## r170
From: i1685 r170.

```reading
While an item is `ready` and the item meets the readiness bar and an intervening change touches the item, when the person readies the item, the backlog service shall complete the request and keep the intervening change.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: intervening change]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    touch(subject: x3, object: x1)
  when
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    complete(e2, subject: x5, object: x6)
    keep(e3, subject: x5, object: x3)
```

## r171
From: i1700 r171.

```reading
While an item is `shaped` and the item holds an operation table of an operation and the domain model does not hold the operation and the item holds no model line that specifies the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.
shall [x4: domain model "the domain model of this bounded context" (indexical), x6: agent the person (constant), x7: service the backlog service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: operation table, x3: operation]
    status(x1) = `shaped`
    of(x2, x3)
    in(x2, x1)
    not
      in(x3, x4)
    not [x5: model line]
      specify#2(subject: x5, object: x3)
      in(x5, x1)
  if
    request(e1, backlog.ready, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x3)
```

## r172
From: i1700 r172.

```reading
While an item is `shaped` and the item holds an operation and the domain model does not hold the operation and the item holds no model line that specifies the operation, if the person readies the item, then the backlog service shall refuse the request and name the operation.
shall [x3: domain model "the domain model of this bounded context" (indexical), x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: operation]
    status(x1) = `shaped`
    in(x2, x1)
    not
      in(x2, x3)
    not [x4: model line]
      specify#2(subject: x4, object: x2)
      in(x4, x1)
  if
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r174
Retires: r143. From: i1687 r174.

```reading
While an epic holds an item whose status is not `delivered`, when the person lists the backlog, the backlog service shall return the item and the epic that holds the item.
shall [x3: agent the person (constant), x4: backlog "the backlog of this bounded context" (indexical), x5: service the backlog service (constant)]
  while [x1: epic, x2: item]
    not
      status(x2) = `delivered`
    in(x2, x1)
  when
    request(e1, backlog.list, subject: x3, object: x4)
  response
    return(e2, subject: x5, object: x2)
    in(x2, x1)
    return(e3, subject: x5, object: x1)
```

## r177
From: i1769 r177.

```reading
While an item is `shaped` and a requirement group has a requirement of a capability, if the person readies the item, then the backlog service shall refuse the request and name the capability.
shall [x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement group, x3: requirement, x4: capability]
    status(x1) = `shaped`
    of(x3, x4)
    of(x3, x2)
  if
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r178
Retires: r10. From: i1777 r178.

```reading
While an item is `shaped` and a requirement in the item violates a rule, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the rule.
shall [x4: agent the person (constant), x5: service the backlog service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x3: rule]
    status(x1) = `shaped`
    in(x2, x1)
    violate(subject: x2, object: x3)
  if
    request(e1, backlog.ready, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
    name(e4, subject: x5, object: x3)
```

## r179
Retires: r55. From: i1777 r179.

```reading
While an item is `shaped` and a requirement of a capability has a requirement title and the item holds another requirement of the capability that has the requirement title, if the person readies the item, then the backlog service shall refuse the request and name the requirement title.
shall [x6: agent the person (constant), x7: service the backlog service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x3: capability, x4: requirement title, x5: requirement]
    status(x1) = `shaped`
    of(x2, x3)
    of(x4, x2)
    distinct(x5, x2)
    of(x5, x3)
    of(x4, x5)
    in(x5, x1)
  if
    request(e1, backlog.ready, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
```

## r180
Retires: r74. From: i1777 r180.

```reading
While an item is `shaped` and a requirement serves a job and the item holds the requirement id of the requirement and the item holds no requirement and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x6: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x7: agent the person (constant), x8: service the backlog service (constant)]
  while [x1: item, x2: requirement, x3: job, x4: requirement id]
    status(x1) = `shaped`
    serve#4(subject: x2, object: x3)
    of(x4, x2)
    in(x4, x1)
    not [x5: requirement]
      in(x5, x1)
    meet(subject: x1, object: x6)
  when
    request(e1, backlog.ready, subject: x7, object: x1)
  response
    initiates(e2, subject: x8, status(x1) = `ready`)
```

## r181
Retires: r113. From: i1777 r181.

```reading
While a capability has a requirement, when a session displays a message that mentions the requirement, the backlog service shall return the message and the requirement title of the requirement.
shall [x5: service the backlog service (constant)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
  when [x3: session, x4: message]
    mention#5(subject: x4, object: x2)
    request(e1, backlog.display, subject: x3, object: x4)
  response [x6: requirement title]
    return(e2, subject: x5, object: x4)
    of(x6, x2)
    return(e3, subject: x5, object: x6)
```

## r182
Retires: r131. From: i1777 r182.

```reading
While an item is `shaped` and a requirement in the item joins no operation and the requirement requests an operation and the requirement has a replied operation and a graph declaration holds another requirement that requests the replied operation, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the graph declaration.
shall [x8: agent the person (constant), x9: service the backlog service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x4: operation, x5: replied operation, x6: graph declaration, x7: requirement]
    status(x1) = `shaped`
    in(x2, x1)
    not [x3: operation]
      join#3(subject: x2, object: x3)
    request(subject: x2, object: x4)
    of(x5, x2)
    distinct(x7, x2)
    request(subject: x7, object: x5)
    in(x7, x6)
  if
    request(e1, backlog.ready, subject: x8, object: x1)
  response
    refuse(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x7)
    name(e4, subject: x9, object: x6)
```

## r183
Retires: r132. From: i1777 r183.

```reading
While an item is `shaped` and a requirement in the item joins no operation and the requirement reaches an operation outcome of an operation that has a graph declaration, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the graph declaration.
shall [x7: agent the person (constant), x8: service the backlog service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x4: operation outcome, x5: operation, x6: graph declaration]
    status(x1) = `shaped`
    in(x2, x1)
    not [x3: operation]
      join#3(subject: x2, object: x3)
    of(x6, x5)
    of(x4, x5)
    reach#3(subject: x2, object: x4)
  if
    request(e1, backlog.ready, subject: x7, object: x1)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x2)
    name(e4, subject: x8, object: x6)
```

## r184
Retires: r173. From: i1777 r184.

```reading
While an item is `shaped` and a requirement in the item has no scenario and the requirement uses a construct, if the person readies the item, then the backlog service shall refuse the request and name the requirement, the construct and `v_s3`.
shall [x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical), x8: thing `v_s3` (parameter)]
  while [x1: item, x2: requirement, x4: construct]
    status(x1) = `shaped`
    in(x2, x1)
    not [x3: scenario]
      of(x3, x2)
    use(subject: x2, object: x4)
  if
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x4)
    name(e5, subject: x6, object: x8)
```

## r185
From: b1099 r185.

```reading
While an item is not `delivered` and the item holds a term and a dependency on the item exists and a prerequisite has the dependency and the prerequisite is not `delivered` and the prerequisite holds a requirement that uses the term and another item has a dependency on the prerequisite and the item is `shaped` and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x8: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x9: agent the person (constant), x10: service the backlog service (constant)]
  while [x1: item, x2: term, x3: dependency, x4: prerequisite, x5: requirement, x6: item, x7: dependency]
    not
      status(x1) = `delivered`
    in(x2, x1)
    on(x3, x1)
    exists(x3)
    of(x3, x4)
    not
      status(x4) = `delivered`
    use(subject: x5, object: x2)
    in(x5, x4)
    distinct(x6, x4)
    on(x7, x4)
    of(x7, x6)
    status(x6) = `shaped`
    meet(subject: x6, object: x8)
  when
    request(e1, backlog.ready, subject: x9, object: x6)
  response
    initiates(e2, subject: x10, status(x6) = `ready`)
```

## r186
From: b1099 r186.

```reading
While a prerequisite is not `delivered` and the prerequisite holds a core line and an item has a dependency on the prerequisite and the item is `shaped` and the item holds a port line and the port line supports the requirement id of the core line and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x7: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the person (constant), x9: service the backlog service (constant)]
  while [x1: prerequisite, x2: core line, x3: item, x4: dependency, x5: port line, x6: requirement id]
    not
      status(x1) = `delivered`
    in(x2, x1)
    on(x4, x1)
    of(x4, x3)
    status(x3) = `shaped`
    in(x5, x3)
    of(x6, x2)
    support(subject: x5, object: x6)
    meet(subject: x3, object: x7)
  when
    request(e1, backlog.ready, subject: x8, object: x3)
  response
    initiates(e2, subject: x9, status(x3) = `ready`)
```

## r187
From: b1099 r187.

```reading
While a prerequisite is not `delivered` and the prerequisite does not meet the readiness bar and an item has a dependency on the prerequisite and the status of the item is one of `shaped` or `ready`, if the person readies the item, then the backlog service shall refuse the request and name the prerequisite.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: prerequisite, x3: item, x4: dependency]
    not
      status(x1) = `delivered`
    not
      meet(subject: x1, object: x2)
    on(x4, x1)
    of(x4, x3)
    or
      case
        status(x3) = `shaped`
      case
        status(x3) = `ready`
  if
    request(e1, backlog.ready, subject: x5, object: x3)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
```

## r188
From: b1099 r188.

```reading
While a prerequisite is not `delivered` and an item has a dependency on the prerequisite and the status of the item is one of `shaped` or `ready` and the item meets the readiness bar and no requirement in the item overrides a requirement in the prerequisite and no requirement in the prerequisite overrides a requirement in the item and a requirement overrides a requirement in the prerequisite and the item does not hold the requirement, when the person readies the item, the backlog service shall not name the requirement.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x11: agent the person (constant), x12: service the backlog service (constant)]
  while [x1: prerequisite, x2: item, x3: dependency, x9: requirement, x10: requirement]
    not
      status(x1) = `delivered`
    on(x3, x1)
    of(x3, x2)
    or
      case
        status(x2) = `shaped`
      case
        status(x2) = `ready`
    meet(subject: x2, object: x4)
    not [x5: requirement, x6: requirement]
      in(x5, x2)
      in(x6, x1)
      override(subject: x5, object: x6)
    not [x7: requirement, x8: requirement]
      in(x7, x1)
      in(x8, x2)
      override(subject: x7, object: x8)
    in(x10, x1)
    override(subject: x9, object: x10)
    not
      in(x10, x2)
  when
    request(e1, backlog.ready, subject: x11, object: x2)
  response
    not
      name(e2, subject: x12, object: x10)
```

## r189
From: b1099 r189.

```reading
While a prerequisite is not `delivered` and the prerequisite holds a term and an item has a dependency on the prerequisite and the item is `shaped` and the item holds a requirement that uses the term and the item meets the readiness bar, when the person readies the item, the backlog service shall set the status of the item to `ready`.
shall [x6: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x7: agent the person (constant), x8: service the backlog service (constant)]
  while [x1: prerequisite, x2: term, x3: item, x4: dependency, x5: requirement]
    not
      status(x1) = `delivered`
    in(x2, x1)
    on(x4, x1)
    of(x4, x3)
    status(x3) = `shaped`
    use(subject: x5, object: x2)
    in(x5, x3)
    meet(subject: x3, object: x6)
  when
    request(e1, backlog.ready, subject: x7, object: x3)
  response
    initiates(e2, subject: x8, status(x3) = `ready`)
```

## r190
From: i1810 r190.

```reading
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item has a self-relation, when the person readies the item, the backlog service shall name the requirement and every self-relation of the requirement and complete the request.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: requirement, x4: self-relation]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    of(x4, x3)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    name(e2, subject: x6, object: x3)
    every [x7: self-relation]
      of(x7, x3)
      scope
        name(e3, subject: x6, object: x7)
    complete(e4, subject: x6, object: x8)
```

## r191
From: i1810 r191.

```reading
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item has a self-comparison, when the person readies the item, the backlog service shall name the requirement and every self-comparison of the requirement and complete the request.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x6: service the backlog service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: requirement, x4: self-comparison]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    of(x4, x3)
  when
    request(e1, backlog.ready, subject: x5, object: x1)
  response
    name(e2, subject: x6, object: x3)
    every [x7: self-comparison]
      of(x7, x3)
      scope
        name(e3, subject: x6, object: x7)
    complete(e4, subject: x6, object: x8)
```

## r192
From: i1821 r192.

```reading
While the status of an item is one of `idea` or `shaped` and the item holds a requirement and the item holds a list entry for the requirement, when the person splits the item with the requirement, the backlog service shall not keep the list entry in the item and keep another item that holds the list entry.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: requirement, x3: list entry]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `shaped`
    in(x2, x1)
    for(x3, x2)
    in(x3, x1)
  when
    request(e1, backlog.split, subject: x4, object: x1)
    param(e1, requirement, x2)
  response [x6: item]
    not
      in(x3, x1)
      keep(e2, subject: x5, object: x3)
    distinct(x6, x1)
    in(x3, x6)
    keep(e3, subject: x5, object: x6)
```

## r193
From: i1821 r193.

```reading
While the status of an item is one of `idea` or `shaped` and the item holds a requirement and the item holds a list entry for the requirement, when the person splits the item with another requirement in the item, the backlog service shall keep the list entry in the item and keep another item that does not hold the list entry.
shall [x4: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: requirement, x3: list entry]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `shaped`
    in(x2, x1)
    for(x3, x2)
    in(x3, x1)
  when [x5: requirement]
    distinct(x5, x2)
    in(x5, x1)
    request(e1, backlog.split, subject: x4, object: x1)
    param(e1, requirement, x5)
  response [x7: item]
    in(x3, x1)
    keep(e2, subject: x6, object: x3)
    distinct(x7, x1)
    not
      in(x3, x7)
    keep(e3, subject: x6, object: x7)
```

## r194
From: i1858 r194.

```reading
When the person links an item to a quote, the backlog service shall keep the item that refers to the quote.
shall [x1: agent the person (constant), x4: service the backlog service (constant)]
  when [x2: item, x3: quote]
    request(e1, backlog.link quote, subject: x1, object: x2, to: x3)
  response
    refer#8(subject: x2, to: x3)
    keep(e2, subject: x4, object: x2)
```

## r195
From: i1858 r195.

```reading
When the person links an item to a design-decision, the backlog service shall keep the item that refers to the design-decision.
shall [x1: agent the person (constant), x4: service the backlog service (constant)]
  when [x2: item, x3: design-decision]
    request(e1, backlog.link decision, subject: x1, object: x2, to: x3)
  response
    refer#8(subject: x2, to: x3)
    keep(e2, subject: x4, object: x2)
```

## r196
From: i1858 r196.

```reading
When the person links an item with a prerequisite, the backlog service shall not change the prerequisite.
shall [x1: agent the person (constant), x4: service the backlog service (constant)]
  when [x2: item, x3: prerequisite]
    request(e1, backlog.link, subject: x1, object: x2)
    param(e1, prerequisite, x3)
  response
    not
      change(e2, subject: x4, object: x3)
```

## r197
From: i1858 r197.

```reading
If the person links an item to a quote that does not exist, then the backlog service shall refuse the request and name the quote.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: quote]
    not
      exists(x3)
    request(e1, backlog.link quote, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r198
From: i1858 r198.

```reading
If the person links an item to a design-decision that does not exist, then the backlog service shall refuse the request and name the design-decision.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: design-decision]
    not
      exists(x3)
    request(e1, backlog.link decision, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r199
From: i1858 r199.

```reading
If the person links an item to a report that does not exist, then the backlog service shall refuse the request and name the report.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: report]
    not
      exists(x3)
    request(e1, backlog.link report, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r200
From: i1858 r200.

```reading
If the person links an item that does not exist to a quote, then the backlog service shall refuse the request and name the item.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: quote]
    not
      exists(x2)
    request(e1, backlog.link quote, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r201
From: i1858 r201.

```reading
If the person links an item that does not exist to a design-decision, then the backlog service shall refuse the request and name the item.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: design-decision]
    not
      exists(x2)
    request(e1, backlog.link decision, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r202
From: i1858 r202.

```reading
If the person links an item with a prerequisite that does not exist, then the backlog service shall refuse the request and name the prerequisite.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: prerequisite]
    not
      exists(x3)
    request(e1, backlog.link, subject: x1, object: x2)
    param(e1, prerequisite, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r203
From: i1858 r203.

```reading
While an item refers to a quote, when the person unlinks the item from the quote, the backlog service shall keep an item that does not refer to the quote.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item, x2: quote]
    refer#8(subject: x1, to: x2)
  when
    request(e1, backlog.unlink, subject: x3, object: x1, from: x2)
  response [x5: item]
    not
      refer#8(subject: x5, to: x2)
    keep(e2, subject: x4, object: x5)
```

## r204
From: i1858 r204.

```reading
While an item refers to a design-decision, when the person unlinks the item from the design-decision, the backlog service shall keep an item that does not refer to the design-decision.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item, x2: design-decision]
    refer#8(subject: x1, to: x2)
  when
    request(e1, backlog.unlink, subject: x3, object: x1, from: x2)
  response [x5: item]
    not
      refer#8(subject: x5, to: x2)
    keep(e2, subject: x4, object: x5)
```

## r206
From: i1858 r206.

```reading
While an item has a dependency on a prerequisite, when the person shows the prerequisite, the backlog service shall return every item that has a dependency on the prerequisite.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: dependency, x3: prerequisite]
    on(x2, x3)
    of(x2, x1)
  when
    request(e1, backlog.show, subject: x4, object: x3)
  response
    every [x6: item, x7: dependency]
      on(x7, x3)
      of(x7, x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r207
From: i1858 r207.

```reading
While a successor replaces an item, when the person shows the item, the backlog service shall return the successor.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: successor, x2: item]
    replace#3(subject: x1, object: x2)
  when
    request(e1, backlog.show, subject: x3, object: x2)
  response
    return(e2, subject: x4, object: x1)
```

## r208
From: i1858 r208.

```reading
While an epic holds an item, when the person shows the item, the backlog service shall return the epic that holds the item.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: epic, x2: item]
    in(x2, x1)
  when
    request(e1, backlog.show, subject: x3, object: x2)
  response
    in(x2, x1)
    return(e2, subject: x4, object: x1)
```

## r209
From: i1858 r209.

```reading
While a batch holds an item, when the person shows the item, the backlog service shall return every batch that holds the item.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: batch, x2: item]
    in(x2, x1)
  when
    request(e1, backlog.show, subject: x3, object: x2)
  response
    every [x5: batch]
      in(x2, x5)
      scope
        return(e2, subject: x4, object: x5)
```

## r210
From: i1878 r210.

```reading
While an origin names a quote, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: quote]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r211
From: i1878 r211.

```reading
While an origin names a report, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: report]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r212
From: i1878 r212.

```reading
While an origin names a review finding, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: review finding]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r213
From: i1878 r213.

```reading
While an origin names a batch, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: batch]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r214
From: i1878 r214.

```reading
While an origin names an observation, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: observation]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r216
From: i1878 r216.

```reading
While an origin names a context request, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: context request]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r217
From: i1878 r217.

```reading
While an origin names a job, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: job]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r218
From: i1878 r218.

```reading
While an origin names a slice, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: slice]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r219
From: i1878 r219.

```reading
While an origin names an item, when the person notes an idea with the origin, the backlog service shall keep an item that has the origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: origin, x2: item]
    name#3(subject: x1, object: x2)
  when [x4: idea]
    request(e1, backlog.note idea, subject: x3, object: x4)
    param(e1, origin, x1)
  response [x6: item]
    of(x1, x6)
    keep(e2, subject: x5, object: x6)
```

## r220
From: i1878 r220.

```reading
If the person notes an idea with an origin that does not exist, then the backlog service shall refuse the request and name the origin.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: idea, x3: origin]
    not
      exists(x3)
    request(e1, backlog.note idea, subject: x1, object: x2)
    param(e1, origin, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r221
From: i1878 r221.

```reading
While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person links the item to an origin, the backlog service shall keep the item that has the origin.
shall [x2: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `refined`
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `needs-input`
  when [x3: origin]
    request(e1, backlog.link origin, subject: x2, object: x1, to: x3)
  response
    of(x3, x1)
    keep(e2, subject: x4, object: x1)
```

## r222
From: i1878 r222.

```reading
While the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input` and the item has an origin, when the person links the item to another origin, the backlog service shall keep an item that has one origin.
shall [x3: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: origin]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `refined`
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
      case
        status(x1) = `needs-input`
    of(x2, x1)
  when [x4: origin]
    distinct(x4, x2)
    request(e1, backlog.link origin, subject: x3, object: x1, to: x4)
  response [x6: item]
    count exactly 1 [x7: origin]
      scope
        of(x7, x6)
    keep(e2, subject: x5, object: x6)
```

## r223
From: i1878 r223.

```reading
While the status of an item is one of `in-batch`, `delivered`, `refused` or `withdrawn`, if the person links the item to an origin, then the backlog service shall refuse the request and name the item.
shall [x2: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: item]
    or
      case
        status(x1) = `in-batch`
      case
        status(x1) = `delivered`
      case
        status(x1) = `refused`
      case
        status(x1) = `withdrawn`
  if [x3: origin]
    request(e1, backlog.link origin, subject: x2, object: x1, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r224
From: i1878 r224.

```reading
If the person links an item to an origin that does not exist, then the backlog service shall refuse the request and name the origin.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: origin]
    not
      exists(x3)
    request(e1, backlog.link origin, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r225
From: i1878 r225.

```reading
If the person links an item that does not exist to an origin, then the backlog service shall refuse the request and name the item.
shall [x1: agent the person (constant), x4: service the backlog service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: origin]
    not
      exists(x2)
    request(e1, backlog.link origin, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r226
From: i1878 r226.

```reading
While the status of an item is one of `idea` or `shaped` and the item holds a requirement, when the person splits the item with the requirement, the backlog service shall keep another item that has an origin that names the item.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item, x2: requirement]
    or
      case
        status(x1) = `idea`
      case
        status(x1) = `shaped`
    in(x2, x1)
  when
    request(e1, backlog.split, subject: x3, object: x1)
    param(e1, requirement, x2)
  response [x5: item, x6: origin]
    distinct(x5, x1)
    name#3(subject: x6, object: x1)
    of(x6, x5)
    keep(e2, subject: x4, object: x5)
```

## r227
From: i1878 r227.

```reading
When the person takes in a report, the backlog service shall keep an item that has an origin that names the report.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: report]
    request(e1, backlog.take in, subject: x1, object: x2)
  response [x4: item, x5: origin]
    name#3(subject: x5, object: x2)
    of(x5, x4)
    keep(e2, subject: x3, object: x4)
```

## r228
From: i1878 r228.

```reading
While a successor has an origin and the status of an item is one of `idea`, `refined`, `shaped`, `ready` or `needs-input`, when the person merges the item with the successor and a reason, the backlog service shall not change the origin of the successor.
shall [x4: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: successor, x2: origin, x3: item]
    of(x2, x1)
    or
      case
        status(x3) = `idea`
      case
        status(x3) = `refined`
      case
        status(x3) = `shaped`
      case
        status(x3) = `ready`
      case
        status(x3) = `needs-input`
  when [x5: reason]
    request(e1, backlog.merge, subject: x4, object: x3)
    param(e1, successor, x1)
    param(e1, reason, x5)
  response [x7: origin]
    of(x7, x1)
    not
      change(e2, subject: x6, object: x7)
```

## r229
From: i1878 r229.

```reading
While an item has an origin, when the person shows the item, the backlog service shall return the origin of the item.
shall [x3: agent the person (constant), x4: service the backlog service (constant)]
  while [x1: item, x2: origin]
    of(x2, x1)
  when
    request(e1, backlog.show, subject: x3, object: x1)
  response [x5: origin]
    of(x5, x1)
    return(e2, subject: x4, object: x5)
```

## r230
From: i1878 r230.

```reading
While an item has an origin that names another item, when the person shows the item, the backlog service shall return the origin of the item and every origin that the origin leads back to.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: origin, x3: item]
    distinct(x3, x1)
    name#3(subject: x2, object: x3)
    of(x2, x1)
  when
    request(e1, backlog.show, subject: x4, object: x3)
  response [x6: origin]
    of(x6, x3)
    return(e2, subject: x5, object: x6)
    every [x7: origin]
      lead back(subject: x6, to: x7)
      scope
        return(e3, subject: x5, object: x7)
```

## r231
From: i1878 r231.

```reading
While an item has an origin that names a review finding and the review finding cites another item, when the person shows the item, the backlog service shall return the origin of the item, the item that the review finding cites and every origin that the origin leads back to.
shall [x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: origin, x3: review finding, x4: item]
    name#3(subject: x2, object: x3)
    of(x2, x1)
    distinct(x4, x1)
    cite#2(subject: x3, object: x4)
  when
    request(e1, backlog.show, subject: x5, object: x4)
  response [x7: origin]
    of(x7, x4)
    return(e2, subject: x6, object: x7)
    cite#2(subject: x3, object: x4)
    return(e3, subject: x6, object: x4)
    every [x8: origin]
      lead back(subject: x7, to: x8)
      scope
        return(e4, subject: x6, object: x8)
```

## r232
From: i1880 r232.

```reading
While an item has an origin and the origin names a quote or the origin names a report, when the person shows the item, the backlog service shall return the item whose provenance is `human`.
shall [x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: origin]
    of(x2, x1)
    or
      case [x3: quote]
        name#3(subject: x2, object: x3)
      case [x4: report]
        name#3(subject: x2, object: x4)
  when
    request(e1, backlog.show, subject: x5, object: x1)
  response
    provenance(x1) = `human`
    return(e2, subject: x6, object: x1)
```

## r233
From: i1880 r233.

```reading
While an item has an origin and the origin names a review finding or the origin names a batch or the origin names an observation, when the person shows the item, the backlog service shall return the item whose provenance is `self`.
shall [x6: agent the person (constant), x7: service the backlog service (constant)]
  while [x1: item, x2: origin]
    of(x2, x1)
    or
      case [x3: review finding]
        name#3(subject: x2, object: x3)
      case
        or
          case [x4: batch]
            name#3(subject: x2, object: x4)
          case [x5: observation]
            name#3(subject: x2, object: x5)
  when
    request(e1, backlog.show, subject: x6, object: x1)
  response
    provenance(x1) = `self`
    return(e2, subject: x7, object: x1)
```

## r234
From: i1880 r234.

```reading
While an item has an origin and the origin names a context request, when the person shows the item, the backlog service shall return the item whose provenance is `other-bounded-context`.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: item, x2: origin, x3: context request]
    of(x2, x1)
    name#3(subject: x2, object: x3)
  when
    request(e1, backlog.show, subject: x4, object: x1)
  response
    provenance(x1) = `other-bounded-context`
    return(e2, subject: x5, object: x1)
```

## r235
From: i1880 r235.

```reading
While an item has an origin and the origin names a job or the origin names a slice, when the person shows the item, the backlog service shall return the item whose provenance is `product`.
shall [x5: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: item, x2: origin]
    of(x2, x1)
    or
      case [x3: job]
        name#3(subject: x2, object: x3)
      case [x4: slice]
        name#3(subject: x2, object: x4)
  when
    request(e1, backlog.show, subject: x5, object: x1)
  response
    provenance(x1) = `product`
    return(e2, subject: x6, object: x1)
```

## r236
From: i1880 r236.

```reading
While the provenance of a source item is `human` and an item has an origin that names the source item, when the person shows the item, the backlog service shall return the item whose provenance is `human`.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: source item, x2: item, x3: origin]
    provenance(x1) = `human`
    name#3(subject: x3, object: x1)
    of(x3, x2)
  when
    request(e1, backlog.show, subject: x4, object: x2)
  response
    provenance(x2) = `human`
    return(e2, subject: x5, object: x2)
```

## r237
From: i1880 r237.

```reading
While the provenance of a source item is `self` and an item has an origin that names the source item, when the person shows the item, the backlog service shall return the item whose provenance is `self`.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: source item, x2: item, x3: origin]
    provenance(x1) = `self`
    name#3(subject: x3, object: x1)
    of(x3, x2)
  when
    request(e1, backlog.show, subject: x4, object: x2)
  response
    provenance(x2) = `self`
    return(e2, subject: x5, object: x2)
```

## r238
From: i1880 r238.

```reading
While the provenance of a source item is `other-bounded-context` and an item has an origin that names the source item, when the person shows the item, the backlog service shall return the item whose provenance is `other-bounded-context`.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: source item, x2: item, x3: origin]
    provenance(x1) = `other-bounded-context`
    name#3(subject: x3, object: x1)
    of(x3, x2)
  when
    request(e1, backlog.show, subject: x4, object: x2)
  response
    provenance(x2) = `other-bounded-context`
    return(e2, subject: x5, object: x2)
```

## r239
From: i1880 r239.

```reading
While the provenance of a source item is `product` and an item has an origin that names the source item, when the person shows the item, the backlog service shall return the item whose provenance is `product`.
shall [x4: agent the person (constant), x5: service the backlog service (constant)]
  while [x1: source item, x2: item, x3: origin]
    provenance(x1) = `product`
    name#3(subject: x3, object: x1)
    of(x3, x2)
  when
    request(e1, backlog.show, subject: x4, object: x2)
  response
    provenance(x2) = `product`
    return(e2, subject: x5, object: x2)
```

## r240
From: i1880 r240.

```reading
When a session notes an idea with the provenance `self`, the backlog service shall keep an item whose provenance is `self`.
shall [x3: service the backlog service (constant)]
  when [x1: session, x2: idea]
    request(e1, backlog.note idea, subject: x1, object: x2)
    param(e1, provenance, `self`)
  response [x4: item]
    provenance(x4) = `self`
    keep(e2, subject: x3, object: x4)
```

## r241
From: i1880 r241.

```reading
When the person notes an idea without an origin and a provenance, the backlog service shall keep an item whose provenance is `not-known`.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: idea]
    request(e1, backlog.note idea, subject: x1, object: x2)
    noparam(e1, origin)
    noparam(e1, provenance)
  response [x4: item]
    provenance(x4) = `not-known`
    keep(e2, subject: x3, object: x4)
```

## r242
From: i1880 r242.

```reading
If the person notes an idea with the provenance `product`, then the backlog service shall refuse the request and name the provenance.
shall [x1: agent the person (constant), x3: service the backlog service (constant), x4: request "the request the trigger makes" (indexical), x5: parameter provenance (constant)]
  if [x2: idea]
    request(e1, backlog.note idea, subject: x1, object: x2)
    param(e1, provenance, `product`)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x5)
```

## r243
Retires: r111. From: i1880 r243.

```reading
While every item is `shaped` and the provenance of an item is one of `other-bounded-context` or `product` and the item has no value or the item has no urgency or the item has no size, when the person lists the backlog, the backlog service shall return the item that every item whose provenance is not `other-bounded-context` and whose provenance is not `product` follows.
shall [x3: agent the person (constant), x4: backlog "the backlog of this bounded context" (indexical), x5: service the backlog service (constant)]
  while [x2: item]
    every [x1: item]
      scope
        status(x1) = `shaped`
    or
      case
        provenance(x2) = `other-bounded-context`
      case
        provenance(x2) = `product`
    or
      case
        value(x2) = none
      case
        or
          case
            urgency(x2) = none
          case
            size(x2) = none
  when
    request(e1, backlog.list, subject: x3, object: x4)
  response
    every [x6: item]
      not
        provenance(x6) = `other-bounded-context`
      not
        provenance(x6) = `product`
      scope
        follow#6(subject: x6, object: x2)
    return(e2, subject: x5, object: x2)
```

## r244
Retires: r110. From: i1880 r244.

```reading
While the provenance of an item is one of `other-bounded-context` or `product` and the item has no urgency, when the person rates the item with the value `high-value` and the size `small`, the backlog service shall set the urgency of the item to `high-urgency` and keep the item.
shall [x2: agent the person (constant), x3: service the backlog service (constant)]
  while [x1: item]
    or
      case
        provenance(x1) = `other-bounded-context`
      case
        provenance(x1) = `product`
    urgency(x1) = none
  when
    request(e1, backlog.rate, subject: x2, object: x1)
    param(e1, value, `high-value`)
    param(e1, size, `small`)
  response
    initiates(e2, subject: x3, urgency(x1) = `high-urgency`)
    keep(e3, subject: x3, object: x1)
```

## r245
Retires: r205. From: i1880 r245.

```reading
When the person shows an item, the backlog service shall return the title of the item, the provenance of the item, every quote that the item refers to, every design-decision that the item refers to, every report that the item refers to, every context request that the item refers to and every dependency of the item.
shall [x1: agent the person (constant), x3: service the backlog service (constant)]
  when [x2: item]
    request(e1, backlog.show, subject: x1, object: x2)
  response [x4: title, x5: provenance]
    of(x4, x2)
    return(e2, subject: x3, object: x4)
    provenance(x2) = x5
    return(e3, subject: x3, object: x5)
    every [x6: quote]
      refer#8(subject: x2, to: x6)
      scope
        return(e4, subject: x3, object: x6)
    every [x7: design-decision]
      refer#8(subject: x2, to: x7)
      scope
        return(e5, subject: x3, object: x7)
    every [x8: report]
      refer#6(subject: x2, to: x8)
      scope
        return(e6, subject: x3, object: x8)
    every [x9: context request]
      refer#8(subject: x2, to: x9)
      scope
        return(e7, subject: x3, object: x9)
    every [x10: dependency]
      of(x10, x2)
      scope
        return(e8, subject: x3, object: x10)
```

## r246
From: i1359 r246.

```reading
While the status of an item is one of `shaped` or `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and no graph declaration holds the requirement and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a scratch copy of the item, if the person readies the item, then the backlog service shall refuse the request and name the requirement and the scenario.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x9: agent the person (constant), x10: service the backlog service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x1: item, x3: requirement, x6: scenario, x7: requirement id, x8: scratch copy]
    or
      case
        status(x1) = `shaped`
      case
        status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    not [x4: requirement id]
      retire(subject: x3, object: x4)
    not [x5: graph declaration]
      in(x3, x5)
    of(x6, x1)
    of(x7, x3)
    refer(subject: x6, to: x7)
    of(x8, x1)
    succeed(subject: x6, in: x8)
  if
    request(e1, backlog.ready, subject: x9, object: x1)
  response
    refuse(e2, subject: x10, object: x11)
    name(e3, subject: x10, object: x3)
    name(e4, subject: x10, object: x6)
```

## r247
From: i1893 r247.

```reading
While a concurrent change touches an item and the item has an item id, when the person notes an idea, the backlog service shall keep the concurrent change and keep another item that has a different item id.
shall [x4: agent the person (constant), x6: service the backlog service (constant)]
  while [x1: concurrent change, x2: item, x3: item id]
    touch(subject: x1, object: x2)
    of(x3, x2)
  when [x5: idea]
    request(e1, backlog.note idea, subject: x4, object: x5)
  response [x7: item, x8: item id]
    keep(e2, subject: x6, object: x1)
    distinct(x7, x2)
    distinct(x8, x3)
    of(x8, x7)
    keep(e3, subject: x6, object: x7)
```

## r248
From: i1895 r248.

```reading
While a context folder has a context name and the context folder holds a batch and the batch holds an item and a batch mention mentions the batch and the batch mention has the context name, when a session displays a message that holds the batch mention, the backlog service shall return the message and the item id of the item, not return a title of the item and return the number of items that the batch holds.
shall [x8: service the backlog service (constant)]
  while [x1: context folder, x2: context name, x3: batch, x4: item, x5: batch mention]
    of(x2, x1)
    in(x3, x1)
    in(x4, x3)
    mention#6(subject: x5, object: x3)
    of(x2, x5)
  when [x6: session, x7: message]
    in(x5, x7)
    request(e1, backlog.display, subject: x6, object: x7)
  response [x9: item id, x11: number]
    return(e2, subject: x8, object: x7)
    of(x9, x4)
    return(e3, subject: x8, object: x9)
    not [x10: title]
      of(x10, x4)
      return(e4, subject: x8, object: x10)
    number x11 of [x12: item]
      in(x12, x3)
    return(e5, subject: x8, object: x11)
```

## r249
Retires: r107. From: i1895 r249.

```reading
While a session works in a context folder and the context folder holds a batch and the batch holds an item and a batch mention mentions the batch and the batch mention has no context name, when the session displays a message that holds the batch mention, the backlog service shall return the message and the item id of the item, not return a title of the item and return the number of items that the batch holds.
shall [x8: service the backlog service (constant)]
  while [x1: session, x2: context folder, x3: batch, x4: item, x5: batch mention]
    work(subject: x1, in: x2)
    in(x3, x2)
    in(x4, x3)
    mention#6(subject: x5, object: x3)
    not [x6: context name]
      of(x6, x5)
  when [x7: message]
    in(x5, x7)
    request(e1, backlog.display, subject: x1, object: x7)
  response [x9: item id, x11: number]
    return(e2, subject: x8, object: x7)
    of(x9, x4)
    return(e3, subject: x8, object: x9)
    not [x10: title]
      of(x10, x4)
      return(e4, subject: x8, object: x10)
    number x11 of [x12: item]
      in(x12, x3)
    return(e5, subject: x8, object: x11)
```

## r251
From: i1895 r251.

```reading
While a session works in a shop folder and a record context records the shop folder and the shop folder holds a shop file that holds a context folder and the context folder holds a batch and the batch holds an item and a batch mention mentions the batch and the batch mention has no context name, when the session displays a message that holds the batch mention, the backlog service shall return the message and not change the message.
shall [x11: service the backlog service (constant)]
  while [x1: session, x2: shop folder, x3: record context, x4: shop file, x5: context folder, x6: batch, x7: item, x8: batch mention]
    work(subject: x1, in: x2)
    record(subject: x3, object: x2)
    in(x5, x4)
    in(x4, x2)
    in(x6, x5)
    in(x7, x6)
    mention#6(subject: x8, object: x6)
    not [x9: context name]
      of(x9, x8)
  when [x10: message]
    in(x8, x10)
    request(e1, backlog.display, subject: x1, object: x10)
  response
    return(e2, subject: x11, object: x10)
    not
      change(e3, subject: x11, object: x10)
```

## r252
From: i1895 r252.

```reading
While a session works in a context folder and the context folder holds a batch and the batch holds an item and a batch mention mentions the batch and another context folder that holds no batch has a context name and the batch mention has the context name, when the session displays a message that holds the batch mention, the backlog service shall return the message and not change the message.
shall [x10: service the backlog service (constant)]
  while [x1: session, x2: context folder, x3: batch, x4: item, x5: batch mention, x6: context folder, x8: context name]
    work(subject: x1, in: x2)
    in(x3, x2)
    in(x4, x3)
    mention#6(subject: x5, object: x3)
    distinct(x6, x2)
    not [x7: batch]
      in(x7, x6)
    of(x8, x6)
    of(x8, x5)
  when [x9: message]
    in(x5, x9)
    request(e1, backlog.display, subject: x1, object: x9)
  response
    return(e2, subject: x10, object: x9)
    not
      change(e3, subject: x10, object: x9)
```

## r253
Retires: r176. From: i1898 r253.

```reading
While an item is `shaped` and the specification of the item holds a violation of a rule and the cause of the violation is not `unbound graph node` or `node binding of a retired operation`, if the person readies the item, then the backlog service shall refuse the request and name the rule and the violation detail of the violation.
shall [x5: agent the person (constant), x6: service the backlog service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: specification, x3: violation, x4: rule]
    status(x1) = `shaped`
    of(x2, x1)
    of(x3, x4)
    in(x3, x2)
    not
      cause(x3) = `unbound graph node`
    not
      cause(x3) = `node binding of a retired operation`
  if
    request(e1, backlog.ready, subject: x5, object: x1)
  response [x8: violation detail]
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
    of(x8, x3)
    name(e4, subject: x6, object: x8)
```

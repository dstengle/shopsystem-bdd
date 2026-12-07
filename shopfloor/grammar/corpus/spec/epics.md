# epics: every live line with its intended reading

## r1
From: b1208 r1.

```reading
When the person opens an epic with a title and a goal and a quote, the epics service shall keep the epic that has the title, keep the epic that has the goal, keep the epic that has the quote and keep the epic whose status is `draft`.
shall [x1: agent the person (constant), x6: service the epics service (constant)]
  when [x2: epic, x3: title, x4: goal, x5: quote]
    request(e1, epics.open, subject: x1, object: x2)
    param(e1, title, x3)
    param(e1, goal, x4)
    param(e1, quote, x5)
  response
    of(x3, x2)
    keep(e2, subject: x6, object: x2)
    of(x4, x2)
    keep(e3, subject: x6, object: x2)
    of(x5, x2)
    keep(e4, subject: x6, object: x2)
    status(x2) = `draft`
    keep(e5, subject: x6, object: x2)
```

## r2
From: b1208 r2.

```reading
If the person opens an epic without a title, then the epics service shall refuse the request and name the title.
shall [x1: agent the person (constant), x3: service the epics service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x2: epic]
    request(e1, epics.open, subject: x1, object: x2)
    noparam(e1, title)
  response [x5: title]
    refuse(e2, subject: x3, object: x4)
    of(x5, x2)
    name(e3, subject: x3, object: x5)
```

## r3
From: b1208 r3.

```reading
If the person opens an epic without a goal, then the epics service shall refuse the request and name the goal.
shall [x1: agent the person (constant), x3: service the epics service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x2: epic]
    request(e1, epics.open, subject: x1, object: x2)
    noparam(e1, goal)
  response [x5: goal]
    refuse(e2, subject: x3, object: x4)
    of(x5, x2)
    name(e3, subject: x3, object: x5)
```

## r4
From: b1208 r4.

```reading
While an epic is `draft`, when the person starts the epic, the epics service shall set the status of the epic to `started` and keep the epic.
shall [x2: agent the person (constant), x3: service the epics service (constant)]
  while [x1: epic]
    status(x1) = `draft`
  when
    request(e1, epics.start, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `started`)
    keep(e3, subject: x3, object: x1)
```

## r5
From: b1208 r5.

```reading
While an epic is not `draft`, if the person starts the epic, then the epics service shall refuse the request and name the epic.
shall [x2: agent the person (constant), x3: service the epics service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: epic]
    not
      status(x1) = `draft`
  if
    request(e1, epics.start, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r6
From: b1208 r6.

```reading
While an epic is not `closed` and an item is in no epic, when the person joins the item to the epic, the epics service shall keep the epic that holds the item.
shall [x4: agent the person (constant), x5: service the epics service (constant)]
  while [x1: epic, x2: item]
    not
      status(x1) = `closed`
    not [x3: epic]
      in(x2, x3)
  when
    request(e1, epics.join, subject: x4, object: x2, to: x1)
  response
    in(x2, x1)
    keep(e2, subject: x5, object: x1)
```

## r7
From: b1208 r7.

```reading
If the person joins an item to an epic that does not exist, then the epics service shall refuse the request and name the epic.
shall [x1: agent the person (constant), x4: service the epics service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: item, x3: epic]
    not
      exists(x3)
    request(e1, epics.join, subject: x1, object: x2, to: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r8
From: b1208 r8.

```reading
While an epic is `closed`, if the person joins an item to the epic, then the epics service shall refuse the request and name the epic.
shall [x2: agent the person (constant), x4: service the epics service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: epic]
    status(x1) = `closed`
  if [x3: item]
    request(e1, epics.join, subject: x2, object: x3, to: x1)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r9
From: b1208 r9.

```reading
While an epic holds an item, if the person joins the item to another epic, then the epics service shall refuse the request and name the epic.
shall [x3: agent the person (constant), x5: service the epics service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: epic, x2: item]
    in(x2, x1)
  if [x4: epic]
    distinct(x4, x1)
    request(e1, epics.join, subject: x3, object: x2, to: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x4)
```

## r10
From: b1208 r10.

```reading
While an epic holds an item, when the person removes the item from the epic, the epics service shall keep an epic that does not hold the item.
shall [x3: agent the person (constant), x4: service the epics service (constant)]
  while [x1: epic, x2: item]
    in(x2, x1)
  when
    request(e1, epics.remove, subject: x3, object: x2, from: x1)
  response [x5: epic]
    not
      in(x2, x5)
    keep(e2, subject: x4, object: x5)
```

## r11
From: b1208 r11.

```reading
While an epic exists and an item that the epic does not hold exists, if the person removes the item from the epic, then the epics service shall refuse the request and name the item.
shall [x3: agent the person (constant), x4: service the epics service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: epic, x2: item]
    exists(x1)
    not
      in(x2, x1)
    exists(x2)
  if
    request(e1, epics.remove, subject: x3, object: x2, from: x1)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r12
From: b1208 r12.

```reading
While an epic is not `closed`, when the person closes the epic, the epics service shall set the status of the epic to `closed` and keep the epic.
shall [x2: agent the person (constant), x3: service the epics service (constant)]
  while [x1: epic]
    not
      status(x1) = `closed`
  when
    request(e1, epics.close, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `closed`)
    keep(e3, subject: x3, object: x1)
```

## r13
From: b1208 r13.

```reading
While an epic is `closed`, if the person closes the epic, then the epics service shall refuse the request and name the epic.
shall [x2: agent the person (constant), x3: service the epics service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: epic]
    status(x1) = `closed`
  if
    request(e1, epics.close, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r14
From: b1208 r14.

```reading
When the person shows an epic, the epics service shall return the epic, the title of the epic, the goal of the epic, every quote of the epic, every item in the epic and the status of every item in the epic.
shall [x1: agent the person (constant), x3: service the epics service (constant)]
  when [x2: epic]
    request(e1, epics.show, subject: x1, object: x2)
  response [x4: title, x5: goal]
    return(e2, subject: x3, object: x2)
    of(x4, x2)
    return(e3, subject: x3, object: x4)
    of(x5, x2)
    return(e4, subject: x3, object: x5)
    every [x6: quote]
      of(x6, x2)
      scope
        return(e5, subject: x3, object: x6)
    every [x7: item]
      in(x7, x2)
      scope
        return(e6, subject: x3, object: x7)
    every [x8: item]
      in(x8, x2)
      scope [x9: status]
        status(x8) = x9
        return(e7, subject: x3, object: x9)
```

## r15
From: b1208 r15.

```reading
While an epic holds a prerequisite and an item that has a dependency on the prerequisite, when the person shows the epic, the epics service shall return the prerequisite that precedes the item.
shall [x5: agent the person (constant), x6: service the epics service (constant)]
  while [x1: epic, x2: prerequisite, x3: item, x4: dependency]
    in(x2, x1)
    on(x4, x2)
    of(x4, x3)
    in(x3, x1)
  when
    request(e1, epics.show, subject: x5, object: x1)
  response
    precede#2(subject: x2, object: x3)
    return(e2, subject: x6, object: x2)
```

## r16
From: b1208 r16.

```reading
If the person shows an epic that does not exist, then the epics service shall refuse the request and name the epic.
shall [x1: agent the person (constant), x3: service the epics service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x2: epic]
    not
      exists(x2)
    request(e1, epics.show, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

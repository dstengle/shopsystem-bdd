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
    precede#3(subject: x2, object: x3)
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

## r17
From: b1209 r17.

```reading
While the status of an epic is not `closed`, when the person ranks the epic with the rank `2`, the epics service shall keep the epic.
shall [x2: agent the person (constant), x3: rank `2` (parameter), x4: service the epics service (constant)]
  while [x1: epic]
    not
      status(x1) = `closed`
  when
    request(e1, epics.rank, subject: x2, object: x1)
    param(e1, rank, x3)
  response
    keep(e2, subject: x4, object: x1)
```

## r18
From: b1209 r18.

```reading
While an epic is `closed`, if the person ranks the epic, then the epics service shall refuse the request and name the epic.
shall [x2: agent the person (constant), x3: service the epics service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: epic]
    status(x1) = `closed`
  if
    request(e1, epics.rank, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r19
From: b1209 r19.

```reading
If the person ranks an epic that does not exist, then the epics service shall refuse the request and name the epic.
shall [x1: agent the person (constant), x3: service the epics service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x2: epic]
    not
      exists(x2)
    request(e1, epics.rank, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r20
From: b1209 r20.

```reading
While an epic is not `closed`, when the person shows the roadmap, the epics service shall return the epic, the title of the epic, the status of the epic, every item in the epic and the status of every item in the epic.
shall [x2: agent the person (constant), x3: service the epics service (constant)]
  while [x1: epic]
    not
      status(x1) = `closed`
  when
    request(e1, epics.show roadmap, subject: x2, the roadmap)
  response [x4: title, x5: status]
    return(e2, subject: x3, object: x1)
    of(x4, x1)
    return(e3, subject: x3, object: x4)
    status(x1) = x5
    return(e4, subject: x3, object: x5)
    every [x6: item]
      in(x6, x1)
      scope
        return(e5, subject: x3, object: x6)
    every [x7: item]
      in(x7, x1)
      scope [x8: status]
        status(x7) = x8
        return(e6, subject: x3, object: x8)
```

## r21
From: b1213 r21.

```reading
While a release note exists and an epic holds no item in the release note, when the person drafts the release note, the epics service shall not return the epic.
shall [x4: agent the person (constant), x5: service the epics service (constant)]
  while [x1: release note, x2: epic]
    exists(x1)
    not [x3: item]
      in(x3, x1)
      in(x3, x2)
  when
    request(e1, epics.draft, subject: x4, object: x1)
  response
    not
      return(e2, subject: x5, object: x2)
```

## r22
From: b1209 r22.

```reading
When the person shows the roadmap, the epics service shall return every epic whose status is not `closed`, ordered by rank, in ascending order.
shall [x1: agent the person (constant), x2: service the epics service (constant)]
  when
    request(e1, epics.show roadmap, subject: x1, the roadmap)
  response
    every [x3: epic]
      not
        status(x3) = `closed`
      scope
        return(e2, subject: x2, object: x3)
        ordered(x3, rank, ascending)
```

## r24
From: b1209 r24.

```reading
While an epic is not `closed` and the epic holds a prerequisite and an item that has a dependency on the prerequisite, when the person shows the roadmap, the epics service shall return the prerequisite that precedes the item.
shall [x5: agent the person (constant), x6: service the epics service (constant)]
  while [x1: epic, x2: prerequisite, x3: item, x4: dependency]
    not
      status(x1) = `closed`
    in(x2, x1)
    on(x4, x2)
    of(x4, x3)
    in(x3, x1)
  when
    request(e1, epics.show roadmap, subject: x5, the roadmap)
  response
    precede#3(subject: x2, object: x3)
    return(e2, subject: x6, object: x2)
```

## r25
From: b1209 r25.

```reading
While an epic whose status is not `closed` holds an item whose value is `high-value` that has no dependency and an item whose value is `low-value`, when the person shows the roadmap, the epics service shall return the item whose value is `low-value` that the item whose value is `high-value` precedes.
shall [x5: agent the person (constant), x6: service the epics service (constant)]
  while [x1: epic, x2: item, x4: item]
    not
      status(x1) = `closed`
    value(x2) = `high-value`
    not [x3: dependency]
      of(x3, x2)
    in(x2, x1)
    value(x4) = `low-value`
    in(x4, x1)
  when
    request(e1, epics.show roadmap, subject: x5, the roadmap)
  response
    value(x4) = `low-value`
    value(x2) = `high-value`
    precede#3(subject: x2, object: x4)
    return(e2, subject: x6, object: x4)
```

## r26
From: b1209 r26.

```reading
While an epic whose status is not `closed` holds an item and an item is in no epic, when the person shows the roadmap, the epics service shall return the item that the item in the epic precedes.
shall [x5: agent the person (constant), x6: service the epics service (constant)]
  while [x1: epic, x2: item, x3: item]
    not
      status(x1) = `closed`
    in(x2, x1)
    not [x4: epic]
      in(x3, x4)
  when
    request(e1, epics.show roadmap, subject: x5, the roadmap)
  response
    in(x2, x1)
    precede#3(subject: x2, object: x3)
    return(e2, subject: x6, object: x3)
```

## r27
From: b1213 r27.

```reading
While an epic holds an item in a release note, when the person drafts the release note, the epics service shall return the epic and the item.
shall [x4: agent the person (constant), x5: service the epics service (constant)]
  while [x1: epic, x2: item, x3: release note]
    in(x2, x3)
    in(x2, x1)
  when
    request(e1, epics.draft, subject: x4, object: x3)
  response
    return(e2, subject: x5, object: x1)
    return(e3, subject: x5, object: x2)
```

## r28
From: b1213 r28.

```reading
While an epic is `closed` and the epic holds an item in a release note, when the person drafts the release note, the epics service shall return the epic and the status of the epic.
shall [x4: agent the person (constant), x5: service the epics service (constant)]
  while [x1: epic, x2: item, x3: release note]
    status(x1) = `closed`
    in(x2, x3)
    in(x2, x1)
  when
    request(e1, epics.draft, subject: x4, object: x3)
  response [x6: status]
    return(e2, subject: x5, object: x1)
    status(x1) = x6
    return(e3, subject: x5, object: x6)
```

## r29
From: b1213 r29.

```reading
While an item in a release note is in no epic, when the person drafts the release note, the epics service shall return the item.
shall [x4: agent the person (constant), x5: service the epics service (constant)]
  while [x1: item, x2: release note]
    in(x1, x2)
    not [x3: epic]
      in(x1, x3)
  when
    request(e1, epics.draft, subject: x4, object: x2)
  response
    return(e2, subject: x5, object: x1)
```

## r30
From: b1213 r30.

```reading
While an epic holds an item in a release note and another item in the release note is in no epic, when the person drafts the release note, the epics service shall return the epic that precedes the item.
shall [x6: agent the person (constant), x7: service the epics service (constant)]
  while [x1: epic, x2: item, x3: release note, x4: item]
    in(x2, x3)
    in(x2, x1)
    distinct(x4, x2)
    in(x4, x3)
    not [x5: epic]
      in(x4, x5)
  when
    request(e1, epics.draft, subject: x6, object: x3)
  response
    precede#4(subject: x1, object: x4)
    return(e2, subject: x7, object: x1)
```

## r32
From: b1210 r32.

```reading
While an epic holds an item, when a session notes a follow-up from the item, the epics service shall keep the epic that holds the follow-up.
shall [x5: service the epics service (constant)]
  while [x1: epic, x2: item]
    in(x2, x1)
  when [x3: session, x4: follow-up]
    request(e1, epics.note follow-up, subject: x3, object: x4, from: x4)
  response
    in(x4, x1)
    keep(e2, subject: x5, object: x1)
```

## r33
From: b1210 r33.

```reading
While an item is in no epic whose status is `started`, when a session shows the flow, the epics service shall not return the item.
shall [x4: service the epics service (constant)]
  while [x1: item]
    not [x2: epic]
      status(x2) = `started`
      in(x1, x2)
  when [x3: session]
    request(e1, epics.show flow, subject: x3, the flow)
  response
    not
      return(e2, subject: x4, object: x1)
```

## r35
From: b1210 r35.

```reading
While an epic whose status is `started` holds an item whose status is `shaped`, when a session shows the flow, the epics service shall return the item and a flow step whose instruction is `ready item`.
shall [x4: service the epics service (constant)]
  while [x1: epic, x2: item]
    status(x1) = `started`
    status(x2) = `shaped`
    in(x2, x1)
  when [x3: session]
    request(e1, epics.show flow, subject: x3, the flow)
  response [x5: flow step]
    return(e2, subject: x4, object: x2)
    instruction(x5) = `ready item`
    return(e3, subject: x4, object: x5)
```

## r36
From: b1210 r36.

```reading
While an epic whose status is `started` holds an item whose status is `ready`, when a session shows the flow, the epics service shall return the item and a flow step whose instruction is `batch item`.
shall [x4: service the epics service (constant)]
  while [x1: epic, x2: item]
    status(x1) = `started`
    status(x2) = `ready`
    in(x2, x1)
  when [x3: session]
    request(e1, epics.show flow, subject: x3, the flow)
  response [x5: flow step]
    return(e2, subject: x4, object: x2)
    instruction(x5) = `batch item`
    return(e3, subject: x4, object: x5)
```

## r37
From: b1215 r37.

```reading
While a prerequisite whose status is `idea` is in no epic and an item whose status is `idea` that is in no epic has a dependency on the prerequisite, when a session shows the clusters, the epics service shall return the item in a cluster that holds the prerequisite.
shall [x7: service the epics service (constant)]
  while [x1: prerequisite, x3: item, x5: dependency]
    status(x1) = `idea`
    not [x2: epic]
      in(x1, x2)
    status(x3) = `idea`
    not [x4: epic]
      in(x3, x4)
    on(x5, x1)
    of(x5, x3)
  when [x6: session]
    request(e1, epics.show clusters, subject: x6, the clusters)
  response [x8: cluster]
    in(x1, x8)
    in(x3, x8)
    return(e2, subject: x7, object: x3)
```

## r38
From: b1215 r38.

```reading
While an item whose status is `idea` is in no epic, when a session shows the clusters, the epics service shall return the item in a cluster.
shall [x4: service the epics service (constant)]
  while [x1: item]
    status(x1) = `idea`
    not [x2: epic]
      in(x1, x2)
  when [x3: session]
    request(e1, epics.show clusters, subject: x3, the clusters)
  response [x5: cluster]
    in(x1, x5)
    return(e2, subject: x4, object: x1)
```

## r39
From: b1215 r39.

```reading
While an epic holds an item, when a session shows the clusters, the epics service shall not return the item.
shall [x4: service the epics service (constant)]
  while [x1: epic, x2: item]
    in(x2, x1)
  when [x3: session]
    request(e1, epics.show clusters, subject: x3, the clusters)
  response
    not
      return(e2, subject: x4, object: x2)
```

## r40
From: b1215 r40.

```reading
While the status of an item is not `idea`, when a session shows the clusters, the epics service shall not return the item.
shall [x3: service the epics service (constant)]
  while [x1: item]
    not
      status(x1) = `idea`
  when [x2: session]
    request(e1, epics.show clusters, subject: x2, the clusters)
  response
    not
      return(e2, subject: x3, object: x1)
```

## r41
From: b1215 r41.

```reading
While an item whose status is `idea` that is in no epic belongs to a capability, when a session shows the clusters, the epics service shall return the item and the capability that the item belongs to.
shall [x5: service the epics service (constant)]
  while [x1: item, x3: capability]
    status(x1) = `idea`
    not [x2: epic]
      in(x1, x2)
    belong#2(subject: x1, to: x3)
  when [x4: session]
    request(e1, epics.show clusters, subject: x4, the clusters)
  response
    return(e2, subject: x5, object: x1)
    belong#2(subject: x1, to: x3)
    return(e3, subject: x5, object: x3)
```

## r42
From: i1632 r42.

```reading
While an item moves forward a product feature, when a session notes a follow-up from the item, the epics service shall keep the follow-up that moves forward the product feature.
shall [x5: service the epics service (constant)]
  while [x1: item, x2: product feature]
    move forward(subject: x1, object: x2)
  when [x3: session, x4: follow-up]
    request(e1, epics.note follow-up, subject: x3, object: x4, from: x4)
  response
    move forward(subject: x4, object: x2)
    keep(e2, subject: x5, object: x4)
```

## r43
From: i1631 r43.

```reading
While an epic whose status is `started` holds an item whose status is `refined`, when a session shows the flow, the epics service shall return the item and a flow step whose instruction is `shape item`.
shall [x4: service the epics service (constant)]
  while [x1: epic, x2: item]
    status(x1) = `started`
    status(x2) = `refined`
    in(x2, x1)
  when [x3: session]
    request(e1, epics.show flow, subject: x3, the flow)
  response [x5: flow step]
    return(e2, subject: x4, object: x2)
    instruction(x5) = `shape item`
    return(e3, subject: x4, object: x5)
```

## r44
From: i1631 r44.

```reading
While an epic whose status is `started` holds an item whose status is `idea` and a question on the item exists, when a session shows the flow, the epics service shall return the item, the question on the item and a flow step whose instruction is `ask the person`.
shall [x5: service the epics service (constant)]
  while [x1: epic, x2: item, x3: question]
    status(x1) = `started`
    status(x2) = `idea`
    in(x2, x1)
    on(x3, x2)
    exists(x3)
  when [x4: session]
    request(e1, epics.show flow, subject: x4, the flow)
  response [x6: flow step]
    return(e2, subject: x5, object: x2)
    on(x3, x2)
    return(e3, subject: x5, object: x3)
    instruction(x6) = `ask the person`
    return(e4, subject: x5, object: x6)
```

## r45
From: i1631 r45.

```reading
While an epic whose status is `started` holds an item whose status is `idea` and a question on the item exists and the epic holds an item whose status is `refined`, when a session shows the flow, the epics service shall return the item whose status is `refined` that the item whose status is `idea` precedes.
shall [x6: service the epics service (constant)]
  while [x1: epic, x2: item, x3: question, x4: item]
    status(x1) = `started`
    status(x2) = `idea`
    in(x2, x1)
    on(x3, x2)
    exists(x3)
    status(x4) = `refined`
    in(x4, x1)
  when [x5: session]
    request(e1, epics.show flow, subject: x5, the flow)
  response
    status(x4) = `refined`
    status(x2) = `idea`
    precede#3(subject: x2, object: x4)
    return(e2, subject: x6, object: x4)
```

## r46
Retires: r34. From: i1631 r46.

```reading
While an epic whose status is `started` holds an item whose status is `idea` and no question on the item exists, when a session shows the flow, the epics service shall return the item and a flow step whose instruction is `refine item`.
shall [x5: service the epics service (constant)]
  while [x1: epic, x2: item]
    status(x1) = `started`
    status(x2) = `idea`
    in(x2, x1)
    not [x3: question]
      on(x3, x2)
      exists(x3)
  when [x4: session]
    request(e1, epics.show flow, subject: x4, the flow)
  response [x6: flow step]
    return(e2, subject: x5, object: x2)
    instruction(x6) = `refine item`
    return(e3, subject: x5, object: x6)
```

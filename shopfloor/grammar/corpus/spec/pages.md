# pages: every live line with its intended reading

## r1
From: i1536 r1.

```reading
When the person opens an artifact name that identifies a text, the pages service shall change nothing and return a page that holds the text, the artifact name, the artifact kind of the text and the artifact title of the text.
shall [x1: agent the person (constant), x4: service the pages service (constant)]
  when [x2: artifact name, x3: text]
    identify#2(subject: x2, object: x3)
    request(e1, pages.open, subject: x1, object: x2)
  response [x6: page, x7: artifact kind, x8: artifact title]
    not [x5: thing]
      change(e2, subject: x4, object: x5)
    in(x3, x6)
    return(e3, subject: x4, object: x6)
    return(e4, subject: x4, object: x2)
    of(x7, x3)
    return(e5, subject: x4, object: x7)
    of(x8, x3)
    return(e6, subject: x4, object: x8)
```

## r2
From: i1536 r2.

```reading
While a text has an artifact status, when the person opens an artifact name that identifies the text, the pages service shall return a page that holds the artifact status.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: text, x2: artifact status]
    of(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: page]
    in(x2, x6)
    return(e2, subject: x5, object: x6)
```

## r3
From: i1536 r3.

```reading
While a capability has a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the capability.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x2)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: link]
    for(x6, x1)
    return(e2, subject: x5, object: x6)
```

## r4
From: i1536 r4.

```reading
While an artifact mention identifies a text and another text holds the artifact mention, when the person opens an artifact name that identifies the text, the pages service shall return a link for the artifact mention.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: artifact mention, x2: text, x3: text]
    identify#3(subject: x1, object: x2)
    distinct(x3, x2)
    in(x1, x3)
  when [x5: artifact name]
    identify#2(subject: x5, object: x3)
    request(e1, pages.open, subject: x4, object: x5)
  response [x7: link]
    for(x7, x1)
    return(e2, subject: x6, object: x7)
```

## r5
From: i1536 r5.

```reading
While an artifact mention identifies no text and a text holds the artifact mention, when the person opens an artifact name that identifies the text, the pages service shall not return a link for the artifact mention.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: artifact mention, x3: text]
    not [x2: text]
      identify#3(subject: x1, object: x2)
    in(x1, x3)
  when [x5: artifact name]
    identify#2(subject: x5, object: x3)
    request(e1, pages.open, subject: x4, object: x5)
  response
    not [x7: link]
      for(x7, x1)
      return(e2, subject: x6, object: x7)
```

## r7
From: i1539 r7.

```reading
While a text holds an artifact mention that stands for an artifact name and the artifact name does not identify the text, when the person opens the artifact name, the pages service shall return a link back for the text.
shall [x4: agent the person (constant), x5: service the pages service (constant)]
  while [x1: text, x2: artifact mention, x3: artifact name]
    stand#2(subject: x2, for: x3)
    in(x2, x1)
    not
      identify#2(subject: x3, object: x1)
  when
    request(e1, pages.open, subject: x4, object: x3)
  response [x6: link back]
    for(x6, x1)
    return(e2, subject: x5, object: x6)
```

## r8
From: i1539 r8.

```reading
While an item holds a requirement, when the person opens an artifact name that identifies the item, the pages service shall return a link for the requirement.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: item, x2: requirement]
    in(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: link]
    for(x6, x2)
    return(e2, subject: x5, object: x6)
```

## r9
From: i1539 r9.

```reading
While an item holds a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link back for the item.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: item, x2: requirement]
    in(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x2)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: link back]
    for(x6, x1)
    return(e2, subject: x5, object: x6)
```

## r10
From: i1538 r10.

```reading
While a Python file holds a passage and a kept change that writes the passage cites an item, when the person opens an artifact name that identifies the Python file, the pages service shall return a link for the item that marks the passage.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: Python file, x2: passage, x3: kept change, x4: item]
    in(x2, x1)
    write(subject: x3, object: x2)
    cite(subject: x3, object: x4)
  when [x6: artifact name]
    identify#2(subject: x6, object: x1)
    request(e1, pages.open, subject: x5, object: x6)
  response [x8: link]
    for(x8, x4)
    mark(subject: x8, object: x2)
    return(e2, subject: x7, object: x8)
```

## r11
From: i1538 r11.

```reading
While a Python file holds a passage and no kept change that cites an item writes the passage, when the person opens an artifact name that identifies the Python file, the pages service shall not return a link that marks the passage.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: Python file, x2: passage]
    in(x2, x1)
    not [x3: kept change, x4: item]
      cite(subject: x3, object: x4)
      write(subject: x3, object: x2)
  when [x6: artifact name]
    identify#2(subject: x6, object: x1)
    request(e1, pages.open, subject: x5, object: x6)
  response
    not [x8: link]
      mark(subject: x8, object: x2)
      return(e2, subject: x7, object: x8)
```

## r12
From: i1538 r12.

```reading
While a kept change that touches a Python file cites an item, when the person opens an artifact name that identifies the item, the pages service shall return a link for the Python file.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: kept change, x2: Python file, x3: item]
    touch(subject: x1, object: x2)
    cite(subject: x1, object: x3)
  when [x5: artifact name]
    identify#2(subject: x5, object: x3)
    request(e1, pages.open, subject: x4, object: x5)
  response [x7: link]
    for(x7, x2)
    return(e2, subject: x6, object: x7)
```

## r13
From: i1556 r13.

```reading
While a capability has a requirement, when the person opens an artifact name that identifies the capability, the pages service shall return a link for the requirement.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: link]
    for(x6, x2)
    return(e2, subject: x5, object: x6)
```

## r14
From: i1556 r14.

```reading
While a capability has a requirement and the requirement is `unbuilt`, when the person opens an artifact name that identifies the capability, the pages service shall return a page that has an unbuilt mark for the requirement.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
    progress(x2) = `unbuilt`
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: page, x7: unbuilt mark]
    for(x7, x2)
    of(x7, x6)
    return(e2, subject: x5, object: x6)
```

## r15
From: i1556 r15.

```reading
While a capability has a requirement and the requirement is `built`, when the person opens an artifact name that identifies the capability, the pages service shall not return an unbuilt mark for the requirement.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
    progress(x2) = `built`
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response
    not [x6: unbuilt mark]
      for(x6, x2)
      return(e2, subject: x5, object: x6)
```

## r16
From: i1556 r16.

```reading
When the person opens an artifact name that identifies a capability, the pages service shall return the number of requirements of the capability and the number of requirements of the capability whose progress is `built`.
shall [x1: agent the person (constant), x4: service the pages service (constant)]
  when [x2: artifact name, x3: capability]
    identify#2(subject: x2, object: x3)
    request(e1, pages.open, subject: x1, object: x2)
  response [x5: number, x7: number]
    number x5 of [x6: requirement]
      of(x6, x3)
    return(e2, subject: x4, object: x5)
    number x7 of [x8: requirement]
      of(x8, x3)
      progress(x8) = `built`
    return(e3, subject: x4, object: x7)
```

## r17
From: i1556 r17.

```reading
While a capability has a requirement group and the requirement group serves a job and the job has a job statement, when the person opens an artifact name that identifies the capability, the pages service shall return a page that holds the job statement.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: capability, x2: requirement group, x3: job, x4: job statement]
    of(x2, x1)
    serve(subject: x2, object: x3)
    of(x4, x3)
  when [x6: artifact name]
    identify#2(subject: x6, object: x1)
    request(e1, pages.open, subject: x5, object: x6)
  response [x8: page]
    in(x4, x8)
    return(e2, subject: x7, object: x8)
```

## r18
From: i1555 r18.

```reading
While an epic is `started`, when the person opens the front page, the pages service shall return a link for the epic.
shall [x2: agent the person (constant), x3: front page "the front page of the shop the request is made in" (indexical), x4: service the pages service (constant)]
  while [x1: epic]
    status(x1) = `started`
  when
    request(e1, pages.open front page, subject: x2, object: x3)
  response [x5: link]
    for(x5, x1)
    return(e2, subject: x4, object: x5)
```

## r19
From: i1555 r19.

```reading
While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when the person opens the front page, the pages service shall return a link for the batch.
shall [x2: agent the person (constant), x3: front page "the front page of the shop the request is made in" (indexical), x4: service the pages service (constant)]
  while [x1: batch]
    not
      status(x1) = `merged`
    not
      status(x1) = `abandoned`
  when
    request(e1, pages.open front page, subject: x2, object: x3)
  response [x5: link]
    for(x5, x1)
    return(e2, subject: x4, object: x5)
```

## r20
From: i1555 r20.

```reading
While an item is `ready`, when the person opens the front page, the pages service shall return a link for the item.
shall [x2: agent the person (constant), x3: front page "the front page of the shop the request is made in" (indexical), x4: service the pages service (constant)]
  while [x1: item]
    status(x1) = `ready`
  when
    request(e1, pages.open front page, subject: x2, object: x3)
  response [x5: link]
    for(x5, x1)
    return(e2, subject: x4, object: x5)
```

## r21
From: i1555 r21.

```reading
While the shop has a product, when the person opens the front page, the pages service shall return a page that holds the product, the purpose of the product and every product actor in the product.
shall [x1: shop "the shop the request is made in" (indexical), x3: agent the person (constant), x4: front page "the front page of the shop the request is made in" (indexical), x5: service the pages service (constant)]
  while [x2: product]
    of(x2, x1)
  when
    request(e1, pages.open front page, subject: x3, object: x4)
  response [x6: page, x7: purpose]
    in(x2, x6)
    return(e2, subject: x5, object: x6)
    of(x7, x2)
    return(e3, subject: x5, object: x7)
    every [x8: product actor]
      in(x8, x2)
      scope
        return(e4, subject: x5, object: x8)
```

## r22
From: i1555 r22.

```reading
While a job is in the product of the shop, when the person opens the front page, the pages service shall return a page that holds the job statement of the job.
shall [x2: shop "the shop the request is made in" (indexical), x4: agent the person (constant), x5: front page "the front page of the shop the request is made in" (indexical), x6: service the pages service (constant)]
  while [x1: job, x3: product]
    of(x3, x2)
    in(x1, x3)
  when
    request(e1, pages.open front page, subject: x4, object: x5)
  response [x7: page, x8: job statement]
    of(x8, x1)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r23
From: i1555 r23.

```reading
While a job is in the product of the shop and a requirement group of a capability serves the job, when the person opens the front page, the pages service shall return a link for the capability that marks the job statement of the job.
shall [x2: shop "the shop the request is made in" (indexical), x6: agent the person (constant), x7: front page "the front page of the shop the request is made in" (indexical), x8: service the pages service (constant)]
  while [x1: job, x3: product, x4: requirement group, x5: capability]
    of(x3, x2)
    in(x1, x3)
    of(x4, x5)
    serve(subject: x4, object: x1)
  when
    request(e1, pages.open front page, subject: x6, object: x7)
  response [x9: link, x10: job statement]
    for(x9, x5)
    of(x10, x1)
    mark(subject: x9, object: x10)
    return(e2, subject: x8, object: x9)
```

## r25
From: i1555 r25.

```reading
While the shop has no product and the status of a capability is `live`, when the person opens the front page, the pages service shall return a link for the capability.
shall [x1: shop "the shop the request is made in" (indexical), x4: agent the person (constant), x5: front page "the front page of the shop the request is made in" (indexical), x6: service the pages service (constant)]
  while [x3: capability]
    not [x2: product]
      of(x2, x1)
    status(x3) = `live`
  when
    request(e1, pages.open front page, subject: x4, object: x5)
  response [x7: link]
    for(x7, x3)
    return(e2, subject: x6, object: x7)
```

## r26
From: i1557 r26.

```reading
While a scenario refers to the requirement id of a requirement and a test module has a binding and the binding binds the scenario, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the scenario and a link for the test module.
shall [x6: agent the person (constant), x8: service the pages service (constant)]
  while [x1: scenario, x2: requirement, x3: requirement id, x4: test module, x5: binding]
    of(x3, x2)
    refer(subject: x1, to: x3)
    of(x5, x4)
    bind(subject: x5, object: x1)
  when [x7: artifact name]
    identify#2(subject: x7, object: x2)
    request(e1, pages.open, subject: x6, object: x7)
  response [x9: page, x10: link]
    in(x1, x9)
    return(e2, subject: x8, object: x9)
    for(x10, x4)
    return(e3, subject: x8, object: x10)
```

## r27
From: i1557 r27.

```reading
While an item holds a requirement and a batch holds the item and the batch is `merged`, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the item and a link for the batch.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: item, x2: requirement, x3: batch]
    in(x2, x1)
    in(x1, x3)
    status(x3) = `merged`
  when [x5: artifact name]
    identify#2(subject: x5, object: x2)
    request(e1, pages.open, subject: x4, object: x5)
  response [x7: link, x8: link]
    for(x7, x1)
    return(e2, subject: x6, object: x7)
    for(x8, x3)
    return(e3, subject: x6, object: x8)
```

## r28
From: i1557 r28.

```reading
While an item holds a requirement and a kept change that touches a Python file cites the item, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the requirement and a link for the Python file.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: item, x2: requirement, x3: kept change, x4: Python file]
    in(x2, x1)
    touch(subject: x3, object: x4)
    cite(subject: x3, object: x1)
  when [x6: artifact name]
    identify#2(subject: x6, object: x2)
    request(e1, pages.open, subject: x5, object: x6)
  response [x8: page, x9: link]
    in(x2, x8)
    return(e2, subject: x7, object: x8)
    for(x9, x4)
    return(e3, subject: x7, object: x9)
```

## r29
From: i1557 r29.

```reading
While a requirement retires a requirement id, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the requirement id.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: requirement, x2: requirement id]
    retire(subject: x1, object: x2)
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: link]
    for(x6, x2)
    return(e2, subject: x5, object: x6)
```

## r30
From: i1557 r30.

```reading
While a requirement retires a requirement id, when the person opens an artifact name that stands for the requirement id, the pages service shall return a link for the requirement.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: requirement, x2: requirement id]
    retire(subject: x1, object: x2)
  when [x4: artifact name]
    stand#3(subject: x4, for: x2)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: link]
    for(x6, x1)
    return(e2, subject: x5, object: x6)
```

## r31
From: i1557 r31.

```reading
While a capability withdraws the requirement id of a requirement, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the capability and a page that holds the requirement.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: capability, x2: requirement, x3: requirement id]
    of(x3, x2)
    withdraw(subject: x1, object: x3)
  when [x5: artifact name]
    identify#2(subject: x5, object: x2)
    request(e1, pages.open, subject: x4, object: x5)
  response [x7: link, x8: page]
    for(x7, x1)
    return(e2, subject: x6, object: x7)
    in(x2, x8)
    return(e3, subject: x6, object: x8)
```

## r32
From: i1558 r32.

```reading
While a search phrase matches a text, when the person searches the pages for the search phrase, the pages service shall return a search box that holds the search phrase, a search result for the text, the artifact kind of the text and the artifact title of the text.
shall [x3: agent the person (constant), x4: service the pages service (constant)]
  while [x1: search phrase, x2: text]
    match#2(subject: x1, object: x2)
  when
    request(e1, pages.search, subject: x3, the pages for: x1)
  response [x5: search box, x6: search result, x7: artifact kind, x8: artifact title]
    in(x1, x5)
    return(e2, subject: x4, object: x5)
    for(x6, x2)
    return(e3, subject: x4, object: x6)
    of(x7, x2)
    return(e4, subject: x4, object: x7)
    of(x8, x2)
    return(e5, subject: x4, object: x8)
```

## r33
From: i1558 r33.

```reading
While a search phrase matches no text, when the person searches the pages for the search phrase, the pages service shall return a search box that holds the search phrase and `no matches`.
shall [x3: agent the person (constant), x4: service the pages service (constant), x6: text `no matches` (constant)]
  while [x1: search phrase]
    not [x2: text]
      match#2(subject: x1, object: x2)
  when
    request(e1, pages.search, subject: x3, the pages for: x1)
  response [x5: search box]
    in(x1, x5)
    return(e2, subject: x4, object: x5)
    return(e3, subject: x4, object: x6)
```

## r34
Retires: r6. From: i1558 r34.

```reading
If the person opens an artifact name that identifies no text, then the pages service shall refuse the request, name the artifact name and return a search box that holds the artifact name and a link for the front page.
shall [x1: agent the person (constant), x4: service the pages service (constant), x5: request "the request the trigger makes" (indexical), x8: front page "the front page of the shop the request is made in" (indexical)]
  if [x2: artifact name]
    not [x3: text]
      identify#2(subject: x2, object: x3)
    request(e1, pages.open, subject: x1, object: x2)
  response [x6: search box, x7: link]
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
    in(x2, x6)
    return(e4, subject: x4, object: x6)
    for(x7, x8)
    return(e5, subject: x4, object: x7)
```

## r36
From: i1575 r36.

```reading
While an epic holds an item, when the person opens an artifact name that identifies the epic, the pages service shall return a link for the item, the title of the item and the status of the item.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: epic, x2: item]
    in(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: link, x7: title, x8: status]
    for(x6, x2)
    return(e2, subject: x5, object: x6)
    of(x7, x2)
    return(e3, subject: x5, object: x7)
    status(x2) = x8
    return(e4, subject: x5, object: x8)
```

## r37
From: i1575 r37.

```reading
While an epic holds an item and the item is not `delivered`, `refused` or `withdrawn` and the epic holds another item whose status is `delivered`, when the person opens an artifact name that identifies the epic, the pages service shall return the item whose status is `delivered` that the item precedes.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: epic, x2: item, x3: item]
    in(x2, x1)
    not
      status(x2) = `delivered`
    not
      status(x2) = `refused`
    not
      status(x2) = `withdrawn`
    distinct(x3, x2)
    status(x3) = `delivered`
    in(x3, x1)
  when [x5: artifact name]
    identify#2(subject: x5, object: x1)
    request(e1, pages.open, subject: x4, object: x5)
  response
    status(x3) = `delivered`
    precede#3(subject: x2, object: x3)
    return(e2, subject: x6, object: x3)
```

## r38
From: i1575 r38.

```reading
While an epic holds an item and the item is one of `refused` or `withdrawn`, when the person opens an artifact name that identifies the epic, the pages service shall return the item that every item in the epic whose status is not `withdrawn` and whose status is not `refused` precedes.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: epic, x2: item]
    in(x2, x1)
    or
      case
        status(x2) = `refused`
      case
        status(x2) = `withdrawn`
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response
    every [x6: item]
      in(x6, x1)
      not
        status(x6) = `withdrawn`
      not
        status(x6) = `refused`
      scope
        precede#3(subject: x6, object: x2)
    return(e2, subject: x5, object: x2)
```

## r39
From: i1575 r39.

```reading
When the person opens an artifact name that identifies an epic, the pages service shall return the number of items in the epic whose status is not `withdrawn` and whose status is not `refused` and the number of items in the epic whose status is `delivered`.
shall [x1: agent the person (constant), x4: service the pages service (constant)]
  when [x2: artifact name, x3: epic]
    identify#2(subject: x2, object: x3)
    request(e1, pages.open, subject: x1, object: x2)
  response [x5: number, x7: number]
    number x5 of [x6: item]
      in(x6, x3)
      not
        status(x6) = `withdrawn`
      not
        status(x6) = `refused`
    return(e2, subject: x4, object: x5)
    number x7 of [x8: item]
      in(x8, x3)
      status(x8) = `delivered`
    return(e3, subject: x4, object: x7)
```

## r41
From: i1577 r41.

```reading
While a shaping note of an item holds an old number, when the person opens an artifact name that identifies the item, the pages service shall not return a link for the old number.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: shaping note, x2: item, x3: old number]
    of(x1, x2)
    in(x3, x1)
  when [x5: artifact name]
    identify#2(subject: x5, object: x2)
    request(e1, pages.open, subject: x4, object: x5)
  response
    not [x7: link]
      for(x7, x3)
      return(e2, subject: x6, object: x7)
```

## r42
From: i1577 r42.

```reading
While a shaping note of an item holds an old number that stands for an artifact name and the artifact name identifies no requirement in the item and the item holds no artifact mention that stands for the artifact name, when the person opens the artifact name, the pages service shall not return a link back for the item.
shall [x7: agent the person (constant), x8: service the pages service (constant)]
  while [x1: shaping note, x2: item, x3: old number, x4: artifact name]
    of(x1, x2)
    stand#4(subject: x3, for: x4)
    in(x3, x1)
    not [x5: requirement]
      in(x5, x2)
      identify#2(subject: x4, object: x5)
    not [x6: artifact mention]
      stand#2(subject: x6, for: x4)
      in(x6, x2)
  when
    request(e1, pages.open, subject: x7, object: x4)
  response
    not [x9: link back]
      for(x9, x2)
      return(e2, subject: x8, object: x9)
```

## r43
Retires: r24. From: i1573 r43.

```reading
While the status of a capability is `live`, when the person opens the front page, the pages service shall return a page that holds the purpose of the capability, a link for the capability that marks the purpose, the number of requirements of the capability and the number of requirements of the capability whose progress is `unbuilt`.
shall [x2: agent the person (constant), x3: front page "the front page of the shop the request is made in" (indexical), x4: service the pages service (constant)]
  while [x1: capability]
    status(x1) = `live`
  when
    request(e1, pages.open front page, subject: x2, object: x3)
  response [x5: page, x6: purpose, x7: link, x8: number, x10: number]
    of(x6, x1)
    in(x6, x5)
    return(e2, subject: x4, object: x5)
    for(x7, x1)
    mark(subject: x7, object: x6)
    return(e3, subject: x4, object: x7)
    number x8 of [x9: requirement]
      of(x9, x1)
    return(e4, subject: x4, object: x8)
    number x10 of [x11: requirement]
      of(x11, x1)
      progress(x11) = `unbuilt`
    return(e5, subject: x4, object: x10)
```

## r45
From: i1573 r45.

```reading
While a batch is `merged` and the batch precedes at least five batches, when the person opens the front page, the pages service shall not return a link for the batch.
shall [x3: agent the person (constant), x4: front page "the front page of the shop the request is made in" (indexical), x5: service the pages service (constant)]
  while [x1: batch]
    status(x1) = `merged`
    count at least 5 [x2: batch]
      scope
        precede(subject: x1, object: x2)
  when
    request(e1, pages.open front page, subject: x3, object: x4)
  response
    not [x6: link]
      for(x6, x1)
      return(e2, subject: x5, object: x6)
```

## r46
From: i1573 r46.

```reading
While a batch is `merged` and the batch precedes fewer than five batches and the batch holds an item and the item is `delivered`, when the person opens the front page, the pages service shall return a link for the item and the title of the item.
shall [x4: agent the person (constant), x5: front page "the front page of the shop the request is made in" (indexical), x6: service the pages service (constant)]
  while [x1: batch, x3: item]
    status(x1) = `merged`
    count fewer than 5 [x2: batch]
      scope
        precede(subject: x1, object: x2)
    in(x3, x1)
    status(x3) = `delivered`
  when
    request(e1, pages.open front page, subject: x4, object: x5)
  response [x7: link, x8: title]
    for(x7, x3)
    return(e2, subject: x6, object: x7)
    of(x8, x3)
    return(e3, subject: x6, object: x8)
```

## r47
From: i1573 r47.

```reading
While the shop has no product, when the person opens the front page, the pages service shall return a page that holds `no product`.
shall [x1: shop "the shop the request is made in" (indexical), x3: agent the person (constant), x4: front page "the front page of the shop the request is made in" (indexical), x5: service the pages service (constant), x7: text `no product` (constant)]
  while
    not [x2: product]
      of(x2, x1)
  when
    request(e1, pages.open front page, subject: x3, object: x4)
  response [x6: page]
    in(x7, x6)
    return(e2, subject: x5, object: x6)
```

## r48
From: i1576 r48.

```reading
While a requirement group has a requirement and the requirement group serves a job and the job has a job statement, when the person opens an artifact name that identifies the requirement, the pages service shall return a page that holds the job statement.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: requirement group, x2: requirement, x3: job, x4: job statement]
    of(x2, x1)
    serve(subject: x1, object: x3)
    of(x4, x3)
  when [x6: artifact name]
    identify#2(subject: x6, object: x2)
    request(e1, pages.open, subject: x5, object: x6)
  response [x8: page]
    in(x4, x8)
    return(e2, subject: x7, object: x8)
```

## r49
From: i1576 r49.

```reading
While an item holds a requirement and the item cites a quote, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the quote and the artifact title of the quote.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: item, x2: requirement, x3: quote]
    in(x2, x1)
    cite#3(subject: x1, object: x3)
  when [x5: artifact name]
    identify#2(subject: x5, object: x2)
    request(e1, pages.open, subject: x4, object: x5)
  response [x7: link, x8: artifact title]
    for(x7, x3)
    return(e2, subject: x6, object: x7)
    of(x8, x3)
    return(e3, subject: x6, object: x8)
```

## r50
From: i1576 r50.

```reading
While an item holds a requirement and the item cites a design-decision, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the design-decision and the artifact title of the design-decision.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: item, x2: requirement, x3: design-decision]
    in(x2, x1)
    cite#3(subject: x1, object: x3)
  when [x5: artifact name]
    identify#2(subject: x5, object: x2)
    request(e1, pages.open, subject: x4, object: x5)
  response [x7: link, x8: artifact title]
    for(x7, x3)
    return(e2, subject: x6, object: x7)
    of(x8, x3)
    return(e3, subject: x6, object: x8)
```

## r51
From: i1576 r51.

```reading
While an item holds a requirement and a batch holds the item and the batch is `merged` and the batch has a review, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the review.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: item, x2: requirement, x3: batch, x4: review]
    in(x2, x1)
    in(x1, x3)
    status(x3) = `merged`
    of(x4, x3)
  when [x6: artifact name]
    identify#2(subject: x6, object: x2)
    request(e1, pages.open, subject: x5, object: x6)
  response [x8: link]
    for(x8, x4)
    return(e2, subject: x7, object: x8)
```

## r52
From: i1625 r52.

```reading
When the person opens an artifact name that identifies a batch, the pages service shall return the status of the batch.
shall [x1: agent the person (constant), x4: service the pages service (constant)]
  when [x2: artifact name, x3: batch]
    identify#2(subject: x2, object: x3)
    request(e1, pages.open, subject: x1, object: x2)
  response [x5: status]
    status(x3) = x5
    return(e2, subject: x4, object: x5)
```

## r53
From: i1625 r53.

```reading
While a batch holds an item, when the person opens an artifact name that identifies the batch, the pages service shall return a link for the item, the title of the item and the status of the item.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: batch, x2: item]
    in(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: link, x7: title, x8: status]
    for(x6, x2)
    return(e2, subject: x5, object: x6)
    of(x7, x2)
    return(e3, subject: x5, object: x7)
    status(x2) = x8
    return(e4, subject: x5, object: x8)
```

## r54
From: i1625 r54.

```reading
While a batch holds an item and the item moves forward a product feature, when the person opens an artifact name that identifies the batch, the pages service shall return the item and the product feature.
shall [x4: agent the person (constant), x6: service the pages service (constant)]
  while [x1: batch, x2: item, x3: product feature]
    in(x2, x1)
    move forward(subject: x2, object: x3)
  when [x5: artifact name]
    identify#2(subject: x5, object: x1)
    request(e1, pages.open, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x2)
    return(e3, subject: x6, object: x3)
```

## r55
From: i1625 r55.

```reading
While a batch holds an item and the status of the item is `needs-input`, when the person opens an artifact name that identifies the batch, the pages service shall return the item and every question on the item.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: batch, x2: item]
    in(x2, x1)
    status(x2) = `needs-input`
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response
    return(e2, subject: x5, object: x2)
    every [x6: question]
      on(x6, x2)
      scope
        return(e3, subject: x5, object: x6)
```

## r56
From: i1625 r56.

```reading
While a batch holds no item whose status is `needs-input`, when the person opens an artifact name that identifies the batch, the pages service shall return `nothing waits on the person`.
shall [x3: agent the person (constant), x5: service the pages service (constant), x6: text `nothing waits on the person` (constant)]
  while [x1: batch]
    not [x2: item]
      status(x2) = `needs-input`
      in(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response
    return(e2, subject: x5, object: x6)
```

## r57
From: i1623 r57.

```reading
While every batch is one of `merged` or `abandoned`, when the person opens the work page, the pages service shall change nothing and return a page that holds `no batch being built`.
shall [x2: agent the person (constant), x3: work page "the work page of the shop the request is made in" (indexical), x4: service the pages service (constant), x7: text `no batch being built` (constant)]
  while
    every [x1: batch]
      scope
        or
          case
            status(x1) = `merged`
          case
            status(x1) = `abandoned`
  when
    request(e1, pages.open work page, subject: x2, object: x3)
  response [x6: page]
    not [x5: thing]
      change(e2, subject: x4, object: x5)
    in(x7, x6)
    return(e3, subject: x4, object: x6)
```

## r58
From: i1623 r58.

```reading
While the status of a batch is not `merged` and the status of the batch is not `abandoned`, when the person opens the work page, the pages service shall change nothing and return a link for the batch and the status of the batch.
shall [x2: agent the person (constant), x3: work page "the work page of the shop the request is made in" (indexical), x4: service the pages service (constant)]
  while [x1: batch]
    not
      status(x1) = `merged`
    not
      status(x1) = `abandoned`
  when
    request(e1, pages.open work page, subject: x2, object: x3)
  response [x6: link, x7: status]
    not [x5: thing]
      change(e2, subject: x4, object: x5)
    for(x6, x1)
    return(e3, subject: x4, object: x6)
    status(x1) = x7
    return(e4, subject: x4, object: x7)
```

## r59
From: i1623 r59.

```reading
While the status of a batch is not `merged` and the status of the batch is not `abandoned` and the batch holds an item, when the person opens the work page, the pages service shall return a link for the item, the title of the item and the status of the item.
shall [x3: agent the person (constant), x4: work page "the work page of the shop the request is made in" (indexical), x5: service the pages service (constant)]
  while [x1: batch, x2: item]
    not
      status(x1) = `merged`
    not
      status(x1) = `abandoned`
    in(x2, x1)
  when
    request(e1, pages.open work page, subject: x3, object: x4)
  response [x6: link, x7: title, x8: status]
    for(x6, x2)
    return(e2, subject: x5, object: x6)
    of(x7, x2)
    return(e3, subject: x5, object: x7)
    status(x2) = x8
    return(e4, subject: x5, object: x8)
```

## r60
From: i1623 r60.

```reading
While the status of a batch is not `merged` and the status of the batch is not `abandoned` and the batch holds an item and the item moves forward a product feature, when the person opens the work page, the pages service shall return the product feature.
shall [x4: agent the person (constant), x5: work page "the work page of the shop the request is made in" (indexical), x6: service the pages service (constant)]
  while [x1: batch, x2: item, x3: product feature]
    not
      status(x1) = `merged`
    not
      status(x1) = `abandoned`
    in(x2, x1)
    move forward(subject: x2, object: x3)
  when
    request(e1, pages.open work page, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x3)
```

## r61
From: i1623 r61.

```reading
While a batch is `merged` and the batch precedes fewer than three batches, when the person opens the work page, the pages service shall return a link for the batch.
shall [x3: agent the person (constant), x4: work page "the work page of the shop the request is made in" (indexical), x5: service the pages service (constant)]
  while [x1: batch]
    status(x1) = `merged`
    count fewer than 3 [x2: batch]
      scope
        precede(subject: x1, object: x2)
  when
    request(e1, pages.open work page, subject: x3, object: x4)
  response [x6: link]
    for(x6, x1)
    return(e2, subject: x5, object: x6)
```

## r62
From: i1623 r62.

```reading
While a batch is `merged` and the batch precedes at least three batches, when the person opens the work page, the pages service shall not return a link for the batch.
shall [x3: agent the person (constant), x4: work page "the work page of the shop the request is made in" (indexical), x5: service the pages service (constant)]
  while [x1: batch]
    status(x1) = `merged`
    count at least 3 [x2: batch]
      scope
        precede(subject: x1, object: x2)
  when
    request(e1, pages.open work page, subject: x3, object: x4)
  response
    not [x6: link]
      for(x6, x1)
      return(e2, subject: x5, object: x6)
```

## r63
From: i1624 r63.

```reading
While an epic is `started` and the epic holds an item and the item moves forward a product feature, when the person opens the work page, the pages service shall return the epic, a link for the product feature, the number of items that move forward the product feature, the number of items that move forward the product feature whose status is `delivered` and the number of items that move forward the product feature whose status is `in-batch`.
shall [x4: agent the person (constant), x5: work page "the work page of the shop the request is made in" (indexical), x6: service the pages service (constant)]
  while [x1: epic, x2: item, x3: product feature]
    status(x1) = `started`
    in(x2, x1)
    move forward(subject: x2, object: x3)
  when
    request(e1, pages.open work page, subject: x4, object: x5)
  response [x7: link, x8: number, x10: number, x12: number]
    return(e2, subject: x6, object: x1)
    for(x7, x3)
    return(e3, subject: x6, object: x7)
    number x8 of [x9: item]
      move forward(subject: x9, object: x3)
    return(e4, subject: x6, object: x8)
    number x10 of [x11: item]
      move forward(subject: x11, object: x3)
      status(x11) = `delivered`
    return(e5, subject: x6, object: x10)
    number x12 of [x13: item]
      move forward(subject: x13, object: x3)
      status(x13) = `in-batch`
    return(e6, subject: x6, object: x12)
```

## r64
From: i1624 r64.

```reading
While an epic is `started` and the epic holds an item and the item is not `delivered`, `refused` or `withdrawn` and the item moves forward a product feature, when the person opens the work page, the pages service shall return the item, the epic that holds the item and the product feature that the item moves forward.
shall [x4: agent the person (constant), x5: work page "the work page of the shop the request is made in" (indexical), x6: service the pages service (constant)]
  while [x1: epic, x2: item, x3: product feature]
    status(x1) = `started`
    in(x2, x1)
    not
      status(x2) = `delivered`
    not
      status(x2) = `refused`
    not
      status(x2) = `withdrawn`
    move forward(subject: x2, object: x3)
  when
    request(e1, pages.open work page, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x2)
    in(x2, x1)
    return(e3, subject: x6, object: x1)
    move forward(subject: x2, object: x3)
    return(e4, subject: x6, object: x3)
```

## r65
From: i1624 r65.

```reading
While an epic is `started` and the epic holds an item and the item is not `delivered`, `refused` or `withdrawn` and the item moves forward no product feature, when the person opens the work page, the pages service shall return the item and the epic that holds the item.
shall [x4: agent the person (constant), x5: work page "the work page of the shop the request is made in" (indexical), x6: service the pages service (constant)]
  while [x1: epic, x2: item]
    status(x1) = `started`
    in(x2, x1)
    not
      status(x2) = `delivered`
    not
      status(x2) = `refused`
    not
      status(x2) = `withdrawn`
    not [x3: product feature]
      move forward(subject: x2, object: x3)
  when
    request(e1, pages.open work page, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x2)
    in(x2, x1)
    return(e3, subject: x6, object: x1)
```

## r66
From: i1626 r66.

```reading
When the person opens a product feature, the pages service shall return the product feature, the number of items that move forward the product feature and the number of items that move forward the product feature whose status is `delivered`.
shall [x1: agent the person (constant), x3: service the pages service (constant)]
  when [x2: product feature]
    request(e1, pages.open feature page, subject: x1, object: x2)
  response [x4: number, x6: number]
    return(e2, subject: x3, object: x2)
    number x4 of [x5: item]
      move forward(subject: x5, object: x2)
    return(e3, subject: x3, object: x4)
    number x6 of [x7: item]
      move forward(subject: x7, object: x2)
      status(x7) = `delivered`
    return(e4, subject: x3, object: x6)
```

## r67
From: i1626 r67.

```reading
While a product feature serves a job and the job has a job statement, when the person opens the product feature, the pages service shall return the job and the job statement of the job.
shall [x4: agent the person (constant), x5: service the pages service (constant)]
  while [x1: product feature, x2: job, x3: job statement]
    serve#3(subject: x1, object: x2)
    of(x3, x2)
  when
    request(e1, pages.open feature page, subject: x4, object: x1)
  response [x6: job statement]
    return(e2, subject: x5, object: x2)
    of(x6, x2)
    return(e3, subject: x5, object: x6)
```

## r68
From: i1626 r68.

```reading
While a product feature has a query name, when the person opens the product feature, the pages service shall return the query name.
shall [x3: agent the person (constant), x4: service the pages service (constant)]
  while [x1: product feature, x2: query name]
    of(x2, x1)
  when
    request(e1, pages.open feature page, subject: x3, object: x1)
  response
    return(e2, subject: x4, object: x2)
```

## r69
From: i1626 r69.

```reading
While an item moves forward a product feature, when the person opens the product feature, the pages service shall return a link for the item, the title of the item and the status of the item.
shall [x3: agent the person (constant), x4: service the pages service (constant)]
  while [x1: item, x2: product feature]
    move forward(subject: x1, object: x2)
  when
    request(e1, pages.open feature page, subject: x3, object: x2)
  response [x5: link, x6: title, x7: status]
    for(x5, x1)
    return(e2, subject: x4, object: x5)
    of(x6, x1)
    return(e3, subject: x4, object: x6)
    status(x1) = x7
    return(e4, subject: x4, object: x7)
```

## r70
From: i1626 r70.

```reading
If the person opens a product feature that is not in the product, then the pages service shall refuse the request and name the product feature.
shall [x1: agent the person (constant), x3: product "the product this bounded context belongs to" (indexical), x4: service the pages service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: product feature]
    not
      in(x2, x3)
    request(e1, pages.open feature page, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r71
From: i1626 r71.

```reading
While a product feature has a use case name, when the person opens the product feature, the pages service shall return the use case name.
shall [x3: agent the person (constant), x4: service the pages service (constant)]
  while [x1: product feature, x2: use case name]
    of(x2, x1)
  when
    request(e1, pages.open feature page, subject: x3, object: x1)
  response
    return(e2, subject: x4, object: x2)
```

## r72
From: i1621 r72.

```reading
While an item has a plain title and a page has a link for the item, when the person opens an artifact name, the pages service shall return a page that holds the plain title of the item.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: item, x2: plain title, x3: page, x4: link]
    of(x2, x1)
    for(x4, x1)
    of(x4, x3)
  when [x6: artifact name]
    request(e1, pages.open, subject: x5, object: x6)
  response [x8: page, x9: plain title]
    of(x9, x1)
    in(x9, x8)
    return(e2, subject: x7, object: x8)
```

## r73
From: i1621 r73.

```reading
While an item has no plain title and a page has a link for the item, when the person opens an artifact name, the pages service shall return a page that holds the title of the item.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: item, x3: page, x4: link]
    not [x2: plain title]
      of(x2, x1)
    for(x4, x1)
    of(x4, x3)
  when [x6: artifact name]
    request(e1, pages.open, subject: x5, object: x6)
  response [x8: page, x9: title]
    of(x9, x1)
    in(x9, x8)
    return(e2, subject: x7, object: x8)
```

## r74
From: i1621 r74.

```reading
While an item has a benefit, when the person opens an artifact name that identifies the item, the pages service shall return a page that holds the benefit of the item.
shall [x3: agent the person (constant), x5: service the pages service (constant)]
  while [x1: item, x2: benefit]
    of(x2, x1)
  when [x4: artifact name]
    identify#2(subject: x4, object: x1)
    request(e1, pages.open, subject: x3, object: x4)
  response [x6: page, x7: benefit]
    of(x7, x1)
    in(x7, x6)
    return(e2, subject: x5, object: x6)
```

## r75
Retires: r44. From: i1580 r75.

```reading
While a batch is `merged` and the batch precedes fewer than five batches and a kept change merges the branch of the batch, when the person opens the front page, the pages service shall return a link for the batch and the merge date of the kept change.
shall [x5: agent the person (constant), x6: front page "the front page of the shop the request is made in" (indexical), x7: service the pages service (constant)]
  while [x1: batch, x3: kept change, x4: branch]
    status(x1) = `merged`
    count fewer than 5 [x2: batch]
      scope
        precede(subject: x1, object: x2)
    of(x4, x1)
    merge#2(subject: x3, object: x4)
  when
    request(e1, pages.open front page, subject: x5, object: x6)
  response [x8: link, x9: merge date]
    for(x8, x1)
    return(e2, subject: x7, object: x8)
    of(x9, x3)
    return(e3, subject: x7, object: x9)
```

## r76
From: i1582 r76.

```reading
While an item holds a mention list and the mention list holds an artifact mention that stands for an artifact name and the artifact name does not identify the item, when the person opens the artifact name, the pages service shall return a link back for the item.
shall [x5: agent the person (constant), x6: service the pages service (constant)]
  while [x1: item, x2: mention list, x3: artifact mention, x4: artifact name]
    in(x2, x1)
    stand#2(subject: x3, for: x4)
    in(x3, x2)
    not
      identify#2(subject: x4, object: x1)
  when
    request(e1, pages.open, subject: x5, object: x4)
  response [x7: link back]
    for(x7, x1)
    return(e2, subject: x6, object: x7)
```

## r77
From: i1582 r77.

```reading
While an item holds a requirement and the item holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a quote, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the quote and the artifact title of the quote.
shall [x6: agent the person (constant), x8: service the pages service (constant)]
  while [x1: item, x2: requirement, x3: mention list, x4: artifact mention, x5: quote]
    in(x2, x1)
    in(x3, x1)
    in(x4, x3)
    identify#3(subject: x4, object: x5)
  when [x7: artifact name]
    identify#2(subject: x7, object: x2)
    request(e1, pages.open, subject: x6, object: x7)
  response [x9: link, x10: artifact title]
    for(x9, x5)
    return(e2, subject: x8, object: x9)
    of(x10, x5)
    return(e3, subject: x8, object: x10)
```

## r78
From: i1582 r78.

```reading
While an item holds a requirement and the item holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a design-decision, when the person opens an artifact name that identifies the requirement, the pages service shall return a link for the design-decision and the artifact title of the design-decision.
shall [x6: agent the person (constant), x8: service the pages service (constant)]
  while [x1: item, x2: requirement, x3: mention list, x4: artifact mention, x5: design-decision]
    in(x2, x1)
    in(x3, x1)
    in(x4, x3)
    identify#3(subject: x4, object: x5)
  when [x7: artifact name]
    identify#2(subject: x7, object: x2)
    request(e1, pages.open, subject: x6, object: x7)
  response [x9: link, x10: artifact title]
    for(x9, x5)
    return(e2, subject: x8, object: x9)
    of(x10, x5)
    return(e3, subject: x8, object: x10)
```

## r79
From: i1582 r79.

```reading
While an item holds a mention list and the mention list holds an artifact mention and the artifact mention identifies a quote, when the person opens an artifact name that identifies the item, the pages service shall return a link for the quote.
shall [x5: agent the person (constant), x7: service the pages service (constant)]
  while [x1: item, x2: mention list, x3: artifact mention, x4: quote]
    in(x2, x1)
    in(x3, x2)
    identify#3(subject: x3, object: x4)
  when [x6: artifact name]
    identify#2(subject: x6, object: x1)
    request(e1, pages.open, subject: x5, object: x6)
  response [x8: link]
    for(x8, x4)
    return(e2, subject: x7, object: x8)
```

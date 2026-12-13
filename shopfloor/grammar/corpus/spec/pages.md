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

## r6
From: i1536 r6.

```reading
If the person opens an artifact name that identifies no text, then the pages service shall refuse the request and name the artifact name.
shall [x1: agent the person (constant), x4: service the pages service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: artifact name]
    not [x3: text]
      identify#2(subject: x2, object: x3)
    request(e1, pages.open, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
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

# aggregates: every live line with its intended reading

## r1
From: i1599 r1.

```reading
When the person derives the requirements of an aggregate, the specification service shall return every derived requirement of the aggregate.
shall [x1: agent the person (constant), x3: service the specification service (constant)]
  when [x2: aggregate]
    request(e1, specification.derive, subject: x1, the requirements of: x2)
  response
    every [x4: derived requirement]
      of(x4, x2)
      scope
        return(e2, subject: x3, object: x4)
```

## r3
From: i1599 r3.

```reading
While a use case removes an element and an aggregate holds the element and the aggregate holds a different element that links to the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `dependent`.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: use case, x2: element, x3: aggregate, x4: element]
    remove(subject: x1, object: x2)
    in(x2, x3)
    distinct(x4, x2)
    link(subject: x4, to: x2)
    in(x4, x3)
  when
    request(e1, specification.derive, subject: x5, the requirements of: x3)
  response [x7: derived requirement]
    basis(x7) = `dependent`
    return(e2, subject: x6, object: x7)
```

## r5
From: i1599 r5.

```reading
While a use case adds an element and an aggregate holds the element and the element has an element form, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `form`.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: use case, x2: element, x3: aggregate, x4: element form]
    add#4(subject: x1, object: x2)
    in(x2, x3)
    of(x4, x2)
  when
    request(e1, specification.derive, subject: x5, the requirements of: x3)
  response [x7: derived requirement]
    basis(x7) = `form`
    return(e2, subject: x6, object: x7)
```

## r6
From: i1599 r6.

```reading
While a use case removes an element and an aggregate holds the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `presence`.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: use case, x2: element, x3: aggregate]
    remove(subject: x1, object: x2)
    in(x2, x3)
  when
    request(e1, specification.derive, subject: x4, the requirements of: x3)
  response [x6: derived requirement]
    basis(x6) = `presence`
    return(e2, subject: x5, object: x6)
```

## r8
From: i1599 r8.

```reading
If the person derives the requirements of an aggregate that this specification does not hold, then the specification service shall refuse the request and name the aggregate.
shall [x1: agent the person (constant), x3: specification "the specification of this bounded context" (indexical), x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: aggregate]
    not
      in(x2, x3)
    request(e1, specification.derive, subject: x1, the requirements of: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r10
From: i1600 r10.

```reading
While a use case removes an element and an aggregate holds the element and the element links to the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `dependent`.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: use case, x2: element, x3: aggregate]
    remove(subject: x1, object: x2)
    in(x2, x3)
    link(subject: x2, to: x2)
  when
    request(e1, specification.derive, subject: x4, the requirements of: x3)
  response [x6: derived requirement]
    basis(x6) = `dependent`
    return(e2, subject: x5, object: x6)
```

## r11
Retires: r2. From: i1609 r11.

```reading
While an aggregate holds every element and a use case for an operation adds an element and the element links to a different element that the operation accepts, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `reference`.
shall [x7: agent the person (constant), x8: service the specification service (constant)]
  while [x1: aggregate, x3: use case, x4: operation, x5: element, x6: element]
    every [x2: element]
      scope
        in(x2, x1)
    for(x3, x4)
    add#4(subject: x3, object: x5)
    distinct(x6, x5)
    accept(subject: x4, object: x6)
    link(subject: x5, to: x6)
  when
    request(e1, specification.derive, subject: x7, the requirements of: x1)
  response [x9: derived requirement]
    basis(x9) = `reference`
    return(e2, subject: x8, object: x9)
```

## r12
Retires: r4. From: i1609 r12.

```reading
While a use case for an operation adds an element and an aggregate holds the element and the element requires a different element that the operation accepts, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `cardinality`.
shall [x6: agent the person (constant), x7: service the specification service (constant)]
  while [x1: use case, x2: operation, x3: element, x4: aggregate, x5: element]
    for(x1, x2)
    add#4(subject: x1, object: x3)
    in(x3, x4)
    distinct(x5, x3)
    accept(subject: x2, object: x5)
    require(subject: x3, object: x5)
  when
    request(e1, specification.derive, subject: x6, the requirements of: x4)
  response [x8: derived requirement]
    basis(x8) = `cardinality`
    return(e2, subject: x7, object: x8)
```

## r13
Retires: r9. From: i1609 r13.

```reading
While a use case for an operation adds an element and an aggregate holds the element and the element links to the element and the operation accepts the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `reference`.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: use case, x2: operation, x3: element, x4: aggregate]
    for(x1, x2)
    add#4(subject: x1, object: x3)
    in(x3, x4)
    link(subject: x3, to: x3)
    accept(subject: x2, object: x3)
  when
    request(e1, specification.derive, subject: x5, the requirements of: x4)
  response [x7: derived requirement]
    basis(x7) = `reference`
    return(e2, subject: x6, object: x7)
```

## r14
From: i1884 r14.

```reading
When the person derives the requirements of a use case, the specification service shall return every derived requirement of the use case.
shall [x1: agent the person (constant), x3: service the specification service (constant)]
  when [x2: use case]
    request(e1, specification.derive use case, subject: x1, the requirements of: x2)
  response
    every [x4: derived requirement]
      of(x4, x2)
      scope
        return(e2, subject: x3, object: x4)
```

## r15
From: i1884 r15.

```reading
While a use case reads an element, when the person derives the requirements of the use case, the specification service shall return a derived requirement whose basis is `whole`.
shall [x3: agent the person (constant), x4: service the specification service (constant)]
  while [x1: use case, x2: element]
    read#14(subject: x1, object: x2)
  when
    request(e1, specification.derive use case, subject: x3, the requirements of: x1)
  response [x5: derived requirement]
    basis(x5) = `whole`
    return(e2, subject: x4, object: x5)
```

## r16
From: i1884 r16.

```reading
While a use case for an operation reads an element and the element links to a different element that the operation accepts, when the person derives the requirements of the use case, the specification service shall return a derived requirement whose basis is `part`.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: use case, x2: operation, x3: element, x4: element]
    for(x1, x2)
    read#14(subject: x1, object: x3)
    distinct(x4, x3)
    accept(subject: x2, object: x4)
    link(subject: x3, to: x4)
  when
    request(e1, specification.derive use case, subject: x5, the requirements of: x1)
  response [x7: derived requirement]
    basis(x7) = `part`
    return(e2, subject: x6, object: x7)
```

## r17
From: i1884 r17.

```reading
While a use case for an operation reads an element and the operation declares a reason, when the person derives the requirements of the use case, the specification service shall return a derived requirement whose basis is `absence`.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: use case, x2: operation, x3: element, x4: reason]
    for(x1, x2)
    read#14(subject: x1, object: x3)
    declare#7(subject: x2, object: x4)
  when
    request(e1, specification.derive use case, subject: x5, the requirements of: x1)
  response [x7: derived requirement]
    basis(x7) = `absence`
    return(e2, subject: x6, object: x7)
```

## r18
From: i1884 r18.

```reading
If the person derives the requirements of a use case that this specification does not hold, then the specification service shall refuse the request and name the use case.
shall [x1: agent the person (constant), x3: specification "the specification of this bounded context" (indexical), x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: use case]
    not
      in(x2, x3)
    request(e1, specification.derive use case, subject: x1, the requirements of: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

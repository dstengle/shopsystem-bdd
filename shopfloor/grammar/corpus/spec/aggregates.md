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

## r2
From: i1599 r2.

```reading
While a use case adds an element and an aggregate holds the element and the aggregate holds a different element that the element links to, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `reference`.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: use case, x2: element, x3: aggregate, x4: element]
    add#4(subject: x1, object: x2)
    in(x2, x3)
    distinct(x4, x2)
    link(subject: x2, to: x4)
    in(x4, x3)
  when
    request(e1, specification.derive, subject: x5, the requirements of: x3)
  response [x7: derived requirement]
    basis(x7) = `reference`
    return(e2, subject: x6, object: x7)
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

## r4
From: i1599 r4.

```reading
While a use case adds an element and an aggregate holds the element and the element requires a different element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `cardinality`.
shall [x5: agent the person (constant), x6: service the specification service (constant)]
  while [x1: use case, x2: element, x3: aggregate, x4: element]
    add#4(subject: x1, object: x2)
    in(x2, x3)
    distinct(x4, x2)
    require(subject: x2, object: x4)
  when
    request(e1, specification.derive, subject: x5, the requirements of: x3)
  response [x7: derived requirement]
    basis(x7) = `cardinality`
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

## r9
From: i1600 r9.

```reading
While a use case adds an element and an aggregate holds the element and the element links to the element, when the person derives the requirements of the aggregate, the specification service shall return a derived requirement whose basis is `reference`.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: use case, x2: element, x3: aggregate]
    add#4(subject: x1, object: x2)
    in(x2, x3)
    link(subject: x2, to: x2)
  when
    request(e1, specification.derive, subject: x4, the requirements of: x3)
  response [x6: derived requirement]
    basis(x6) = `reference`
    return(e2, subject: x5, object: x6)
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

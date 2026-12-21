# composition: every live line with its intended reading

## r1
From: i1741 r1.

```reading
When the person composes a line form, the specification service shall return a requirement that has the tree of the line form and the logical form of the requirement.
shall [x1: agent the person (constant), x3: service the specification service (constant)]
  when [x2: line form]
    request(e1, specification.compose, subject: x1, object: x2)
  response [x4: requirement, x5: tree, x6: logical form]
    of(x5, x2)
    of(x5, x4)
    return(e2, subject: x3, object: x4)
    of(x6, x4)
    return(e3, subject: x3, object: x6)
```

## r2
From: i1741 r2.

```reading
When the person composes a line form that has a condition slot, the specification service shall return a requirement that has a precondition.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: line form, x3: condition slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement, x6: precondition]
    of(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r3
From: i1741 r3.

```reading
While a form slot of a line form holds no element that the form slot accepts, if the person composes the line form, then the specification service shall refuse the request and name the form slot and every element that the form slot accepts.
shall [x4: agent the person (constant), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: form slot, x2: line form]
    of(x1, x2)
    not [x3: element]
      accept#2(subject: x1, object: x3)
      in(x3, x1)
  if
    request(e1, specification.compose, subject: x4, object: x2)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    every [x7: element]
      accept#2(subject: x1, object: x7)
      scope
        name(e4, subject: x5, object: x7)
```

## r4
From: i1743 r4.

```reading
When the person lists the form slots of a line form, the specification service shall return every form slot of the line form, the necessity of every form slot of the line form and every element that a form slot of the line form accepts.
shall [x1: agent the person (constant), x3: service the specification service (constant)]
  when [x2: line form]
    request(e1, specification.list form slots, subject: x1, the form slots of: x2)
  response
    every [x4: form slot]
      of(x4, x2)
      scope
        return(e2, subject: x3, object: x4)
    every [x5: form slot]
      of(x5, x2)
      scope [x6: necessity]
        necessity(x5) = x6
        return(e3, subject: x3, object: x6)
    every [x7: element, x8: form slot]
      of(x8, x2)
      accept#2(subject: x8, object: x7)
      scope
        return(e4, subject: x3, object: x7)
```

## r5
From: i1743 r5.

```reading
While a form slot of a line form holds an element, when the person lists the form slots of the line form, the specification service shall return every element that the element admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: form slot, x2: line form, x3: element]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response
    every [x6: element]
      admit(subject: x3, object: x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r6
From: i1745 r6.

```reading
When the person composes a line form that has a negation slot, the specification service shall return a requirement that uses `not-response`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `not-response` (parameter)]
  when [x2: line form, x3: negation slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r7
From: i1745 r7.

```reading
When the person composes a line form that has a second act slot, the specification service shall return a requirement that uses `and-response`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `and-response` (parameter)]
  when [x2: line form, x3: second act slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r8
From: i1745 r8.

```reading
When the person composes a line form that has an owner slot, the specification service shall return a requirement that uses `of-relation`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `of-relation` (parameter)]
  when [x2: line form, x3: owner slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r9
From: i1745 r9.

```reading
When the person composes a line form that has a parameter slot, the specification service shall return a requirement that uses `request-params`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `request-params` (parameter)]
  when [x2: line form, x3: parameter slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r10
From: i1745 r10.

```reading
While a requirement has the tree of a line form, when the person parses the requirement, the language service shall return the tree of the line form.
shall [x4: agent the person (constant), x5: service the language service (constant)]
  while [x1: requirement, x2: line form, x3: tree]
    of(x3, x2)
    of(x3, x1)
  when
    request(e1, language.parse, subject: x4, object: x1)
  response
    return(e2, subject: x5, object: x3)
```

## r11
From: i1745 r11.

```reading
When the person composes a line form that has a refusal slot, the specification service shall return a requirement that has a refusal.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: line form, x3: refusal slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement, x6: refusal]
    of(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r12
From: i1745 r12.

```reading
When the person composes a line form that has a setting slot, the specification service shall return a requirement that uses `set-attribute`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `set-attribute` (parameter)]
  when [x2: line form, x3: setting slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r14
From: i1749 r14.

```reading
While a setting slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return every element that the model object admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: setting slot, x2: line form, x3: model object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response
    every [x6: element]
      admit(subject: x3, object: x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r15
From: i1749 r15.

```reading
While a response slot of a line form holds a model service, when the person lists the form slots of the line form, the specification service shall return every model operation that the model service admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: response slot, x2: line form, x3: model service]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response
    every [x6: model operation]
      admit(subject: x3, object: x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r16
From: i1749 r16.

```reading
While a response slot of a line form holds a model operation, when the person lists the form slots of the line form, the specification service shall return every model object that the model operation admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: response slot, x2: line form, x3: model operation]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response
    every [x6: model object]
      admit(subject: x3, object: x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r17
From: i1751 r17.

```reading
While a response slot of a line form holds two elements, when the person composes the line form, the specification service shall return a requirement that uses `and-list`.
shall [x5: agent the person (constant), x6: service the specification service (constant), x8: thing `and-list` (parameter)]
  while [x1: response slot, x2: line form, x3: element, x4: element]
    of(x1, x2)
    in(x3, x1)
    distinct(x4, x3)
    in(x4, x1)
  when
    request(e1, specification.compose, subject: x5, object: x2)
  response [x7: requirement]
    use(subject: x7, object: x8)
    return(e2, subject: x6, object: x7)
```

## r18
From: i1751 r18.

```reading
When the person composes a line form that has two parameter slots, the specification service shall return a requirement that uses `request-params`.
shall [x1: agent the person (constant), x5: service the specification service (constant), x7: thing `request-params` (parameter)]
  when [x2: line form, x3: parameter slot, x4: parameter slot]
    of(x3, x2)
    distinct(x4, x3)
    of(x4, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x6: requirement]
    use(subject: x6, object: x7)
    return(e2, subject: x5, object: x6)
```

## r19
From: i1751 r19.

```reading
When the person composes a line form that has a missing parameter slot, the specification service shall return a requirement that uses `request-params`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `request-params` (parameter)]
  when [x2: line form, x3: missing parameter slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r20
From: i1754 r20.

```reading
When the person composes a line form that has a refusal slot and no refusal reason slot, the specification service shall return a requirement that has a refusal.
shall [x1: agent the person (constant), x5: service the specification service (constant)]
  when [x2: line form, x3: refusal slot]
    of(x3, x2)
    not [x4: refusal reason slot]
      of(x4, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x6: requirement, x7: refusal]
    of(x7, x6)
    return(e2, subject: x5, object: x6)
```

## r21
From: i1755 r21.

```reading
While a domain model holds an agent object, when the person lists the form slots of a line form, the specification service shall return a trigger slot of the line form that accepts the agent object.
shall [x3: agent the person (constant), x5: service the specification service (constant)]
  while [x1: domain model, x2: agent object]
    in(x2, x1)
  when [x4: line form]
    request(e1, specification.list form slots, subject: x3, the form slots of: x4)
  response [x6: trigger slot]
    of(x6, x4)
    accept#2(subject: x6, object: x2)
    return(e2, subject: x5, object: x6)
```

## r22
From: i1755 r22.

```reading
While a trigger slot of a line form holds an agent object, when the person composes the line form, the specification service shall return a requirement that uses `a-noun`.
shall [x4: agent the person (constant), x5: service the specification service (constant), x7: thing `a-noun` (parameter)]
  while [x1: trigger slot, x2: line form, x3: agent object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.compose, subject: x4, object: x2)
  response [x6: requirement]
    use(subject: x6, object: x7)
    return(e2, subject: x5, object: x6)
```

## r23
From: i1755 r23.

```reading
While a trigger slot of a line form holds an agent object, when the person lists the form slots of the line form, the specification service shall return every model operation that the agent object admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: trigger slot, x2: line form, x3: agent object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response
    every [x6: model operation]
      admit(subject: x3, object: x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r24
From: i1756 r24.

```reading
When the person composes a line form that has a second object slot, the specification service shall return a requirement that has a recipient.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: line form, x3: second object slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement, x6: recipient]
    of(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r25
From: i1756 r25.

```reading
While a form slot of a line form holds a model operation, when the person lists the form slots of the line form, the specification service shall return every recipient that the model operation admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: form slot, x2: line form, x3: model operation]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response
    every [x6: recipient]
      admit#2(subject: x3, object: x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r26
From: i1746 r26.

```reading
When the person composes a line form that has a second condition slot, the specification service shall return a requirement that uses `and-condition`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `and-condition` (parameter)]
  when [x2: line form, x3: second condition slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r27
From: i1746 r27.

```reading
When the person composes a line form that has a condition negation slot, the specification service shall return a requirement that uses `not-condition`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `not-condition` (parameter)]
  when [x2: line form, x3: condition negation slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r28
From: i1746 r28.

```reading
When the person composes a line form that has a condition member slot, the specification service shall return a requirement that uses `holds-relation`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `holds-relation` (parameter)]
  when [x2: line form, x3: condition member slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r29
From: i1746 r29.

```reading
When the person composes a line form that has a condition container slot, the specification service shall return a requirement that uses `is-in`.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: thing `is-in` (parameter)]
  when [x2: line form, x3: condition container slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r30
From: i1746 r30.

```reading
While a second condition slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return every element that the model object admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: second condition slot, x2: line form, x3: model object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response
    every [x6: element]
      admit(subject: x3, object: x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r31
From: i1750 r31.

```reading
When the person composes a line form that has a determiner slot, the specification service shall return a requirement that uses the construct of the determiner slot.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: line form, x3: determiner slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement, x6: construct]
    of(x6, x3)
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r32
From: i1750 r32.

```reading
When the person composes a line form that has a relative clause slot, the specification service shall return a requirement that uses the construct of the relative clause slot.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: line form, x3: relative clause slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement, x6: construct]
    of(x6, x3)
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r33
From: i1750 r33.

```reading
While a thing slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the determiner slot of the thing slot, the relative clause slot of the thing slot and every element that the model object admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: thing slot, x2: line form, x3: model object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response [x6: determiner slot, x7: relative clause slot]
    of(x6, x1)
    return(e2, subject: x5, object: x6)
    of(x7, x1)
    return(e3, subject: x5, object: x7)
    every [x8: element]
      admit(subject: x3, object: x8)
      scope
        return(e4, subject: x5, object: x8)
```

## r34
From: i1752 r34.

```reading
When the person composes a line form that has a comparison slot, the specification service shall return a requirement that uses the construct of the comparison slot.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: line form, x3: comparison slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement, x6: construct]
    of(x6, x3)
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r35
From: i1752 r35.

```reading
When the person composes a line form that has an order slot, the specification service shall return a requirement that uses the construct of the order slot.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: line form, x3: order slot]
    of(x3, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x5: requirement, x6: construct]
    of(x6, x3)
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r36
From: i1763 r36.

```reading
While a second condition slot of a line form has a condition member slot and no value slot, when the person composes the line form, the specification service shall return a requirement that uses `holds-relation`.
shall [x5: agent the person (constant), x6: service the specification service (constant), x8: thing `holds-relation` (parameter)]
  while [x1: second condition slot, x2: line form, x3: condition member slot]
    of(x1, x2)
    of(x3, x1)
    not [x4: value slot]
      of(x4, x1)
  when
    request(e1, specification.compose, subject: x5, object: x2)
  response [x7: requirement]
    use(subject: x7, object: x8)
    return(e2, subject: x6, object: x7)
```

## r37
From: i1752 r37.

```reading
While a response slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the order slot of the response slot and every element that the model object admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: response slot, x2: line form, x3: model object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response [x6: order slot]
    of(x6, x1)
    return(e2, subject: x5, object: x6)
    every [x7: element]
      admit(subject: x3, object: x7)
      scope
        return(e3, subject: x5, object: x7)
```

## r38
Retires: r13. From: i1752 r38.

```reading
While a condition slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the comparison slot of the condition slot and every element that the model object admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: condition slot, x2: line form, x3: model object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response [x6: comparison slot]
    of(x6, x1)
    return(e2, subject: x5, object: x6)
    every [x7: element]
      admit(subject: x3, object: x7)
      scope
        return(e3, subject: x5, object: x7)
```

## r39
From: i1763 r39.

```reading
While a condition container slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the determiner slot of the condition container slot.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: condition container slot, x2: line form, x3: model object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response [x6: determiner slot]
    of(x6, x1)
    return(e2, subject: x5, object: x6)
```

## r40
From: i1763 r40.

```reading
When the person composes a line form that has a condition member slot and no value slot, the specification service shall return a requirement that uses `holds-relation`.
shall [x1: agent the person (constant), x5: service the specification service (constant), x7: thing `holds-relation` (parameter)]
  when [x2: line form, x3: condition member slot]
    of(x3, x2)
    not [x4: value slot]
      of(x4, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x6: requirement]
    use(subject: x6, object: x7)
    return(e2, subject: x5, object: x6)
```

## r41
From: i1763 r41.

```reading
When the person composes a line form that has a condition container slot and no value slot, the specification service shall return a requirement that uses `is-in`.
shall [x1: agent the person (constant), x5: service the specification service (constant), x7: thing `is-in` (parameter)]
  when [x2: line form, x3: condition container slot]
    of(x3, x2)
    not [x4: value slot]
      of(x4, x2)
    request(e1, specification.compose, subject: x1, object: x2)
  response [x6: requirement]
    use(subject: x6, object: x7)
    return(e2, subject: x5, object: x6)
```

## r42
From: i1763 r42.

```reading
While a second condition slot of a line form has a condition container slot and no value slot, when the person composes the line form, the specification service shall return a requirement that uses `is-in`.
shall [x5: agent the person (constant), x6: service the specification service (constant), x8: thing `is-in` (parameter)]
  while [x1: second condition slot, x2: line form, x3: condition container slot]
    of(x1, x2)
    of(x3, x1)
    not [x4: value slot]
      of(x4, x1)
  when
    request(e1, specification.compose, subject: x5, object: x2)
  response [x7: requirement]
    use(subject: x7, object: x8)
    return(e2, subject: x6, object: x7)
```

## r43
From: i1763 r43.

```reading
While a condition container slot of a line form has a determiner slot, when the person composes the line form, the specification service shall return a requirement that uses the construct of the determiner slot.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: condition container slot, x2: line form, x3: determiner slot]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, specification.compose, subject: x4, object: x2)
  response [x6: requirement, x7: construct]
    of(x7, x3)
    use(subject: x6, object: x7)
    return(e2, subject: x5, object: x6)
```

## r44
From: i1764 r44.

```reading
While a second object slot of a line form has a determiner slot, when the person composes the line form, the specification service shall return a requirement that uses the construct of the determiner slot.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: second object slot, x2: line form, x3: determiner slot]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, specification.compose, subject: x4, object: x2)
  response [x6: requirement, x7: construct]
    of(x7, x3)
    use(subject: x6, object: x7)
    return(e2, subject: x5, object: x6)
```

## r45
From: i1764 r45.

```reading
While a second object slot of a line form has a relative clause slot, when the person composes the line form, the specification service shall return a requirement that uses the construct of the relative clause slot.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: second object slot, x2: line form, x3: relative clause slot]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, specification.compose, subject: x4, object: x2)
  response [x6: requirement, x7: construct]
    of(x7, x3)
    use(subject: x6, object: x7)
    return(e2, subject: x5, object: x6)
```

## r46
From: i1764 r46.

```reading
While a second object slot of a line form holds a model object, when the person lists the form slots of the line form, the specification service shall return the determiner slot of the second object slot, the relative clause slot of the second object slot and every element that the model object admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: second object slot, x2: line form, x3: model object]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response [x6: determiner slot, x7: relative clause slot]
    of(x6, x1)
    return(e2, subject: x5, object: x6)
    of(x7, x1)
    return(e3, subject: x5, object: x7)
    every [x8: element]
      admit(subject: x3, object: x8)
      scope
        return(e4, subject: x5, object: x8)
```

## r47
From: i1765 r47.

```reading
While a trigger slot of a line form holds an intransitive verb, when the person composes the line form, the specification service shall return a requirement that uses `intransitive`.
shall [x4: agent the person (constant), x5: service the specification service (constant), x7: thing `intransitive` (parameter)]
  while [x1: trigger slot, x2: line form, x3: intransitive verb]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.compose, subject: x4, object: x2)
  response [x6: requirement]
    use(subject: x6, object: x7)
    return(e2, subject: x5, object: x6)
```

## r48
From: i1765 r48.

```reading
While a trigger slot of a line form holds an element, when the person lists the form slots of the line form, the specification service shall return every intransitive verb that the element admits.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: trigger slot, x2: line form, x3: element]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, specification.list form slots, subject: x4, the form slots of: x2)
  response
    every [x6: intransitive verb]
      admit(subject: x3, object: x6)
      scope
        return(e2, subject: x5, object: x6)
```

## r49
From: i1766 r49.

```reading
While the response slot of a line form holds a refusal verb, if the person composes the line form, then the specification service shall refuse the request and name the refusal slot of the line form.
shall [x4: agent the person (constant), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: line form, x2: response slot, x3: refusal verb]
    of(x2, x1)
    in(x3, x2)
  if
    request(e1, specification.compose, subject: x4, object: x1)
  response [x7: refusal slot]
    refuse(e2, subject: x5, object: x6)
    of(x7, x1)
    name(e3, subject: x5, object: x7)
```

## r50
From: i1767 r50.

```reading
While the setting slot of a line form holds an element and the response slot of the line form holds a model operation, if the person composes the line form, then the specification service shall refuse the request and name a second act slot.
shall [x6: agent the person (constant), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: line form, x2: setting slot, x3: element, x4: response slot, x5: model operation]
    of(x2, x1)
    in(x3, x2)
    of(x4, x1)
    in(x5, x4)
  if
    request(e1, specification.compose, subject: x6, object: x1)
  response [x9: second act slot]
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x9)
```

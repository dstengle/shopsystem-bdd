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

# work-structure: every live line with its intended reading

## r1
From: i1680 r1.

```reading
While the domain model holds a work object, when the person shows the work structure, the specification service shall return a work structure that has a flowchart that holds the work object.
shall [x1: domain model "the domain model of this bounded context" (indexical), x3: agent the person (constant), x4: service the specification service (constant)]
  while [x2: work object]
    in(x2, x1)
  when
    request(e1, specification.show work structure, subject: x3, the work structure)
  response [x5: work structure, x6: flowchart]
    in(x2, x6)
    of(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r2
From: i1680 r2.

```reading
While a work object has a work relation, when the person shows the work structure, the specification service shall return a work structure that has a flowchart that holds an arrow for the work relation.
shall [x3: agent the person (constant), x4: service the specification service (constant)]
  while [x1: work object, x2: work relation]
    of(x2, x1)
  when
    request(e1, specification.show work structure, subject: x3, the work structure)
  response [x5: work structure, x6: flowchart, x7: arrow]
    for(x7, x2)
    in(x7, x6)
    of(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r3
From: i1680 r3.

```reading
While a work object has a derived relation, when the person shows the work structure, the specification service shall not return an arrow for the derived relation.
shall [x3: agent the person (constant), x4: service the specification service (constant)]
  while [x1: work object, x2: derived relation]
    of(x2, x1)
  when
    request(e1, specification.show work structure, subject: x3, the work structure)
  response
    not [x5: arrow]
      for(x5, x2)
      return(e2, subject: x4, object: x5)
```

## r5
From: i1680 r5.

```reading
While a work object has a lifecycle, when the person shows the work structure, the specification service shall return a work structure that has a state diagram for the lifecycle.
shall [x3: agent the person (constant), x4: service the specification service (constant)]
  while [x1: work object, x2: lifecycle]
    of(x2, x1)
  when
    request(e1, specification.show work structure, subject: x3, the work structure)
  response [x5: work structure, x6: state diagram]
    for(x6, x2)
    of(x6, x5)
    return(e2, subject: x4, object: x5)
```

## r6
From: i1680 r6.

```reading
While a lifecycle of a work object has a transition, when the person shows the work structure, the specification service shall return a work structure that has a state diagram for the lifecycle that holds the transition.
shall [x4: agent the person (constant), x5: service the specification service (constant)]
  while [x1: lifecycle, x2: work object, x3: transition]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, specification.show work structure, subject: x4, the work structure)
  response [x6: work structure, x7: state diagram]
    for(x7, x1)
    in(x3, x7)
    of(x7, x6)
    return(e2, subject: x5, object: x6)
```

## r7
From: i1680 r7.

```reading
While the part of speech of a term is `noun`, when the person shows the work structure, the specification service shall return a work structure that has a term table that holds the term.
shall [x2: agent the person (constant), x3: service the specification service (constant)]
  while [x1: term]
    part of speech(x1) = `noun`
  when
    request(e1, specification.show work structure, subject: x2, the work structure)
  response [x4: work structure, x5: term table]
    in(x1, x5)
    of(x5, x4)
    return(e2, subject: x3, object: x4)
```

## r8
From: i1680 r8.

```reading
When the person renews the work structure page, the specification service shall keep a work structure page that does not differ from the work structure.
shall [x1: agent the person (constant), x2: work structure page "the work structure page of the plugin" (indexical), x3: service the specification service (constant), x5: work structure "the work structure of this bounded context" (indexical)]
  when
    request(e1, specification.renew work structure page, subject: x1, object: x2)
  response [x4: work structure page]
    not
      differ#3(subject: x4, from: x5)
    keep(e2, subject: x3, object: x4)
```

## r9
From: i1680 r9.

```reading
While the work structure page differs from the work structure, if the person renews the work structure page with the audit, then the specification service shall fail the check, name the work structure page and change no file.
shall [x1: work structure page "the work structure page of the plugin" (indexical), x2: work structure "the work structure of this bounded context" (indexical), x3: agent the person (constant), x4: service the specification service (constant), x5: check "the check the trigger makes" (indexical)]
  while
    differ#3(subject: x1, from: x2)
  if
    request(e1, specification.renew work structure page, subject: x3, object: x1)
    param(e1, audit, on)
  response
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    not [x6: file]
      change(e4, subject: x4, object: x6)
```

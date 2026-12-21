# applying: every live line with its intended reading

## r2
From: b872 r2.

```reading
While `universal` does not exist and a universal condition is in an item, when the batches service applies the item to a specification, the specification service shall keep `universal` and set the language of `universal` to `codified-2`.
shall [x1: capability `universal` (constant), x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x2: universal condition, x3: item]
    not
      exists(x1)
    in(x2, x3)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x3, to: x5)
  response
    keep(e2, subject: x6, object: x1)
    initiates(e3, subject: x6, language(x1) = `codified-2`)
```

## r3
From: b872 r3.

```reading
While an item holds a capability, when the batches service applies the item to a specification, the specification service shall keep the capability that conforms to the capability form.
shall [x3: service the batches service (constant), x5: service the specification service (constant), x6: artifact the capability form (constant)]
  while [x1: item, x2: capability]
    in(x2, x1)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response
    conforms(x2, x6)
    keep(e2, subject: x5, object: x2)
```

## r6
From: b872 r6.

```reading
While an item holds a capability and the item holds a driven port that holds the capability, when the batches service applies the item to a specification, the specification service shall keep the driven port that holds the capability.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: capability, x3: driven port]
    in(x2, x1)
    in(x2, x3)
    in(x3, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response
    in(x2, x3)
    keep(e2, subject: x6, object: x3)
```

## r7
From: b872 r7.

```reading
While an item holds a term of a pack, when the batches service applies the item to a specification, the specification service shall keep the pack that has the term and keep the pack that this bounded context imports.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x7: bounded context "the bounded context the request is made in" (indexical)]
  while [x1: item, x2: term, x3: pack]
    of(x2, x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response
    of(x2, x3)
    keep(e2, subject: x6, object: x3)
    import#2(subject: x7, object: x3)
    keep(e3, subject: x6, object: x3)
```

## r8
From: b872 r8.

```reading
While an item holds a term of a pack and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep the pack that has the term.
shall [x6: service the batches service (constant), x8: service the specification service (constant)]
  while [x1: item, x2: term, x3: pack, x4: capability, x5: requirement id]
    of(x2, x3)
    in(x2, x1)
    in(x5, x1)
    in(x5, x4)
  when [x7: specification]
    request(e1, specification.apply, subject: x6, object: x1, to: x7)
  response
    of(x2, x3)
    keep(e2, subject: x8, object: x3)
```

## r9
From: b872 r9.

```reading
While an item imports a pack, when the batches service applies the item to a specification, the specification service shall keep the pack that this bounded context imports.
shall [x3: service the batches service (constant), x5: service the specification service (constant), x6: bounded context "the bounded context the request is made in" (indexical)]
  while [x1: item, x2: pack]
    import#4(subject: x1, object: x2)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response
    import#2(subject: x6, object: x2)
    keep(e2, subject: x5, object: x2)
```

## r10
From: b872 r10.

```reading
While an item holds an operation table, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds the operation table.
shall [x3: service the batches service (constant), x5: service the specification service (constant)]
  while [x1: item, x2: operation table]
    in(x2, x1)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response [x6: adapter contract]
    in(x2, x6)
    keep(e2, subject: x5, object: x6)
```

## r11
From: b872 r11.

```reading
While an item holds an operation, when the batches service applies the item to a specification, the specification service shall keep an adapter contract and keep no operation table of the operation.
shall [x3: service the batches service (constant), x5: service the specification service (constant)]
  while [x1: item, x2: operation]
    in(x2, x1)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response [x6: adapter contract]
    keep(e2, subject: x5, object: x6)
    not [x7: operation table]
      of(x7, x2)
      keep(e3, subject: x5, object: x7)
```

## r13
From: b872 r13.

```reading
While an item holds an operation table and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds the operation table.
shall [x5: service the batches service (constant), x7: service the specification service (constant)]
  while [x1: item, x2: operation table, x3: capability, x4: requirement id]
    in(x2, x1)
    in(x4, x1)
    in(x4, x3)
  when [x6: specification]
    request(e1, specification.apply, subject: x5, object: x1, to: x6)
  response [x8: adapter contract]
    in(x2, x8)
    keep(e2, subject: x7, object: x8)
```

## r14
From: b872 r14.

```reading
While an item holds a model line that restates an operation, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the operation.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x7: domain model "the domain model of this bounded context" (indexical)]
  while [x1: item, x2: model line, x3: operation]
    restate#4(subject: x2, object: x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x8: domain model]
    in(x2, x7)
    keep(e2, subject: x6, object: x2)
    not
      in(x3, x8)
    keep(e3, subject: x6, object: x8)
```

## r15
From: b872 r15.

```reading
While an item holds a model line that restates an element, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the element.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x7: domain model "the domain model of this bounded context" (indexical)]
  while [x1: item, x2: model line, x3: element]
    restate(subject: x2, object: x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x8: domain model]
    in(x2, x7)
    keep(e2, subject: x6, object: x2)
    not
      in(x3, x8)
    keep(e3, subject: x6, object: x8)
```

## r16
From: b872 r16.

```reading
While an item holds a model line that restates an event, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the event.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x7: domain model "the domain model of this bounded context" (indexical)]
  while [x1: item, x2: model line, x3: event]
    restate(subject: x2, object: x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x8: domain model]
    in(x2, x7)
    keep(e2, subject: x6, object: x2)
    not
      in(x3, x8)
    keep(e3, subject: x6, object: x8)
```

## r17
From: b872 r17.

```reading
While an item holds a model line that restates an actor, when the batches service applies the item to a specification, the specification service shall keep the model line in the domain model and keep a domain model that does not hold the actor.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x7: domain model "the domain model of this bounded context" (indexical)]
  while [x1: item, x2: model line, x3: actor]
    restate(subject: x2, object: x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x8: domain model]
    in(x2, x7)
    keep(e2, subject: x6, object: x2)
    not
      in(x3, x8)
    keep(e3, subject: x6, object: x8)
```

## r37
Retires: r1. From: b873 r37.

```reading
While an item holds a requirement, when the batches service applies the item to a specification, the specification service shall keep the specification that holds the requirement and keep a scenario that refers to the requirement id of the requirement.
shall [x3: service the batches service (constant), x5: service the specification service (constant)]
  while [x1: item, x2: requirement]
    in(x2, x1)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response [x6: scenario, x7: requirement id]
    in(x2, x4)
    keep(e2, subject: x5, object: x4)
    of(x7, x2)
    refer(subject: x6, to: x7)
    keep(e3, subject: x5, object: x6)
```

## r38
Retires: laying#r9. From: b873 r38.

```reading
While a requirement of an item has a logical form, when the batches service applies the item to a specification, the specification service shall keep the logical form in the corpus.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x7: corpus "the corpus of the bounded context the command runs in" (indexical)]
  while [x1: requirement, x2: item, x3: logical form]
    of(x1, x2)
    of(x3, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x2, to: x5)
  response
    in(x3, x7)
    keep(e2, subject: x6, object: x3)
```

## r39
Retires: laying#r10. From: b873 r39.

```reading
While a requirement id is in an item and a requirement in the corpus has the requirement id, when the batches service applies the item to a specification, the specification service shall keep a corpus that does not hold the requirement.
shall [x4: corpus "the corpus of the bounded context the command runs in" (indexical), x5: service the batches service (constant), x7: service the specification service (constant)]
  while [x1: requirement id, x2: item, x3: requirement]
    in(x1, x2)
    in(x3, x4)
    of(x1, x3)
  when [x6: specification]
    request(e1, specification.apply, subject: x5, object: x2, to: x6)
  response [x8: corpus]
    not
      in(x3, x8)
    keep(e2, subject: x7, object: x8)
```

## r40
Retires: laying#r11. From: b873 r40.

```reading
While a requirement of an item uses a rule, when the batches service applies the item to a specification, the specification service shall keep the catalogue entry of the rule.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: requirement, x2: item, x3: rule]
    of(x1, x2)
    use(subject: x1, object: x3)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x2, to: x5)
  response [x7: catalogue entry]
    of(x7, x3)
    keep(e2, subject: x6, object: x7)
```

## r41
Retires: laying#r12. From: b873 r41.

```reading
While an item holds a requirement that uses a construct, when the batches service applies the item to a specification, the specification service shall keep the construct catalogue.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x7: construct catalogue "the construct catalogue of the bounded context the command runs in" (indexical)]
  while [x1: item, x2: requirement, x3: construct]
    use(subject: x2, object: x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response
    keep(e2, subject: x6, object: x7)
```

## r42
Retires: laying#r13. From: b873 r42.

```reading
While an item holds no requirement that uses a construct and no construct catalogue exists, when the batches service applies the item to a specification, the specification service shall keep no construct catalogue.
shall [x5: service the batches service (constant), x7: service the specification service (constant)]
  while [x1: item]
    not [x2: requirement, x3: construct]
      use(subject: x2, object: x3)
      in(x2, x1)
    not [x4: construct catalogue]
      exists(x4)
  when [x6: specification]
    request(e1, specification.apply, subject: x5, object: x1, to: x6)
  response
    not [x8: construct catalogue]
      keep(e2, subject: x7, object: x8)
```

## r43
Retires: laying#r14. From: b873 r43.

```reading
When the batches service applies an item to a specification, the specification service shall keep an index file that conforms to the index form.
shall [x1: service the batches service (constant), x4: service the specification service (constant), x6: artifact the index form (constant)]
  when [x2: item, x3: specification]
    request(e1, specification.apply, subject: x1, object: x2, to: x3)
  response [x5: index file]
    conforms(x5, x6)
    keep(e2, subject: x4, object: x5)
```

## r44
Retires: laying#r15. From: b873 r44.

```reading
While a capability has no requirement, when the batches service applies an item to a specification, the specification service shall keep an index file that does not hold the capability.
shall [x3: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: capability]
    not [x2: requirement]
      of(x2, x1)
  when [x4: item, x5: specification]
    request(e1, specification.apply, subject: x3, object: x4, to: x5)
  response [x7: index file]
    not
      in(x1, x7)
    keep(e2, subject: x6, object: x7)
```

## r45
Retires: laying#r16. From: b873 r45.

```reading
While a capability has a requirement, when the batches service applies an item to a specification, the specification service shall keep an index file that holds the capability.
shall [x3: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
  when [x4: item, x5: specification]
    request(e1, specification.apply, subject: x3, object: x4, to: x5)
  response [x7: index file]
    in(x1, x7)
    keep(e2, subject: x6, object: x7)
```

## r46
Retires: laying#r17. From: b873 r46.

```reading
While an item holds a model line that specifies an operation and a requirement of a capability governs the operation and the item holds no requirement id that is in the capability, when the batches service applies the item to a specification, the specification service shall generate the feature of the capability and keep the logical form of the requirement in the corpus.
shall [x7: service the batches service (constant), x9: service the specification service (constant), x11: corpus "the corpus of the bounded context the command runs in" (indexical)]
  while [x1: item, x2: model line, x3: operation, x4: requirement, x5: capability]
    specify#2(subject: x2, object: x3)
    in(x2, x1)
    of(x4, x5)
    govern(subject: x4, object: x3)
    not [x6: requirement id]
      in(x6, x5)
      in(x6, x1)
  when [x8: specification]
    request(e1, specification.apply, subject: x7, object: x1, to: x8)
  response [x10: feature, x12: logical form]
    of(x10, x5)
    request(e2, scenarios.generate, subject: x9, object: x10)
    in(x4, x11)
    of(x12, x4)
    keep(e3, subject: x9, object: x12)
```

## r47
Retires: laying#r18. From: b873 r47.

```reading
While an item holds a verb that has a sense and a requirement of a capability uses the verb and the item holds no requirement id that is in the capability, when the batches service applies the item to a specification, the specification service shall keep the logical form of the requirement in the corpus.
shall [x7: service the batches service (constant), x9: service the specification service (constant), x10: corpus "the corpus of the bounded context the command runs in" (indexical)]
  while [x1: item, x2: verb, x3: sense, x4: requirement, x5: capability]
    of(x3, x2)
    in(x2, x1)
    of(x4, x5)
    use(subject: x4, object: x2)
    not [x6: requirement id]
      in(x6, x5)
      in(x6, x1)
  when [x8: specification]
    request(e1, specification.apply, subject: x7, object: x1, to: x8)
  response [x11: logical form]
    in(x4, x10)
    of(x11, x4)
    keep(e2, subject: x9, object: x11)
```

## r52
Retires: r5. From: b790 r52.

```reading
While an item holds a capability and the item holds a module that holds the capability, when the batches service applies the item to a specification, the specification service shall keep the capability that the module holds.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: capability, x3: module]
    in(x2, x1)
    in(x2, x3)
    in(x3, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response
    in(x2, x3)
    keep(e2, subject: x6, object: x2)
```

## r53
Retires: r18. From: b790 r53.

```reading
While an item holds a model line that moves to a module, when the batches service applies the item to a specification, the specification service shall keep the module that holds the model line.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: model line, x3: module]
    move#4(subject: x2, to: x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response
    in(x2, x3)
    keep(e2, subject: x6, object: x3)
```

## r54
Retires: r19. From: b790 r54.

```reading
While an item moves a term that means an element and a module holds the element, when the batches service applies the item to a specification, the specification service shall keep the module that holds the term.
shall [x5: service the batches service (constant), x7: service the specification service (constant)]
  while [x1: item, x2: term, x3: element, x4: module]
    mean(subject: x2, object: x3)
    move(subject: x1, object: x2)
    in(x3, x4)
  when [x6: specification]
    request(e1, specification.apply, subject: x5, object: x1, to: x6)
  response
    in(x2, x4)
    keep(e2, subject: x7, object: x4)
```

## r55
Retires: r20. From: b790 r55.

```reading
While an item moves a term that means an element and a module holds the element and a capability holds a requirement id that the item holds, when the batches service applies the item to a specification, the specification service shall keep the module that holds the term.
shall [x7: service the batches service (constant), x9: service the specification service (constant)]
  while [x1: item, x2: term, x3: element, x4: module, x5: capability, x6: requirement id]
    mean(subject: x2, object: x3)
    move(subject: x1, object: x2)
    in(x3, x4)
    in(x6, x1)
    in(x6, x5)
  when [x8: specification]
    request(e1, specification.apply, subject: x7, object: x1, to: x8)
  response
    in(x2, x4)
    keep(e2, subject: x9, object: x4)
```

## r56
Retires: r21. From: b790 r56.

```reading
While an item retires a model line, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the model line.
shall [x3: service the batches service (constant), x5: service the specification service (constant)]
  while [x1: item, x2: model line]
    retire#7(subject: x1, object: x2)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response [x6: module]
    not
      in(x2, x6)
    keep(e2, subject: x5, object: x6)
```

## r57
Retires: r22. From: b790 r57.

```reading
While an item retires a term, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.
shall [x3: service the batches service (constant), x5: service the specification service (constant)]
  while [x1: item, x2: term]
    retire#7(subject: x1, object: x2)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response [x6: module]
    not
      in(x2, x6)
    keep(e2, subject: x5, object: x6)
```

## r58
Retires: r23. From: b790 r58.

```reading
While an item retires a model line that restates an element and the item retires a term that means the element, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.
shall [x5: service the batches service (constant), x7: service the specification service (constant)]
  while [x1: item, x2: model line, x3: element, x4: term]
    restate(subject: x2, object: x3)
    retire#7(subject: x1, object: x2)
    mean(subject: x4, object: x3)
    retire#7(subject: x1, object: x4)
  when [x6: specification]
    request(e1, specification.apply, subject: x5, object: x1, to: x6)
  response [x8: module]
    not
      in(x4, x8)
    keep(e2, subject: x7, object: x8)
```

## r59
Retires: r24. From: b790 r59.

```reading
While an item holds the `watering` module and the item holds the `plots` module and the `plots` module holds a term and the `watering` module holds a capability and a requirement of the capability uses the term, when the batches service applies the item to a specification, the specification service shall keep the `watering` module and keep a module that imports the `plots` module.
shall [x2: module `watering` (parameter), x3: module `plots` (parameter), x7: service the batches service (constant), x9: service the specification service (constant)]
  while [x1: item, x4: term, x5: capability, x6: requirement]
    in(x2, x1)
    in(x3, x1)
    in(x4, x3)
    in(x5, x2)
    of(x6, x5)
    use(subject: x6, object: x4)
  when [x8: specification]
    request(e1, specification.apply, subject: x7, object: x1, to: x8)
  response [x10: module]
    keep(e2, subject: x9, object: x2)
    import#3(subject: x10, object: x3)
    keep(e3, subject: x9, object: x10)
```

## r60
Retires: r25. From: b790 r60.

```reading
While an item holds a capability and a module holds the capability, when the batches service applies the item to a specification, the specification service shall keep the capability that specifies the service of the module.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: capability, x3: module]
    in(x2, x1)
    in(x2, x3)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x7: service]
    of(x7, x3)
    specify(subject: x2, object: x7)
    keep(e2, subject: x6, object: x2)
```

## r61
Retires: r48. From: b790 r61.

```reading
While an item retires a module, when the batches service applies the item to a specification, the specification service shall keep a domain model that does not hold the module.
shall [x3: service the batches service (constant), x5: service the specification service (constant)]
  while [x1: item, x2: module]
    retire#7(subject: x1, object: x2)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response [x6: domain model]
    not
      in(x2, x6)
    keep(e2, subject: x5, object: x6)
```

## r62
Retires: r49. From: b790 r62.

```reading
While a module imports a module and an item retires the module, when the batches service applies the item to a specification, the specification service shall keep a domain model that holds no module that imports the module.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: module, x2: module, x3: item]
    import#3(subject: x1, object: x2)
    retire#7(subject: x3, object: x2)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x3, to: x5)
  response [x7: domain model]
    not [x8: module]
      import#3(subject: x8, object: x2)
      in(x8, x7)
    keep(e2, subject: x6, object: x7)
```

## r63
Retires: r50. From: b790 r63.

```reading
While an item retires a module and a capability is in the module, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and keep no capability in the module.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: module, x3: capability]
    retire#7(subject: x1, object: x2)
    in(x3, x2)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response
    in(x3, x5)
    keep(e2, subject: x6, object: x3)
    not [x7: capability]
      in(x7, x2)
      keep(e3, subject: x6, object: x7)
```

## r64
Retires: r51. From: b790 r64.

```reading
While an item retires a module and a capability has the stem of the module, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and keep no capability in the module.
shall [x5: service the batches service (constant), x7: service the specification service (constant)]
  while [x1: item, x2: module, x3: capability, x4: stem]
    retire#7(subject: x1, object: x2)
    of(x4, x2)
    of(x4, x3)
  when [x6: specification]
    request(e1, specification.apply, subject: x5, object: x1, to: x6)
  response
    in(x3, x6)
    keep(e2, subject: x7, object: x3)
    not [x8: capability]
      in(x8, x2)
      keep(e3, subject: x7, object: x8)
```

## r66
From: b928 r66.

```reading
While an item holds a capability and the item holds a model line, when the batches service applies the item to a specification, the specification service shall keep a capability that conforms to the kind form, keep a model file that conforms to the kind form and keep a vocabulary file that conforms to the kind form.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x8: artifact the kind form (constant)]
  while [x1: item, x2: capability, x3: model line]
    in(x2, x1)
    in(x3, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x7: capability, x9: model file, x10: vocabulary file]
    conforms(x7, x8)
    keep(e2, subject: x6, object: x7)
    conforms(x9, x8)
    keep(e3, subject: x6, object: x9)
    conforms(x10, x8)
    keep(e4, subject: x6, object: x10)
```

## r68
Retires: r65. From: b931 r68.

```reading
While an item holds a model line, when the batches service applies the item to a specification, the specification service shall keep a modules folder that holds a model file, keep a model file that conforms to the model form and keep a vocabulary file that conforms to the vocabulary form.
shall [x3: service the batches service (constant), x5: service the specification service (constant), x9: artifact the model form (constant), x11: artifact the vocabulary form (constant)]
  while [x1: item, x2: model line]
    in(x2, x1)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response [x6: modules folder, x7: model file, x8: model file, x10: vocabulary file]
    in(x7, x6)
    keep(e2, subject: x5, object: x6)
    conforms(x8, x9)
    keep(e3, subject: x5, object: x8)
    conforms(x10, x11)
    keep(e4, subject: x5, object: x10)
```

## r69
From: b1061 r69.

```reading
While a capability is in a module and an item holds a requirement of the capability and the item imports the `plots` module, when the batches service applies the item to a specification, the specification service shall keep the capability in a module that imports the `plots` module.
shall [x5: module `plots` (parameter), x6: service the batches service (constant), x8: service the specification service (constant)]
  while [x1: capability, x2: module, x3: item, x4: requirement]
    in(x1, x2)
    of(x4, x1)
    in(x4, x3)
    import#7(subject: x3, object: x5)
  when [x7: specification]
    request(e1, specification.apply, subject: x6, object: x3, to: x7)
  response [x9: module]
    import#3(subject: x9, object: x5)
    in(x1, x9)
    keep(e2, subject: x8, object: x1)
```

## r70
From: b398 r70.

```reading
While an item holds a term of the shared vocabulary, when the batches service applies the item to a specification, the specification service shall keep the shared vocabulary that has the term.
shall [x3: shared vocabulary "the shared vocabulary of this bounded context" (indexical), x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: term]
    of(x2, x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response
    of(x2, x3)
    keep(e2, subject: x6, object: x3)
```

## r71
From: b101 r71.

```reading
While an item retires a capability, when the batches service applies the item to a specification, the specification service shall keep the capability in the specification and set the status of the capability to `retired`.
shall [x3: service the batches service (constant), x5: service the specification service (constant)]
  while [x1: item, x2: capability]
    retire#7(subject: x1, object: x2)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response
    in(x2, x4)
    keep(e2, subject: x5, object: x2)
    initiates(e3, subject: x5, status(x2) = `retired`)
```

## r72
From: b1205 r72.

```reading
While an item retires a term that means no element, when the batches service applies the item to a specification, the specification service shall keep a module that does not hold the term.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: term]
    not [x3: element]
      mean(subject: x2, object: x3)
    retire#7(subject: x1, object: x2)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x7: module]
    not
      in(x2, x7)
    keep(e2, subject: x6, object: x7)
```

## r74
From: i1638 r74.

```reading
While an item retires a model line that specifies an operation, when the batches service applies the item to a specification, the specification service shall keep a domain model that does not hold the operation and keep an adapter contract that does not hold the operation.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: model line, x3: operation]
    specify#2(subject: x2, object: x3)
    retire#7(subject: x1, object: x2)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x7: domain model, x8: adapter contract]
    not
      in(x3, x7)
    keep(e2, subject: x6, object: x7)
    not
      in(x3, x8)
    keep(e3, subject: x6, object: x8)
```

## r75
From: i1657 r75.

```reading
While an item holds an upstream entry, when the batches service applies the item to a specification, the specification service shall keep the upstream entry in this bounded context.
shall [x3: service the batches service (constant), x5: service the specification service (constant), x6: bounded context "the bounded context the request is made in" (indexical)]
  while [x1: item, x2: upstream entry]
    in(x2, x1)
  when [x4: specification]
    request(e1, specification.apply, subject: x3, object: x1, to: x4)
  response
    in(x2, x6)
    keep(e2, subject: x5, object: x2)
```

## r76
From: i1664 r76.

```reading
While a capability holds a requirement id and an item holds every requirement id that the capability holds, when the batches service applies the item to a specification, the specification service shall keep no feature of the capability.
shall [x5: service the batches service (constant), x7: service the specification service (constant)]
  while [x1: capability, x2: requirement id, x3: item]
    in(x2, x1)
    every [x4: requirement id]
      in(x4, x1)
      scope
        in(x4, x3)
  when [x6: specification]
    request(e1, specification.apply, subject: x5, object: x3, to: x6)
  response
    not [x8: feature]
      of(x8, x1)
      keep(e2, subject: x7, object: x8)
```

## r77
Retires: r12. From: i1668 r77.

```reading
While the cli of this bounded context is `present` and an item holds a model line and the model line specifies an operation and the domain model does not hold the operation and the item holds no operation table of the operation, when the batches service applies the item to a specification, the specification service shall keep an adapter contract that holds an operation table of the operation.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: domain model "the domain model of this bounded context" (indexical), x7: service the batches service (constant), x9: service the specification service (constant)]
  while [x2: item, x3: model line, x4: operation]
    cli(x1) = `present`
    in(x3, x2)
    specify#2(subject: x3, object: x4)
    not
      in(x4, x5)
    not [x6: operation table]
      of(x6, x4)
      in(x6, x2)
  when [x8: specification]
    request(e1, specification.apply, subject: x7, object: x2, to: x8)
  response [x10: adapter contract, x11: operation table]
    of(x11, x4)
    in(x11, x10)
    keep(e2, subject: x9, object: x10)
```

## r78
From: i1668 r78.

```reading
While the cli of this bounded context is `absent` and an item holds a model line and the model line specifies an operation and the domain model does not hold the operation, when the batches service applies the item to a specification, the specification service shall keep no adapter contract that holds an operation table of the operation.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: domain model "the domain model of this bounded context" (indexical), x6: service the batches service (constant), x8: service the specification service (constant)]
  while [x2: item, x3: model line, x4: operation]
    cli(x1) = `absent`
    in(x3, x2)
    specify#2(subject: x3, object: x4)
    not
      in(x4, x5)
  when [x7: specification]
    request(e1, specification.apply, subject: x6, object: x2, to: x7)
  response
    not [x9: adapter contract, x10: operation table]
      of(x10, x4)
      in(x10, x9)
      keep(e2, subject: x8, object: x9)
```

## r79
From: i1704 r79.

```reading
While an item retires a model line that restates an element and an aggregate holds the element, when the batches service applies the item to a specification, the specification service shall keep an aggregate that does not hold the element.
shall [x5: service the batches service (constant), x7: service the specification service (constant)]
  while [x1: item, x2: model line, x3: element, x4: aggregate]
    restate(subject: x2, object: x3)
    retire#7(subject: x1, object: x2)
    in(x3, x4)
  when [x6: specification]
    request(e1, specification.apply, subject: x5, object: x1, to: x6)
  response [x8: aggregate]
    not
      in(x3, x8)
    keep(e2, subject: x7, object: x8)
```

## r80
From: i1772 r80.

```reading
While the domain model holds a model attribute and an item holds a model line that holds a member line that has the model attribute and the member line holds a model value, when the batches service applies the item to a specification, the specification service shall keep only one member line that has the model attribute in the domain model, keep every model value of the model attribute and keep the model attribute that has the model value.
shall [x1: domain model "the domain model of this bounded context" (indexical), x7: service the batches service (constant), x9: service the specification service (constant)]
  while [x2: model attribute, x3: item, x4: model line, x5: member line, x6: model value]
    in(x2, x1)
    of(x2, x5)
    in(x5, x4)
    in(x4, x3)
    in(x6, x5)
  when [x8: specification]
    request(e1, specification.apply, subject: x7, object: x3, to: x8)
  response
    only [x10: member line]
      in(x2, x1)
      of(x2, x10)
      scope
        keep(e2, subject: x9, object: x10)
    count exactly 1 [x11: member line]
      in(x2, x1)
      of(x2, x11)
      scope
        keep(e3, subject: x9, object: x11)
    every [x12: model value]
      of(x12, x2)
      scope
        keep(e4, subject: x9, object: x12)
    of(x6, x2)
    keep(e5, subject: x9, object: x2)
```

## r81
Retires: r4. From: i1778 r81.

```reading
While an item holds a requirement that serves a job, when the batches service applies the item to a specification, the specification service shall keep a capability that has a requirement that serves the job.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: requirement, x3: job]
    serve#4(subject: x2, object: x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x7: capability, x8: requirement]
    serve#4(subject: x8, object: x3)
    of(x8, x7)
    keep(e2, subject: x6, object: x7)
```

## r82
Retires: r73. From: i1778 r82.

```reading
While an item holds a requirement that joins an operation, when the batches service applies the item to a specification, the specification service shall keep a capability that has a requirement that joins the operation.
shall [x4: service the batches service (constant), x6: service the specification service (constant)]
  while [x1: item, x2: requirement, x3: operation]
    join#3(subject: x2, object: x3)
    in(x2, x1)
  when [x5: specification]
    request(e1, specification.apply, subject: x4, object: x1, to: x5)
  response [x7: capability, x8: requirement]
    join#3(subject: x8, object: x3)
    of(x8, x7)
    keep(e2, subject: x6, object: x7)
```

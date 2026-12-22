# consistency: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: design-model-check#r156, reworded in request words (0.38.0).

```reading
When the person explains a requirement, the language service shall return the requirement and complete the request.
shall [x1: agent the person (constant), x3: service the language service (constant), x4: request "the request the trigger makes" (indexical)]
  when [x2: requirement]
    request(e1, language.explain, subject: x1, object: x2)
  response
    return(e2, subject: x3, object: x2)
    complete(e3, subject: x3, object: x4)
```

## r2
From: design-model-check#r218, reworded in request words (0.38.0).

```reading
While two requirements of a capability use a code that the specification service does not unify and a requirement of the capability obliges an act that another requirement of the capability forbids, when the person examines this specification, the specification service shall return a requirement and return `L1`.
shall [x5: service the specification service (constant), x9: agent the person (constant), x10: specification "the specification of this bounded context" (indexical), x12: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x4: code, x3: requirement, x6: requirement, x7: act, x8: requirement]
    of(x1, x2)
    not
      unify(subject: x5, object: x4)
    use(subject: x1, object: x4)
    distinct(x3, x1)
    of(x3, x2)
    use(subject: x3, object: x4)
    of(x6, x2)
    distinct(x8, x6)
    of(x8, x2)
    forbid(subject: x8, object: x7)
    oblige(subject: x6, object: x7)
  when
    request(e1, specification.examine, subject: x9, object: x10)
  response [x11: requirement]
    return(e2, subject: x5, object: x11)
    return(e3, subject: x5, object: x12)
```

## r3
From: design-model-check#r247, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `only` and the requirement allows an act that another requirement of the capability obliges, when the person examines this specification, the specification service shall complete the request.
shall [x3: thing `only` (constant), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: capability, x4: act, x5: requirement]
    of(x1, x2)
    use(subject: x1, object: x3)
    distinct(x5, x1)
    of(x5, x2)
    oblige(subject: x5, object: x4)
    allow(subject: x1, object: x4)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    complete(e2, subject: x8, object: x9)
```

## r4
From: design-model-check#r248, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `every` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x3: thing `every` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x4: act, x5: requirement, x6: trigger]
    of(x1, x2)
    use(subject: x1, object: x3)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    of(x5, x2)
    of(x6, x1)
    of(x6, x5)
    forbid(subject: x5, object: x4)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r6
From: design-model-check#r250, reworded in request words (0.38.0).

```reading
While a universal condition forbids an act that a requirement of a capability obliges, when the person examines this specification, the specification service shall return the universal condition.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant)]
  while [x1: universal condition, x2: act, x3: requirement, x4: capability]
    of(x3, x4)
    oblige(subject: x3, object: x2)
    forbid(subject: x1, object: x2)
  when
    request(e1, specification.examine, subject: x5, object: x6)
  response
    return(e2, subject: x7, object: x1)
```

## r7
From: design-model-check#r251, reworded in request words (0.38.0).

```reading
While a requirement has a consequence and the requirement adds no consequence, when the person examines this specification, the specification service shall return `L8`.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: agent `L8` (constant)]
  while [x1: requirement, x2: consequence]
    of(x2, x1)
    not [x3: consequence]
      add#3(subject: x1, object: x3)
  when
    request(e1, specification.examine, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x7)
```

## r8
From: design-model-check#r253, reworded in request words (0.38.0).

```reading
While a capability holds a count that contradicts a count, when the person examines this specification, the specification service shall return `L1`.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: agent `L1` (constant)]
  while [x1: capability, x2: count, x3: count]
    contradict(subject: x2, object: x3)
    in(x2, x1)
  when
    request(e1, specification.examine, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x7)
```

## r9
From: design-model-check#r260, reworded in request words (0.38.0).

```reading
While a requirement of a capability forbids an act that another requirement of the capability permits, when the person examines this specification, the specification service shall return `L7`.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: agent `L7` (constant)]
  while [x1: requirement, x2: capability, x3: act, x4: requirement]
    of(x1, x2)
    distinct(x4, x1)
    of(x4, x2)
    permit#2(subject: x4, object: x3)
    forbid(subject: x1, object: x3)
  when
    request(e1, specification.examine, subject: x5, object: x6)
  response
    return(e2, subject: x7, object: x8)
```

## r10
From: design-model-check#r261, reworded in request words (0.38.0).

```reading
While the language of a capability is `codified-2`, when the person examines this specification, the specification service shall complete the request.
shall [x2: agent the person (constant), x3: specification "the specification of this bounded context" (indexical), x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: capability]
    language(x1) = `codified-2`
  when
    request(e1, specification.examine, subject: x2, object: x3)
  response
    complete(e2, subject: x4, object: x5)
```

## r11
From: design-model-check#r262, reworded in request words (0.38.0).

```reading
When the person explains a requirement that uses a refusal, the language service shall return a universal condition and a term.
shall [x1: agent the person (constant), x4: service the language service (constant)]
  when [x2: requirement, x3: refusal]
    use(subject: x2, object: x3)
    request(e1, language.explain, subject: x1, object: x2)
  response [x5: universal condition, x6: term]
    return(e2, subject: x4, object: x5)
    return(e3, subject: x4, object: x6)
```

## r12
From: design-model-check#r263, reworded in request words (0.38.0).

```reading
When the person explains a requirement that a requirement overrides, the language service shall return a requirement that uses a refusal.
shall [x1: agent the person (constant), x4: service the language service (constant)]
  when [x2: requirement, x3: requirement]
    override(subject: x3, object: x2)
    request(e1, language.explain, subject: x1, object: x2)
  response [x5: requirement, x6: refusal]
    use(subject: x5, object: x6)
    return(e2, subject: x4, object: x5)
```

## r13
From: design-model-check#r264, reworded in request words (0.38.0).

```reading
If the person explains a requirement id that no capability holds, then the language service shall refuse the request and name the requirement id.
shall [x1: agent the person (constant), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: requirement id]
    not [x3: capability]
      in(x2, x3)
    request(e1, language.explain, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r14
From: design-model-check#r280, reworded in request words (0.38.0).

```reading
While a requirement of a capability conforms to the language reference, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x3: artifact the language reference (constant), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    conforms(x1, x3)
  when
    request(e1, specification.examine, subject: x4, object: x5)
    param(e1, capability, x2)
  response [x7: translation]
    of(x7, x1)
    return(e2, subject: x6, object: x7)
```

## r15
From: design-model-check#r288, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `only` and the requirement uses `holds-relation`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x3: thing `only` (constant), x4: thing `holds-relation` (parameter), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when
    request(e1, specification.examine, subject: x5, object: x6)
    param(e1, capability, x2)
  response [x8: translation]
    of(x8, x1)
    return(e2, subject: x7, object: x8)
```

## r16
From: design-model-check#r289, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `count` and the requirement uses `holds-relation`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x3: thing `count` (constant), x4: thing `holds-relation` (parameter), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when
    request(e1, specification.examine, subject: x5, object: x6)
    param(e1, capability, x2)
  response [x8: translation]
    of(x8, x1)
    return(e2, subject: x7, object: x8)
```

## r17
From: design-model-check#r290, reworded in request words (0.38.0).

```reading
While a requirement of a capability has no translation, when the person examines this specification with the capability, the specification service shall return the requirement and not return `no findings`.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: text `no findings` (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    not [x3: translation]
      of(x3, x1)
  when
    request(e1, specification.examine, subject: x4, object: x5)
    param(e1, capability, x2)
  response
    return(e2, subject: x6, object: x1)
    not
      return(e3, subject: x6, object: x7)
```

## r18
From: design-model-check#r294, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `holds-exactly` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x3: thing `holds-exactly` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x4: act, x5: requirement, x6: trigger]
    of(x1, x2)
    use(subject: x1, object: x3)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    of(x5, x2)
    of(x6, x1)
    of(x6, x5)
    forbid(subject: x5, object: x4)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r19
From: design-model-check#r292, reworded in request words (0.38.0).

```reading
While a requirement uses `is-in` and the requirement obliges an act and another requirement that forbids the act uses `holds-relation`, when the person examines this specification, the specification service shall return `L1`.
shall [x2: thing `is-in` (parameter), x5: thing `holds-relation` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: agent `L1` (constant)]
  while [x1: requirement, x3: act, x4: requirement]
    use(subject: x1, object: x2)
    oblige(subject: x1, object: x3)
    distinct(x4, x1)
    forbid(subject: x4, object: x3)
    use(subject: x4, object: x5)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    return(e2, subject: x8, object: x9)
```

## r20
From: design-model-check#r301, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `value-compare` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x3: thing `value-compare` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x4: act, x5: requirement, x6: trigger]
    of(x1, x2)
    use(subject: x1, object: x3)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    of(x5, x2)
    of(x6, x1)
    of(x6, x5)
    forbid(subject: x5, object: x4)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r21
From: design-model-check#r302, reworded in request words (0.38.0).

```reading
While a requirement of a capability obliges an act that another requirement of the capability forbids and a comparison of the precondition of the requirement contradicts a comparison, when the person examines this specification, the specification service shall complete the request.
shall [x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: capability, x3: act, x4: requirement, x5: comparison, x6: precondition, x7: comparison]
    of(x1, x2)
    distinct(x4, x1)
    of(x4, x2)
    forbid(subject: x4, object: x3)
    oblige(subject: x1, object: x3)
    of(x6, x4)
    of(x5, x6)
    contradict(subject: x5, object: x7)
  when
    request(e1, specification.examine, subject: x8, object: x9)
  response
    complete(e2, subject: x10, object: x11)
```

## r22
From: design-model-check#r297, reworded in request words (0.38.0).

```reading
While a capability holds an order that contradicts an order, when the person examines this specification, the specification service shall return `L1`.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: agent `L1` (constant)]
  while [x1: capability, x2: order, x3: order]
    contradict(subject: x2, object: x3)
    in(x2, x1)
  when
    request(e1, specification.examine, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x7)
```

## r23
From: design-model-check#r310, reworded in request words (0.38.0).

```reading
While a sense of a term has a value order and another sense of the term has the value order and a requirement of a capability uses the term and `value-compare` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x7: thing `value-compare` (parameter), x11: agent the person (constant), x12: specification "the specification of this bounded context" (indexical), x13: service the specification service (constant), x14: agent `L1` (constant)]
  while [x1: sense, x2: term, x3: value order, x4: sense, x5: requirement, x6: capability, x8: act, x9: requirement, x10: trigger]
    of(x1, x2)
    of(x3, x1)
    distinct(x4, x1)
    of(x4, x2)
    of(x3, x4)
    of(x5, x6)
    use(subject: x5, object: x2)
    use(subject: x5, object: x7)
    oblige(subject: x5, object: x8)
    distinct(x9, x5)
    of(x9, x6)
    of(x10, x5)
    of(x10, x9)
    forbid(subject: x9, object: x8)
  when
    request(e1, specification.examine, subject: x11, object: x12)
  response
    return(e2, subject: x13, object: x14)
```

## r24
From: design-model-check#r314, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `holds-exactly` and `rc-object` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x3: thing `holds-exactly` (parameter), x4: thing `rc-object` (parameter), x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x5: act, x6: requirement, x7: trigger]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    oblige(subject: x1, object: x5)
    distinct(x6, x1)
    of(x6, x2)
    of(x7, x1)
    of(x7, x6)
    forbid(subject: x6, object: x5)
  when
    request(e1, specification.examine, subject: x8, object: x9)
  response
    return(e2, subject: x10, object: x11)
```

## r25
From: design-model-check#r315, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `nothing` and `rc-subject` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x3: thing `nothing` (parameter), x4: thing `rc-subject` (parameter), x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x5: act, x6: requirement, x7: trigger]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    oblige(subject: x1, object: x5)
    distinct(x6, x1)
    of(x6, x2)
    of(x7, x1)
    of(x7, x6)
    forbid(subject: x6, object: x5)
  when
    request(e1, specification.examine, subject: x8, object: x9)
  response
    return(e2, subject: x10, object: x11)
```

## r26
From: design-model-check#r316, reworded in request words (0.38.0).

```reading
While the precondition of a requirement of a capability uses `every` and `not-condition`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x4: thing `every` (parameter), x5: thing `not-condition` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    use(subject: x3, object: x5)
  when
    request(e1, specification.examine, subject: x6, object: x7)
    param(e1, capability, x2)
  response [x9: translation]
    of(x9, x1)
    return(e2, subject: x8, object: x9)
```

## r27
From: design-model-check#r321, reworded in request words (0.38.0).

```reading
While a requirement uses `nothing` and `rc-subject` and the requirement obliges an act and another requirement that forbids the act uses `holds-relation`, when the person examines this specification, the specification service shall complete the request.
shall [x2: thing `nothing` (parameter), x3: thing `rc-subject` (parameter), x6: thing `holds-relation` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x4: act, x5: requirement]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    forbid(subject: x5, object: x4)
    use(subject: x5, object: x6)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r28
From: design-model-check#r322, reworded in request words (0.38.0).

```reading
While a requirement uses `no-noun` and `holds-relation` and the requirement obliges an act and another requirement that forbids the act uses `holds-relation`, when the person examines this specification, the specification service shall complete the request.
shall [x2: thing `no-noun` (parameter), x3: thing `holds-relation` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x4: act, x5: requirement]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    forbid(subject: x5, object: x4)
    use(subject: x5, object: x3)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    complete(e2, subject: x8, object: x9)
```

## r29
From: design-model-check#r320, reworded in request words (0.38.0).

```reading
While a requirement uses `holds-relation` and `rc-subject` and the requirement obliges an act and another requirement that forbids the act uses `holds-relation`, when the person examines this specification, the specification service shall return `L1`.
shall [x2: thing `holds-relation` (parameter), x3: thing `rc-subject` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: agent `L1` (constant)]
  while [x1: requirement, x4: act, x5: requirement]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    forbid(subject: x5, object: x4)
    use(subject: x5, object: x2)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    return(e2, subject: x8, object: x9)
```

## r30
From: design-model-check#r323, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `holds-exactly` and `of-relation` and the requirement obliges an act and another requirement of the capability that has the trigger of the requirement forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x3: thing `holds-exactly` (parameter), x4: thing `of-relation` (parameter), x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x5: act, x6: requirement, x7: trigger]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    oblige(subject: x1, object: x5)
    distinct(x6, x1)
    of(x6, x2)
    of(x7, x1)
    of(x7, x6)
    forbid(subject: x6, object: x5)
  when
    request(e1, specification.examine, subject: x8, object: x9)
  response
    return(e2, subject: x10, object: x11)
```

## r31
From: design-model-check#r328, reworded in request words (0.38.0).

```reading
While a requirement uses `not-relative` and a code and the requirement forbids an act and another requirement obliges the act and the requirement uses `rc-whose` and the requirement does not use the code, when the person examines this specification, the specification service shall return `L1`.
shall [x2: thing `not-relative` (parameter), x6: thing `rc-whose` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: agent `L1` (constant)]
  while [x1: requirement, x3: code, x4: act, x5: requirement]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    forbid(subject: x1, object: x4)
    distinct(x5, x1)
    oblige(subject: x5, object: x4)
    use(subject: x5, object: x6)
    not
      use(subject: x5, object: x3)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r32
From: design-model-check#r329, reworded in request words (0.38.0).

```reading
While a requirement uses `not-relative` and a code and the requirement forbids an act and another requirement obliges the act and the requirement uses `rc-whose` and the code, when the person examines this specification, the specification service shall complete the request.
shall [x2: thing `not-relative` (parameter), x6: thing `rc-whose` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x3: code, x4: act, x5: requirement]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    forbid(subject: x1, object: x4)
    distinct(x5, x1)
    oblige(subject: x5, object: x4)
    use(subject: x5, object: x6)
    use(subject: x5, object: x3)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r33
From: b309 r33.

```reading
While the precondition of a requirement of a capability uses `holds-exactly` and `rc-subject`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x4: thing `holds-exactly` (parameter), x5: thing `rc-subject` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    use(subject: x3, object: x5)
  when
    request(e1, specification.examine, subject: x6, object: x7)
    param(e1, capability, x2)
  response [x9: translation]
    of(x9, x1)
    return(e2, subject: x8, object: x9)
```

## r34
From: b418 r34.

```reading
While a requirement uses `param-of` and the requirement obliges an act and another requirement that forbids the act has the trigger of the requirement, when the person examines this specification, the specification service shall return `L1`.
shall [x2: thing `param-of` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: agent `L1` (constant)]
  while [x1: requirement, x3: act, x4: requirement, x5: trigger]
    use(subject: x1, object: x2)
    oblige(subject: x1, object: x3)
    distinct(x4, x1)
    forbid(subject: x4, object: x3)
    of(x5, x4)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    return(e2, subject: x8, object: x9)
```

## r35
From: b544 r35.

```reading
While a term means an element and a requirement that uses the term obliges an act and another term means the element and another requirement that uses the term forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: agent `L1` (constant)]
  while [x1: term, x2: element, x3: requirement, x4: act, x5: term, x6: requirement]
    mean(subject: x1, object: x2)
    use(subject: x3, object: x1)
    oblige(subject: x3, object: x4)
    distinct(x5, x1)
    mean(subject: x5, object: x2)
    distinct(x6, x3)
    use(subject: x6, object: x5)
    forbid(subject: x6, object: x4)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r36
From: b543 r36.

```reading
While a requirement of a capability uses `response-request`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x3: thing `response-request` (parameter), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
  when
    request(e1, specification.examine, subject: x4, object: x5)
    param(e1, capability, x2)
  response [x7: translation]
    of(x7, x1)
    return(e2, subject: x6, object: x7)
```

## r37
From: b545 r37.

```reading
While a requirement has a trigger and the requirement uses `response-request` and an operation and another requirement that governs the operation has a consequence and a requirement that has the consequence has the trigger, when the person examines this specification, the specification service shall return `L8` and return every requirement that governs the operation.
shall [x3: thing `response-request` (parameter), x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: agent `L8` (constant)]
  while [x1: requirement, x2: trigger, x4: operation, x5: requirement, x6: consequence, x7: requirement]
    of(x2, x1)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    distinct(x5, x1)
    govern(subject: x5, object: x4)
    of(x6, x5)
    of(x6, x7)
    of(x2, x7)
  when
    request(e1, specification.examine, subject: x8, object: x9)
  response
    return(e2, subject: x10, object: x11)
    every [x12: requirement]
      govern(subject: x12, object: x4)
      scope
        return(e3, subject: x10, object: x12)
```

## r38
From: b545 r38.

```reading
While a requirement governs an operation and the requirement has a consequence and a requirement whose trigger uses the consequence has a consequence and a requirement that uses `response-request` and the operation has a trigger and a requirement that has the consequence has the trigger, when the person examines this specification, the specification service shall return `L8`.
shall [x8: thing `response-request` (parameter), x11: agent the person (constant), x12: specification "the specification of this bounded context" (indexical), x13: service the specification service (constant), x14: agent `L8` (constant)]
  while [x1: requirement, x2: operation, x3: consequence, x4: requirement, x5: trigger, x6: consequence, x7: requirement, x9: trigger, x10: requirement]
    govern(subject: x1, object: x2)
    of(x3, x1)
    of(x5, x4)
    use(subject: x5, object: x3)
    of(x6, x4)
    use(subject: x7, object: x8)
    use(subject: x7, object: x2)
    of(x9, x7)
    of(x6, x10)
    of(x9, x10)
  when
    request(e1, specification.examine, subject: x11, object: x12)
  response
    return(e2, subject: x13, object: x14)
```

## r39
From: b545 r39.

```reading
While a requirement has a trigger and the requirement obliges an act and the requirement uses `response-request` and a code and another requirement that has the trigger forbids the act and the requirement does not use the code, when the person examines this specification, the specification service shall complete the request.
shall [x4: thing `response-request` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: trigger, x3: act, x5: code, x6: requirement]
    of(x2, x1)
    oblige(subject: x1, object: x3)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    distinct(x6, x1)
    of(x2, x6)
    forbid(subject: x6, object: x3)
    not
      use(subject: x6, object: x5)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r40
From: b571 r40.

```reading
While a requirement has a trigger and the requirement obliges an act and the requirement uses `response-request` and a code and another requirement that has the trigger forbids the act and the requirement uses no code, when the person examines this specification, the specification service shall return `L1`.
shall [x4: thing `response-request` (parameter), x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: agent `L1` (constant)]
  while [x1: requirement, x2: trigger, x3: act, x5: code, x6: requirement]
    of(x2, x1)
    oblige(subject: x1, object: x3)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    distinct(x6, x1)
    of(x2, x6)
    forbid(subject: x6, object: x3)
    not [x7: code]
      use(subject: x6, object: x7)
  when
    request(e1, specification.examine, subject: x8, object: x9)
  response
    return(e2, subject: x10, object: x11)
```

## r41
From: b579 r41.

```reading
While a requirement has a trigger and the requirement obliges an act and the requirement uses `count` and an operation and another requirement that has the trigger forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x4: thing `count` (constant), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: agent `L1` (constant)]
  while [x1: requirement, x2: trigger, x3: act, x5: operation, x6: requirement]
    of(x2, x1)
    oblige(subject: x1, object: x3)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    distinct(x6, x1)
    of(x2, x6)
    forbid(subject: x6, object: x3)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r42
From: b579 r42.

```reading
While a requirement has a trigger and the requirement obliges an act and another requirement that has the trigger does not allow the act and the requirement uses `only` and an operation, when the person examines this specification, the specification service shall return `L1`.
shall [x5: thing `only` (constant), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: agent `L1` (constant)]
  while [x1: requirement, x2: trigger, x3: act, x4: requirement, x6: operation]
    of(x2, x1)
    oblige(subject: x1, object: x3)
    distinct(x4, x1)
    of(x2, x4)
    not
      allow(subject: x4, object: x3)
    use(subject: x4, object: x5)
    use(subject: x4, object: x6)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r43
From: b569 r43.

```reading
While a requirement that has a requester uses `response-request` and an operation and another requirement that has a different requester governs the operation, when the person examines this specification, the specification service shall return `no findings`.
shall [x3: thing `response-request` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: text `no findings` (constant)]
  while [x1: requirement, x2: requester, x4: operation, x5: requirement, x6: requester]
    of(x2, x1)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    distinct(x5, x1)
    distinct(x6, x2)
    of(x6, x5)
    govern(subject: x5, object: x4)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r44
From: b724 r44.

```reading
While a requirement of a capability uses `reply-trigger`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x3: thing `reply-trigger` (parameter), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
  when
    request(e1, specification.examine, subject: x4, object: x5)
    param(e1, capability, x2)
  response [x7: translation]
    of(x7, x1)
    return(e2, subject: x6, object: x7)
```

## r45
From: b742 r45.

```reading
While a requirement has a trigger and the requirement has a consequence and another requirement that has the trigger uses `response-request` and `oblique-role`, when the person explains the requirement, the language service shall return the requirement and the consequence.
shall [x5: thing `response-request` (parameter), x6: thing `oblique-role` (parameter), x7: agent the person (constant), x8: service the language service (constant)]
  while [x1: requirement, x2: trigger, x3: consequence, x4: requirement]
    of(x2, x1)
    of(x3, x1)
    distinct(x4, x1)
    of(x2, x4)
    use(subject: x4, object: x5)
    use(subject: x4, object: x6)
  when
    request(e1, language.explain, subject: x7, object: x4)
  response
    return(e2, subject: x8, object: x4)
    return(e3, subject: x8, object: x3)
```

## r46
From: b751 r46.

```reading
While a requirement has a trigger and the requirement has a consequence and another requirement that has the trigger uses `response-request` and `oblique-role` and a term has a frame that has a preposition and the term has another frame that has another preposition, when the person explains the requirement, the language service shall return the requirement and the consequence.
shall [x5: thing `response-request` (parameter), x6: thing `oblique-role` (parameter), x12: agent the person (constant), x13: service the language service (constant)]
  while [x1: requirement, x2: trigger, x3: consequence, x4: requirement, x7: term, x8: frame, x9: preposition, x10: frame, x11: preposition]
    of(x2, x1)
    of(x3, x1)
    distinct(x4, x1)
    of(x2, x4)
    use(subject: x4, object: x5)
    use(subject: x4, object: x6)
    of(x9, x8)
    of(x8, x7)
    distinct(x10, x8)
    distinct(x11, x9)
    of(x11, x10)
    of(x10, x7)
  when
    request(e1, language.explain, subject: x12, object: x4)
  response
    return(e2, subject: x13, object: x4)
    return(e3, subject: x13, object: x3)
```

## r47
From: b756 r47.

```reading
While a requirement has a trigger and the requirement has a consequence and another requirement that has the trigger uses `response-request` and `oblique-role` and a term has a frame that has a preposition and the term has another frame that has the preposition, when the person explains the requirement, the language service shall return the requirement and the consequence.
shall [x5: thing `response-request` (parameter), x6: thing `oblique-role` (parameter), x11: agent the person (constant), x12: service the language service (constant)]
  while [x1: requirement, x2: trigger, x3: consequence, x4: requirement, x7: term, x8: frame, x9: preposition, x10: frame]
    of(x2, x1)
    of(x3, x1)
    distinct(x4, x1)
    of(x2, x4)
    use(subject: x4, object: x5)
    use(subject: x4, object: x6)
    of(x9, x8)
    of(x8, x7)
    distinct(x10, x8)
    of(x9, x10)
    of(x10, x7)
  when
    request(e1, language.explain, subject: x11, object: x4)
  response
    return(e2, subject: x12, object: x4)
    return(e3, subject: x12, object: x3)
```

## r48
From: b187 r48.

```reading
While the cardinality of a relation is `many` and a requirement that uses the relation and a code obliges an act and another requirement that uses the relation and another code forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: agent `L1` (constant)]
  while [x1: relation, x2: requirement, x3: code, x4: act, x5: requirement, x6: code]
    cardinality(x1) = `many`
    use(subject: x2, object: x1)
    use(subject: x2, object: x3)
    oblige(subject: x2, object: x4)
    distinct(x5, x2)
    use(subject: x5, object: x1)
    distinct(x6, x3)
    use(subject: x5, object: x6)
    forbid(subject: x5, object: x4)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r49
From: b187 r49.

```reading
While the cardinality of a relation is `one` and a requirement that uses the relation and a code obliges an act and another requirement that uses the relation and another code forbids the act, when the person examines this specification, the specification service shall complete the request.
shall [x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: relation, x2: requirement, x3: code, x4: act, x5: requirement, x6: code]
    cardinality(x1) = `one`
    use(subject: x2, object: x1)
    use(subject: x2, object: x3)
    oblige(subject: x2, object: x4)
    distinct(x5, x2)
    use(subject: x5, object: x1)
    distinct(x6, x3)
    use(subject: x5, object: x6)
    forbid(subject: x5, object: x4)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r50
From: b233 r50.

```reading
While a requirement of a capability obliges an act and a count in the precondition of the requirement contradicts a count in the precondition of another requirement of the capability and the requirement forbids the act, when the person examines this specification, the specification service shall complete the request.
shall [x9: agent the person (constant), x10: specification "the specification of this bounded context" (indexical), x11: service the specification service (constant), x12: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: capability, x3: act, x4: count, x5: precondition, x6: count, x7: requirement, x8: precondition]
    of(x1, x2)
    oblige(subject: x1, object: x3)
    of(x5, x1)
    in(x4, x5)
    distinct(x7, x1)
    of(x7, x2)
    of(x8, x7)
    in(x6, x8)
    contradict(subject: x4, object: x6)
    forbid(subject: x7, object: x3)
  when
    request(e1, specification.examine, subject: x9, object: x10)
  response
    complete(e2, subject: x11, object: x12)
```

## r52
From: b319 r52.

```reading
While the precondition of a requirement of a capability uses `every` and `value-compare`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x4: thing `every` (parameter), x5: thing `value-compare` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    use(subject: x3, object: x5)
  when
    request(e1, specification.examine, subject: x6, object: x7)
    param(e1, capability, x2)
  response [x9: translation]
    of(x9, x1)
    return(e2, subject: x8, object: x9)
```

## r53
From: b192 r53.

```reading
While a requirement has a trigger and the requirement obliges an act and another requirement that has the trigger has a zero count, when the person examines this specification, the specification service shall return `L1`.
shall [x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: agent `L1` (constant)]
  while [x1: requirement, x2: trigger, x3: act, x4: requirement, x5: zero count]
    of(x2, x1)
    oblige(subject: x1, object: x3)
    distinct(x4, x1)
    of(x2, x4)
    of(x5, x4)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    return(e2, subject: x8, object: x9)
```

## r54
From: b192 r54.

```reading
While a requirement permits an act and the requirement uses `count` and the requirement has no zero count and another requirement forbids the act, when the person examines this specification, the specification service shall return `L7`.
shall [x3: thing `count` (constant), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: agent `L7` (constant)]
  while [x1: requirement, x2: act, x5: requirement]
    permit#2(subject: x1, object: x2)
    use(subject: x1, object: x3)
    not [x4: zero count]
      of(x4, x1)
    distinct(x5, x1)
    forbid(subject: x5, object: x2)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    return(e2, subject: x8, object: x9)
```

## r55
From: b192 r55.

```reading
While a requirement of a capability uses `one` and the capability holds a count that contradicts a count, when the person examines this specification, the specification service shall return `L1`.
shall [x3: thing `one` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x4: count, x5: count]
    of(x1, x2)
    use(subject: x1, object: x3)
    contradict(subject: x4, object: x5)
    in(x4, x2)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    return(e2, subject: x8, object: x9)
```

## r56
From: i1229 r56.

```reading
While a requirement that uses `reply-reason` has a trigger and the requirement obliges an act and another requirement that has the trigger forbids the act, when the person examines this specification, the specification service shall return `L1`.
shall [x2: thing `reply-reason` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: agent `L1` (constant)]
  while [x1: requirement, x3: trigger, x4: act, x5: requirement]
    use(subject: x1, object: x2)
    of(x3, x1)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    of(x3, x5)
    forbid(subject: x5, object: x4)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    return(e2, subject: x8, object: x9)
```

## r57
From: i1229 r57.

```reading
While a requirement that uses `reply-reason` has a replied reason and the requirement obliges an act and another requirement that has a different replied reason forbids the act, when the person examines this specification, the specification service shall return `no findings`.
shall [x2: thing `reply-reason` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: text `no findings` (constant)]
  while [x1: requirement, x3: replied reason, x4: act, x5: requirement, x6: replied reason]
    use(subject: x1, object: x2)
    of(x3, x1)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    distinct(x6, x3)
    of(x6, x5)
    forbid(subject: x5, object: x4)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    return(e2, subject: x9, object: x10)
```

## r58
From: i1298 r58.

```reading
While a requirement of a capability precludes another requirement of the capability, when the person examines this specification, the specification service shall return `L1` and return the requirement and every requirement that precludes the requirement.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x3: requirement]
    of(x1, x2)
    distinct(x3, x1)
    of(x3, x2)
    preclude(subject: x1, object: x3)
  when
    request(e1, specification.examine, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x7)
    return(e3, subject: x6, object: x3)
    every [x8: requirement]
      preclude(subject: x8, object: x3)
      scope
        return(e4, subject: x6, object: x8)
```

## r59
Retires: r5. From: i1298 r59.

```reading
While a requirement of a capability overrides another requirement of the capability, when the person examines this specification, the specification service shall return the requirement and every requirement that overrides the requirement and complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: capability, x3: requirement]
    of(x1, x2)
    distinct(x3, x1)
    of(x3, x2)
    override(subject: x1, object: x3)
  when
    request(e1, specification.examine, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x3)
    every [x7: requirement]
      override(subject: x7, object: x3)
      scope
        return(e3, subject: x6, object: x7)
    complete(e4, subject: x6, object: x8)
```

## r60
From: i1344 r60.

```reading
While a requirement of a capability uses `fan-out-request` and `rc-whose-and`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x3: thing `fan-out-request` (parameter), x4: thing `rc-whose-and` (parameter), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when
    request(e1, specification.examine, subject: x5, object: x6)
    param(e1, capability, x2)
  response [x8: translation]
    of(x8, x1)
    return(e2, subject: x7, object: x8)
```

## r61
Retires: r51. From: b542 r61.

```reading
While a requirement of a capability uses `always-never`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x3: thing `always-never` (parameter), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
  when
    request(e1, specification.examine, subject: x4, object: x5)
    param(e1, capability, x2)
  response [x7: translation]
    of(x7, x1)
    return(e2, subject: x6, object: x7)
```

## r62
From: b542 r62.

```reading
While a universal condition uses `always-never`, when the person examines this specification, the specification service shall return a translation of the universal condition.
shall [x2: thing `always-never` (parameter), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant)]
  while [x1: universal condition]
    use(subject: x1, object: x2)
  when
    request(e1, specification.examine, subject: x3, object: x4)
  response [x6: translation]
    of(x6, x1)
    return(e2, subject: x5, object: x6)
```

## r63
From: b542 r63.

```reading
While a requirement has a trigger and the requirement has a joint precondition and the requirement obliges an act and another requirement that has the trigger forbids the act and the requirement has the joint precondition and an invariant rules out the joint precondition, when the person examines this specification, the specification service shall complete the request.
shall [x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: trigger, x3: joint precondition, x4: act, x5: requirement, x6: invariant]
    of(x2, x1)
    of(x3, x1)
    oblige(subject: x1, object: x4)
    distinct(x5, x1)
    of(x2, x5)
    forbid(subject: x5, object: x4)
    of(x3, x5)
    rule out(subject: x6, object: x3)
  when
    request(e1, specification.examine, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r64
From: b542 r64.

```reading
While this specification holds an invariant and a requirement has a trigger and the requirement has a joint precondition and the requirement obliges an act and another requirement that has the trigger forbids the act and the requirement has the joint precondition and no invariant rules out the joint precondition, when the person examines this specification, the specification service shall return `L1`.
shall [x1: specification "the specification of this bounded context" (indexical), x9: agent the person (constant), x10: service the specification service (constant), x11: agent `L1` (constant)]
  while [x2: invariant, x3: requirement, x4: trigger, x5: joint precondition, x6: act, x7: requirement]
    in(x2, x1)
    of(x4, x3)
    of(x5, x3)
    oblige(subject: x3, object: x6)
    distinct(x7, x3)
    of(x4, x7)
    forbid(subject: x7, object: x6)
    of(x5, x7)
    not [x8: invariant]
      rule out(subject: x8, object: x5)
  when
    request(e1, specification.examine, subject: x9, object: x1)
  response
    return(e2, subject: x10, object: x11)
```

## r65
From: b542 r65.

```reading
While an invariant rules out the precondition of a requirement and the requirement has a trigger and the requirement has a joint precondition and the requirement obliges an act and another requirement that has the trigger forbids the act and the requirement has the joint precondition and no invariant rules out the joint precondition, when the person examines this specification, the specification service shall return `L1`.
shall [x9: agent the person (constant), x10: specification "the specification of this bounded context" (indexical), x11: service the specification service (constant), x12: agent `L1` (constant)]
  while [x1: invariant, x2: requirement, x3: precondition, x4: trigger, x5: joint precondition, x6: act, x7: requirement]
    of(x3, x2)
    rule out(subject: x1, object: x3)
    of(x4, x2)
    of(x5, x2)
    oblige(subject: x2, object: x6)
    distinct(x7, x2)
    of(x4, x7)
    forbid(subject: x7, object: x6)
    of(x5, x7)
    not [x8: invariant]
      rule out(subject: x8, object: x5)
  when
    request(e1, specification.examine, subject: x9, object: x10)
  response
    return(e2, subject: x11, object: x12)
```

## r66
From: b542 r66.

```reading
While an invariant contradicts another invariant, when the person examines this specification, the specification service shall return `L1` and return the invariant and every invariant that contradicts the invariant.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: agent `L1` (constant)]
  while [x1: invariant, x2: invariant]
    distinct(x2, x1)
    contradict#2(subject: x1, object: x2)
  when
    request(e1, specification.examine, subject: x3, object: x4)
  response
    return(e2, subject: x5, object: x6)
    return(e3, subject: x5, object: x2)
    every [x7: invariant]
      contradict#2(subject: x7, object: x2)
      scope
        return(e4, subject: x5, object: x7)
```

## r67
From: i1635 r67.

```reading
While a requirement of a capability uses `every` and `and-response` and the requirement obliges an act and the requirement forbids the act, when the person examines this specification, the specification service shall return `L1` and return the requirement.
shall [x3: thing `every` (parameter), x4: thing `and-response` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: agent `L1` (constant)]
  while [x1: requirement, x2: capability, x5: act]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    oblige(subject: x1, object: x5)
    forbid(subject: x1, object: x5)
  when
    request(e1, specification.examine, subject: x6, object: x7)
  response
    return(e2, subject: x8, object: x9)
    return(e3, subject: x8, object: x1)
```

## r68
From: i1635 r68.

```reading
While a requirement of a capability repeats a restriction, when the person examines this specification, the specification service shall return `L2`, the requirement and a finding that uses `holds-exactly` and complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: agent `L2` (constant), x9: thing `holds-exactly` (parameter), x10: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: capability, x3: restriction]
    of(x1, x2)
    repeat#2(subject: x1, object: x3)
  when
    request(e1, specification.examine, subject: x4, object: x5)
  response [x8: finding]
    return(e2, subject: x6, object: x7)
    return(e3, subject: x6, object: x1)
    use(subject: x8, object: x9)
    return(e4, subject: x6, object: x8)
    complete(e5, subject: x6, object: x10)
```

## r69
From: i1636 r69.

```reading
While a requirement of a capability uses `holds-exactly`, `rc-object` and `rc-whose`, when the person examines this specification with the capability, the specification service shall return a translation of the requirement.
shall [x3: thing `holds-exactly` (parameter), x4: thing `rc-object` (parameter), x5: thing `rc-whose` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when
    request(e1, specification.examine, subject: x6, object: x7)
    param(e1, capability, x2)
  response [x9: translation]
    of(x9, x1)
    return(e2, subject: x8, object: x9)
```

## r70
From: i1810 r70.

```reading
While a requirement of a capability has a self-relation, when the person examines this specification, the specification service shall return the requirement and every self-relation of the requirement and complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: capability, x3: self-relation]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, specification.examine, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x1)
    every [x7: self-relation]
      of(x7, x1)
      scope
        return(e3, subject: x6, object: x7)
    complete(e4, subject: x6, object: x8)
```

## r71
From: i1810 r71.

```reading
While a requirement of a capability has a self-comparison, when the person examines this specification, the specification service shall return the requirement and every self-comparison of the requirement and complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: capability, x3: self-comparison]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, specification.examine, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x1)
    every [x7: self-comparison]
      of(x7, x1)
      scope
        return(e3, subject: x6, object: x7)
    complete(e4, subject: x6, object: x8)
```

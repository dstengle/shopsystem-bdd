# scenarios: every live line with its intended reading (the domain contract, 0.38.0)

## r4
From: feature-file-tools#r109, reworded in request words (0.38.0).

```reading
While the language of a capability is `codified-2`, when the person generates the feature of the capability, the scenarios service shall not keep a step that a universal condition entails.
shall [x2: agent the person (constant), x4: service the scenarios service (constant)]
  while [x1: capability]
    language(x1) = `codified-2`
  when [x3: feature]
    of(x3, x1)
    request(e1, scenarios.generate, subject: x2, object: x3)
  response
    not [x5: step, x6: universal condition]
      entail(subject: x6, object: x5)
      keep(e2, subject: x4, object: x5)
```

## r5
From: feature-file-tools#r110, reworded in request words (0.38.0).

```reading
While the group of a capability is `service` and the language of the capability is `codified-2`, when the person generates the feature of the capability, the scenarios service shall keep the feature of the capability and return the feature.
shall [x2: agent the person (constant), x4: service the scenarios service (constant)]
  while [x1: capability]
    group(x1) = `service`
    language(x1) = `codified-2`
  when [x3: feature]
    of(x3, x1)
    request(e1, scenarios.generate, subject: x2, object: x3)
  response
    keep(e2, subject: x4, object: x3)
    return(e3, subject: x4, object: x3)
```

## r6
From: feature-file-tools#r111, reworded in request words (0.38.0).

```reading
While an act of a requirement of a capability brings in a referent, when the person generates the feature of the capability, the scenarios service shall keep a description of the referent that follows the act and not keep a description of the referent that precedes the act.
shall [x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: act, x2: requirement, x3: capability, x4: referent]
    of(x2, x3)
    of(x1, x2)
    bring in(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x3)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: description]
    of(x8, x4)
    follow#3(subject: x8, object: x1)
    keep(e2, subject: x7, object: x8)
    not [x9: description]
      of(x9, x4)
      precede#2(subject: x9, object: x1)
      keep(e3, subject: x7, object: x9)
```

## r7
From: feature-file-tools#r113, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `only` and the requirement uses `holds-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario that uses `only`.
shall [x3: thing `only` (constant), x4: thing `holds-relation` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario]
    use(subject: x8, object: x3)
    keep(e2, subject: x7, object: x8)
```

## r8
From: feature-file-tools#r112, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `count` and the requirement uses `holds-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario that uses `count`.
shall [x3: thing `count` (constant), x4: thing `holds-relation` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario]
    use(subject: x8, object: x3)
    keep(e2, subject: x7, object: x8)
```

## r15
From: feature-file-tools#r120, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `holds-exactly`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.
shall [x3: thing `holds-exactly` (parameter), x4: agent the person (constant), x6: service the scenarios service (constant), x9: thing `not-condition` (parameter)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
  when [x5: feature]
    of(x5, x2)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response [x7: scenario, x8: step]
    of(x8, x7)
    use(subject: x8, object: x9)
    keep(e2, subject: x6, object: x7)
```

## r16
From: feature-file-tools#r121, reworded in request words (0.38.0).

```reading
While the precondition of a requirement of a capability uses `nothing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `nothing`.
shall [x4: thing `nothing` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: step]
    of(x9, x8)
    use(subject: x9, object: x4)
    keep(e2, subject: x7, object: x8)
```

## r20
From: feature-file-tools#r125, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `holds-exactly` and `rc-object`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.
shall [x3: thing `holds-exactly` (parameter), x4: thing `rc-object` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant), x10: thing `not-condition` (parameter)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: step]
    of(x9, x8)
    use(subject: x9, object: x10)
    keep(e2, subject: x7, object: x8)
```

## r21
From: feature-file-tools#r126, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `nothing` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `nothing`.
shall [x3: thing `nothing` (parameter), x4: thing `rc-subject` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: step]
    of(x9, x8)
    use(subject: x9, object: x3)
    keep(e2, subject: x7, object: x8)
```

## r30
From: feature-file-tools#r135, reworded in request words (0.38.0).

```reading
While a requirement of a capability uses `holds-exactly` and `of-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.
shall [x3: thing `holds-exactly` (parameter), x4: thing `of-relation` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant), x10: thing `not-condition` (parameter)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: step]
    of(x9, x8)
    use(subject: x9, object: x10)
    keep(e2, subject: x7, object: x8)
```

## r31
From: b309 r31.

```reading
While the precondition of a requirement of a capability uses `holds-exactly`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.
shall [x4: thing `holds-exactly` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant), x10: thing `not-condition` (parameter)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: step]
    of(x9, x8)
    use(subject: x9, object: x10)
    keep(e2, subject: x7, object: x8)
```

## r32
From: b309 r32.

```reading
While the precondition of a requirement of a capability uses `holds-exactly` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.
shall [x4: thing `holds-exactly` (parameter), x5: thing `rc-subject` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant), x11: thing `not-condition` (parameter)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    use(subject: x3, object: x5)
  when [x7: feature]
    of(x7, x2)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario, x10: step]
    of(x10, x9)
    use(subject: x10, object: x11)
    keep(e2, subject: x8, object: x9)
```

## r52
From: b171 r52.

```reading
While a term has no part of speech, if the person generates the feature of a capability, then the scenarios service shall refuse the request and name the term, `(verb, state)` and `(verb, action)`.
shall [x2: agent the person (constant), x5: service the scenarios service (constant), x6: request "the request the trigger makes" (indexical), x7: thing `(verb, state)` (parameter), x8: thing `(verb, action)` (parameter)]
  while [x1: term]
    part of speech(x1) = none
  if [x3: capability, x4: feature]
    of(x4, x3)
    request(e1, scenarios.generate, subject: x2, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    name(e4, subject: x5, object: x7)
    name(e5, subject: x5, object: x8)
```

## r53
From: i1437 r53.

```reading
While a step of a feature has a handler and a workspace holds the feature and the workspace holds the handler and the base checkout holds no handler, when the person audits the feature, the scenarios service shall complete the request.
shall [x5: base checkout "the working tree the request is made in" (indexical), x7: agent the person (constant), x8: service the scenarios service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: step, x2: feature, x3: handler, x4: workspace]
    of(x1, x2)
    of(x3, x1)
    in(x2, x4)
    in(x3, x4)
    not [x6: handler]
      in(x6, x5)
  when
    request(e1, scenarios.audit, subject: x7, object: x2)
  response
    complete(e2, subject: x8, object: x9)
```

## r54
From: i1502 r54.

```reading
While no step vocabulary exists, if the person audits a feature, then the scenarios service shall refuse the request and name this bounded context and the `bounded context with no step vocabulary` reason.
shall [x2: agent the person (constant), x4: service the scenarios service (constant), x5: request "the request the trigger makes" (indexical), x6: bounded context "the bounded context the request is made in" (indexical), x7: reason `bounded context with no step vocabulary` (parameter)]
  while
    not [x1: step vocabulary]
      exists(x1)
  if [x3: feature]
    request(e1, scenarios.audit, subject: x2, object: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x6)
    name(e4, subject: x4, object: x7)
```

## r55
Retires: r2. From: i1502 r55.

```reading
While a step of a feature has no handler and a step vocabulary exists, if the person audits the feature, then the scenarios service shall fail the check, name the step, name the feature and change no file.
shall [x5: agent the person (constant), x6: service the scenarios service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: step, x2: feature, x4: step vocabulary]
    of(x1, x2)
    not [x3: handler]
      of(x3, x1)
    exists(x4)
  if
    request(e1, scenarios.audit, subject: x5, object: x2)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    name(e4, subject: x6, object: x2)
    not [x8: file]
      change(e5, subject: x6, object: x8)
```

## r57
From: i1636 r57.

```reading
While a requirement of a capability uses `holds-exactly`, `rc-object` and `rc-whose`, when the person generates the feature of the capability, the scenarios service shall keep a scenario whose step uses `not-condition`.
shall [x3: thing `holds-exactly` (parameter), x4: thing `rc-object` (parameter), x5: thing `rc-whose` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant), x11: thing `not-condition` (parameter)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when [x7: feature]
    of(x7, x2)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario, x10: step]
    of(x10, x9)
    use(subject: x10, object: x11)
    keep(e2, subject: x8, object: x9)
```

## r62
Retires: r1. From: i1777 r62.

```reading
While the feature of a capability has a scenario that no requirement has, if the person generates the feature of the capability with the audit, then the scenarios service shall fail the check, name the feature and change no file.
shall [x5: agent the person (constant), x6: service the scenarios service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: capability, x2: feature, x3: scenario]
    of(x2, x1)
    not [x4: requirement]
      of(x3, x4)
    of(x3, x2)
  if
    request(e1, scenarios.generate, subject: x5, object: x2)
    param(e1, audit, on)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    not [x8: file]
      change(e4, subject: x6, object: x8)
```

## r63
Retires: r3. From: i1777 r63.

```reading
While the language of a capability is `codified-2` and every requirement of the capability conforms to the language reference and every requirement of the capability uses the `shall` construct, when the person generates the feature of the capability, the scenarios service shall keep the scenario of every requirement of the capability.
shall [x3: artifact the language reference (constant), x5: construct `shall` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: capability]
    language(x1) = `codified-2`
    every [x2: requirement]
      of(x2, x1)
      scope
        conforms(x2, x3)
    every [x4: requirement]
      of(x4, x1)
      scope
        use(subject: x4, object: x5)
  when [x7: feature]
    of(x7, x1)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response
    every [x9: requirement]
      of(x9, x1)
      scope [x10: scenario]
        of(x10, x9)
        keep(e2, subject: x8, object: x10)
```

## r64
Retires: r9. From: i1777 r64.

```reading
While a requirement of a capability uses `every` and the requirement has a restriction, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example.
shall [x3: thing `every` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x4: restriction]
    of(x1, x2)
    use(subject: x1, object: x3)
    of(x4, x1)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: counter-example]
    of(x8, x1)
    of(x9, x8)
    keep(e2, subject: x7, object: x8)
```

## r65
Retires: r10. From: i1777 r65.

```reading
While a requirement of a capability uses `only` and the requirement has a restriction, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example and not keep a step that asserts an act that the requirement allows.
shall [x3: thing `only` (constant), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x4: restriction]
    of(x1, x2)
    use(subject: x1, object: x3)
    of(x4, x1)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: counter-example]
    of(x8, x1)
    of(x9, x8)
    keep(e2, subject: x7, object: x8)
    not [x10: step, x11: act]
      allow(subject: x1, object: x11)
      assert(subject: x10, object: x11)
      keep(e3, subject: x7, object: x10)
```

## r66
Retires: r11. From: i1777 r66.

```reading
While a requirement of a capability has an upper bound, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example.
shall [x4: agent the person (constant), x6: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x3: upper bound]
    of(x1, x2)
    of(x3, x1)
  when [x5: feature]
    of(x5, x2)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response [x7: scenario, x8: counter-example]
    of(x7, x1)
    of(x8, x7)
    keep(e2, subject: x6, object: x7)
```

## r67
Retires: r12. From: i1777 r67.

```reading
While the precondition of a requirement of a capability uses `every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that satisfies the precondition.
shall [x4: thing `every` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario]
    of(x8, x1)
    satisfy(subject: x8, object: x3)
    keep(e2, subject: x7, object: x8)
```

## r68
Retires: r13. From: i1777 r68.

```reading
While the precondition of a requirement of a capability holds a count, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has the boundary of the count.
shall [x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x3: precondition, x4: count]
    of(x1, x2)
    of(x3, x1)
    in(x4, x3)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: boundary]
    of(x8, x1)
    of(x9, x4)
    of(x9, x8)
    keep(e2, subject: x7, object: x8)
```

## r69
Retires: r17. From: i1777 r69.

```reading
While a requirement of a capability uses an order, when the person generates the feature of the capability, the scenarios service shall keep a scenario that has an order counter-example.
shall [x4: agent the person (constant), x6: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x3: order]
    of(x1, x2)
    use(subject: x1, object: x3)
  when [x5: feature]
    of(x5, x2)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response [x7: scenario, x8: order counter-example]
    of(x8, x7)
    keep(e2, subject: x6, object: x7)
```

## r70
Retires: r18. From: i1777 r70.

```reading
While a term has two senses and a requirement of a capability uses the term and `order-by`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.
shall [x6: thing `order-by` (parameter), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: term, x2: sense, x3: sense, x4: requirement, x5: capability]
    of(x2, x1)
    distinct(x3, x2)
    of(x3, x1)
    of(x4, x5)
    use(subject: x4, object: x1)
    use(subject: x4, object: x6)
  when [x8: feature]
    of(x8, x5)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: scenario, x11: order counter-example]
    of(x10, x4)
    of(x11, x10)
    keep(e2, subject: x9, object: x10)
```

## r71
Retires: r19. From: i1777 r71.

```reading
While a term has two senses and a requirement of a capability uses the term and `order-by-every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.
shall [x6: thing `order-by-every` (parameter), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: term, x2: sense, x3: sense, x4: requirement, x5: capability]
    of(x2, x1)
    distinct(x3, x2)
    of(x3, x1)
    of(x4, x5)
    use(subject: x4, object: x1)
    use(subject: x4, object: x6)
  when [x8: feature]
    of(x8, x5)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: scenario, x11: order counter-example]
    of(x10, x4)
    of(x11, x10)
    keep(e2, subject: x9, object: x10)
```

## r72
Retires: r22. From: i1777 r72.

```reading
While a requirement of a capability uses `order-by` and the requirement uses a verb that has no frame that takes `thing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.
shall [x3: thing `order-by` (parameter), x6: noun phrase `thing` (constant), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x4: verb]
    of(x1, x2)
    use(subject: x1, object: x3)
    not [x5: frame]
      take(subject: x5, object: x6)
      of(x5, x4)
    use(subject: x1, object: x4)
  when [x8: feature]
    of(x8, x2)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: scenario, x11: order counter-example]
    of(x10, x1)
    of(x11, x10)
    keep(e2, subject: x9, object: x10)
```

## r73
Retires: r23. From: i1777 r73.

```reading
While a requirement of a capability uses `no-noun` and `holds-relation` and the precondition of the requirement does not use `no-noun`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example.
shall [x3: thing `no-noun` (parameter), x4: thing `holds-relation` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x5: precondition]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    of(x5, x1)
    not
      use(subject: x5, object: x3)
  when [x7: feature]
    of(x7, x2)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario, x10: counter-example]
    of(x9, x1)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r74
Retires: r24. From: i1777 r74.

```reading
While the precondition of a requirement of a capability uses `every` and `not-condition`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that satisfies the precondition.
shall [x4: thing `every` (parameter), x5: thing `not-condition` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    use(subject: x3, object: x5)
  when [x7: feature]
    of(x7, x2)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario]
    of(x9, x1)
    satisfy(subject: x9, object: x3)
    keep(e2, subject: x8, object: x9)
```

## r75
Retires: r25. From: i1777 r75.

```reading
While a requirement of a capability uses `order-by-every` and the requirement uses a verb that has no frame that takes `thing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.
shall [x3: thing `order-by-every` (parameter), x6: noun phrase `thing` (constant), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x4: verb]
    of(x1, x2)
    use(subject: x1, object: x3)
    not [x5: frame]
      take(subject: x5, object: x6)
      of(x5, x4)
    use(subject: x1, object: x4)
  when [x8: feature]
    of(x8, x2)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: scenario, x11: order counter-example]
    of(x10, x1)
    of(x11, x10)
    keep(e2, subject: x9, object: x10)
```

## r76
Retires: r28. From: i1777 r76.

```reading
While a requirement of a capability uses `order-by-every` and `of-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has an order counter-example.
shall [x3: thing `order-by-every` (parameter), x4: thing `of-relation` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: order counter-example]
    of(x8, x1)
    of(x9, x8)
    keep(e2, subject: x7, object: x8)
```

## r77
Retires: r29. From: i1777 r77.

```reading
While a requirement of a capability uses `count` and `holds-relation` and the requirement has an upper bound, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example.
shall [x3: thing `count` (constant), x4: thing `holds-relation` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x5: upper bound]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    of(x5, x1)
  when [x7: feature]
    of(x7, x2)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario, x10: counter-example]
    of(x9, x1)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r78
Retires: r36. From: i1777 r78.

```reading
While a requirement of a capability uses `param-of`, when the person generates the feature of the capability, the scenarios service shall keep a given step that mentions a code and keep a when step that mentions the code.
shall [x3: thing `param-of` (parameter), x4: agent the person (constant), x6: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
  when [x5: feature]
    of(x5, x2)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response [x7: given step, x8: code, x9: when step]
    mention(subject: x7, object: x8)
    keep(e2, subject: x6, object: x7)
    mention(subject: x9, object: x8)
    keep(e3, subject: x6, object: x9)
```

## r79
Retires: r37. From: i1777 r79.

```reading
While a requirement of a capability governs an operation that makes a referent, when the person generates the feature of the capability, the scenarios service shall keep a when step that introduces the instance of the referent and not keep a given step that introduces the instance of the referent.
shall [x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x3: operation, x4: referent]
    of(x1, x2)
    make(subject: x3, object: x4)
    govern(subject: x1, object: x3)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: when step, x9: instance]
    of(x9, x4)
    introduce(subject: x8, object: x9)
    keep(e2, subject: x7, object: x8)
    not [x10: given step]
      introduce(subject: x10, object: x9)
      keep(e3, subject: x7, object: x10)
```

## r80
Retires: r38. From: i1777 r80.

```reading
While a requirement of a capability uses `two`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x3: thing `two` (parameter), x4: agent the person (constant), x6: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
  when [x5: feature]
    of(x5, x2)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response
    not [x7: step, x8: instance]
      not [x9: given step]
        introduce(subject: x9, object: x8)
      not [x10: when step]
        introduce(subject: x10, object: x8)
      mention(subject: x7, object: x8)
      keep(e2, subject: x6, object: x7)
```

## r81
Retires: r39. From: i1777 r81.

```reading
While a requirement of a capability uses `holds-relation` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x3: thing `holds-relation` (parameter), x4: thing `rc-subject` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response
    not [x8: step, x9: instance]
      not [x10: given step]
        introduce(subject: x10, object: x9)
      not [x11: when step]
        introduce(subject: x11, object: x9)
      mention(subject: x8, object: x9)
      keep(e2, subject: x7, object: x8)
```

## r82
Retires: r40. From: i1777 r82.

```reading
While a requirement of a capability uses `order-by`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x3: thing `order-by` (parameter), x4: agent the person (constant), x6: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
  when [x5: feature]
    of(x5, x2)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response
    not [x7: step, x8: instance]
      not [x9: given step]
        introduce(subject: x9, object: x8)
      not [x10: when step]
        introduce(subject: x10, object: x8)
      mention(subject: x7, object: x8)
      keep(e2, subject: x6, object: x7)
```

## r83
Retires: r41. From: i1777 r83.

```reading
While a requirement of a capability uses `of-relation` and the precondition of the requirement does not use `of-relation`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x3: thing `of-relation` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x4: precondition]
    of(x1, x2)
    use(subject: x1, object: x3)
    of(x4, x1)
    not
      use(subject: x4, object: x3)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response
    not [x8: step, x9: instance]
      not [x10: given step]
        introduce(subject: x10, object: x9)
      not [x11: when step]
        introduce(subject: x11, object: x9)
      mention(subject: x8, object: x9)
      keep(e2, subject: x7, object: x8)
```

## r84
Retires: r42. From: i1777 r84.

```reading
While a requirement of a capability uses `of-relation` and `this`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x3: thing `of-relation` (parameter), x4: thing `this` (constant), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response
    not [x8: step, x9: instance]
      not [x10: given step]
        introduce(subject: x10, object: x9)
      not [x11: when step]
        introduce(subject: x11, object: x9)
      mention(subject: x8, object: x9)
      keep(e2, subject: x7, object: x8)
```

## r85
Retires: r43. From: i1777 r85.

```reading
While a requirement of a capability uses `of-relation` and `while`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x3: thing `of-relation` (parameter), x4: thing `while` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response
    not [x8: step, x9: instance]
      not [x10: given step]
        introduce(subject: x10, object: x9)
      not [x11: when step]
        introduce(subject: x11, object: x9)
      mention(subject: x8, object: x9)
      keep(e2, subject: x7, object: x8)
```

## r86
Retires: r44. From: i1777 r86.

```reading
While a requirement of a capability uses `reply-trigger`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x3: thing `reply-trigger` (parameter), x4: agent the person (constant), x6: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
  when [x5: feature]
    of(x5, x2)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response
    not [x7: step, x8: instance]
      not [x9: given step]
        introduce(subject: x9, object: x8)
      not [x10: when step]
        introduce(subject: x10, object: x8)
      mention(subject: x7, object: x8)
      keep(e2, subject: x6, object: x7)
```

## r87
Retires: r45. From: i1777 r87.

```reading
While a requirement of a capability uses `no-noun`, `of-relation` and a code, when the person generates the feature of the capability, the scenarios service shall keep a given step that uses the code.
shall [x3: thing `no-noun` (parameter), x4: thing `of-relation` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x5: code]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when [x7: feature]
    of(x7, x2)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: given step]
    use(subject: x9, object: x5)
    keep(e2, subject: x8, object: x9)
```

## r88
Retires: r46. From: i1777 r88.

```reading
While a requirement of a capability uses `reply-trigger` and the requirement has a requester, when the person generates the feature of the capability, the scenarios service shall complete the request and keep a given step that mentions the requester.
shall [x3: thing `reply-trigger` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: capability, x4: requester]
    of(x1, x2)
    use(subject: x1, object: x3)
    of(x4, x1)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x9: given step]
    complete(e2, subject: x7, object: x8)
    mention(subject: x9, object: x4)
    keep(e3, subject: x7, object: x9)
```

## r89
Retires: r48. From: i1777 r89.

```reading
While a requirement of a capability uses `no-noun`, `rc-object` and `named`, when the person generates the feature of the capability, the scenarios service shall not keep a step that has an ambiguous text.
shall [x3: thing `no-noun` (parameter), x4: thing `rc-object` (parameter), x5: thing `named` (constant), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when [x7: feature]
    of(x7, x2)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response
    not [x9: step, x10: ambiguous text]
      of(x10, x9)
      keep(e2, subject: x8, object: x9)
```

## r90
Retires: r47. From: i1777 r90.

```reading
While a requirement of a capability uses `every` and the requirement has a restriction and the precondition of the requirement uses `no-noun` and a code, when the person generates the feature of the capability, the scenarios service shall keep a counter-example that does not use the code.
shall [x3: thing `every` (parameter), x6: thing `no-noun` (parameter), x8: agent the person (constant), x10: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x4: restriction, x5: precondition, x7: code]
    of(x1, x2)
    use(subject: x1, object: x3)
    of(x4, x1)
    of(x5, x1)
    use(subject: x5, object: x6)
    use(subject: x5, object: x7)
  when [x9: feature]
    of(x9, x2)
    request(e1, scenarios.generate, subject: x8, object: x9)
  response [x11: counter-example]
    not
      use(subject: x11, object: x7)
    keep(e2, subject: x10, object: x11)
```

## r91
Retires: r49. From: i1777 r91.

```reading
While a requirement of a capability uses `every` and the requirement has a restriction and the precondition of the requirement uses `no-noun` and `and-condition`, when the person generates the feature of the capability, the scenarios service shall keep a counter-example that uses `has-no-value`.
shall [x3: thing `every` (parameter), x6: thing `no-noun` (parameter), x7: thing `and-condition` (parameter), x8: agent the person (constant), x10: service the scenarios service (constant), x12: thing `has-no-value` (parameter)]
  while [x1: requirement, x2: capability, x4: restriction, x5: precondition]
    of(x1, x2)
    use(subject: x1, object: x3)
    of(x4, x1)
    of(x5, x1)
    use(subject: x5, object: x6)
    use(subject: x5, object: x7)
  when [x9: feature]
    of(x9, x2)
    request(e1, scenarios.generate, subject: x8, object: x9)
  response [x11: counter-example]
    use(subject: x11, object: x12)
    keep(e2, subject: x10, object: x11)
```

## r92
Retires: r50. From: i1777 r92.

```reading
While a requirement of a capability uses `no-noun`, `rc-object`, `named` and a code and another requirement of the capability uses `named` and the code, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement.
shall [x3: thing `no-noun` (parameter), x4: thing `rc-object` (parameter), x5: thing `named` (constant), x8: agent the person (constant), x10: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x6: code, x7: requirement]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    use(subject: x1, object: x6)
    distinct(x7, x1)
    of(x7, x2)
    use(subject: x7, object: x5)
    use(subject: x7, object: x6)
  when [x9: feature]
    of(x9, x2)
    request(e1, scenarios.generate, subject: x8, object: x9)
  response [x11: scenario]
    of(x11, x7)
    keep(e2, subject: x10, object: x11)
```

## r93
Retires: r51. From: i1777 r93.

```reading
While the precondition of a requirement of a capability uses `every` and `value-compare`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that satisfies the precondition.
shall [x4: thing `every` (parameter), x5: thing `value-compare` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: capability, x3: precondition]
    of(x1, x2)
    of(x3, x1)
    use(subject: x3, object: x4)
    use(subject: x3, object: x5)
  when [x7: feature]
    of(x7, x2)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario]
    of(x9, x1)
    satisfy(subject: x9, object: x3)
    keep(e2, subject: x8, object: x9)
```

## r94
Retires: r58. From: i1777 r94.

```reading
While a requirement of a capability uses `always-never` and `every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement.
shall [x3: thing `always-never` (parameter), x4: thing `every` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario]
    of(x8, x1)
    keep(e2, subject: x7, object: x8)
```

## r95
Retires: r61. From: i1777 r95.

```reading
While a capability has a requirement, when the person generates the feature of the capability, the scenarios service shall keep a scenario that has the requirement title of the requirement and the requirement tag of the requirement.
shall [x3: agent the person (constant), x5: service the scenarios service (constant)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
  when [x4: feature]
    of(x4, x1)
    request(e1, scenarios.generate, subject: x3, object: x4)
  response [x6: scenario, x7: requirement title, x8: requirement tag]
    of(x7, x2)
    of(x7, x6)
    keep(e2, subject: x5, object: x6)
    of(x8, x2)
    keep(e3, subject: x5, object: x8)
```

## r96
From: i1791 r96.

```reading
While a test breaks, if the person runs the scenarios, then the scenarios service shall fail the check, name the test and the test error of the test, return the number of tests whose verdict is `passed`, keep a test output, name the test output and not return the test output.
shall [x2: agent the person (constant), x3: service the scenarios service (constant), x4: check "the check the trigger makes" (indexical)]
  while [x1: test]
    break#2(subject: x1)
  if
    request(e1, scenarios.run, subject: x2, the scenarios)
  response [x5: test error, x6: number, x8: test output]
    fail(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
    of(x5, x1)
    name(e4, subject: x3, object: x5)
    number x6 of [x7: test]
      verdict(x7) = `passed`
    return(e5, subject: x3, object: x6)
    keep(e6, subject: x3, object: x8)
    name(e7, subject: x3, object: x8)
    not
      return(e8, subject: x3, object: x8)
```

## r97
From: i1791 r97.

```reading
While a test breaks at a step, if the person runs the scenarios, then the scenarios service shall name the test and the step.
shall [x3: agent the person (constant), x4: service the scenarios service (constant)]
  while [x1: test, x2: step]
    break at(subject: x1, object: x2)
  if
    request(e1, scenarios.run, subject: x3, the scenarios)
  response
    name(e2, subject: x4, object: x1)
    name(e3, subject: x4, object: x2)
```

## r98
From: i1791 r98.

```reading
While a test breaks and an earlier test output exists, if the person runs the scenarios, then the scenarios service shall not keep the earlier test output.
shall [x3: agent the person (constant), x4: service the scenarios service (constant)]
  while [x1: test, x2: earlier test output]
    break#2(subject: x1)
    exists(x2)
  if
    request(e1, scenarios.run, subject: x3, the scenarios)
  response
    not
      keep(e2, subject: x4, object: x2)
```

## r99
From: i1791 r99.

```reading
While no test breaks, when the person runs the scenarios, the scenarios service shall return the number of tests whose verdict is `passed`, keep a test output and not name the test output.
shall [x2: agent the person (constant), x3: service the scenarios service (constant)]
  while
    not [x1: test]
      break#2(subject: x1)
  when
    request(e1, scenarios.run, subject: x2, the scenarios)
  response [x4: number, x6: test output]
    number x4 of [x5: test]
      verdict(x5) = `passed`
    return(e2, subject: x3, object: x4)
    keep(e3, subject: x3, object: x6)
    not
      name(e4, subject: x3, object: x6)
```

## r100
From: i1807 r100.

```reading
While a requirement of a capability uses `only` and `one`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement that has a counter-example and keep a step that uses `one`.
shall [x3: thing `only` (constant), x4: thing `one` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: capability]
    of(x1, x2)
    use(subject: x1, object: x3)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x2)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: counter-example, x10: step]
    of(x8, x1)
    of(x9, x8)
    keep(e2, subject: x7, object: x8)
    use(subject: x10, object: x4)
    keep(e3, subject: x7, object: x10)
```

## r101
From: b1198 r101.

```reading
While the feature of a capability has a check result for the head of this repository and this repository holds no uncommitted change, when the person generates the feature of the capability with the audit, the scenarios service shall return the check result.
shall [x4: repository "the repository the request is made in" (indexical), x7: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: capability, x2: feature, x3: check result, x5: head]
    of(x2, x1)
    of(x5, x4)
    for(x3, x5)
    of(x3, x2)
    not [x6: uncommitted change]
      in(x6, x4)
  when
    request(e1, scenarios.generate, subject: x7, object: x2)
    param(e1, audit, on)
  response
    return(e2, subject: x8, object: x3)
```

## r102
From: b1198 r102.

```reading
While the feature of a capability has a check result and this repository holds an uncommitted change, when the person generates the feature of the capability with the audit, the scenarios service shall not return the check result.
shall [x4: repository "the repository the request is made in" (indexical), x6: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: capability, x2: feature, x3: check result, x5: uncommitted change]
    of(x2, x1)
    of(x3, x2)
    in(x5, x4)
  when
    request(e1, scenarios.generate, subject: x6, object: x2)
    param(e1, audit, on)
  response
    not
      return(e2, subject: x7, object: x3)
```

## r103
From: b1198 r103.

```reading
While the feature of a capability has no check result for the head of this repository, when the person generates the feature of the capability with the audit, the scenarios service shall not return a check result.
shall [x4: repository "the repository the request is made in" (indexical), x6: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: capability, x2: feature]
    of(x2, x1)
    not [x3: check result, x5: head]
      of(x5, x4)
      for(x3, x5)
      of(x3, x2)
  when
    request(e1, scenarios.generate, subject: x6, object: x2)
    param(e1, audit, on)
  response
    not [x8: check result]
      return(e2, subject: x7, object: x8)
```

## r104
From: b1198 r104.

```reading
While this repository holds no uncommitted change, when the person generates the feature of a capability with the audit, the scenarios service shall keep a check result for the head of this repository that the feature has.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x6: service the scenarios service (constant)]
  while
    not [x2: uncommitted change]
      in(x2, x1)
  when [x4: capability, x5: feature]
    of(x5, x4)
    request(e1, scenarios.generate, subject: x3, object: x5)
    param(e1, audit, on)
  response [x7: check result, x8: head]
    of(x8, x1)
    for(x7, x8)
    of(x7, x5)
    keep(e2, subject: x6, object: x7)
```

## r105
From: i1462 r105.

```reading
When the person runs the scenarios with the guide, the scenarios service shall return a scenario guide that conforms to the scenario guide form and not return a pytest guide.
shall [x1: agent the person (constant), x2: service the scenarios service (constant), x4: artifact the scenario guide form (constant)]
  when
    request(e1, scenarios.run, subject: x1, the scenarios)
    param(e1, guide, on)
  response [x3: scenario guide]
    conforms(x3, x4)
    return(e2, subject: x2, object: x3)
    not [x5: pytest guide]
      return(e3, subject: x2, object: x5)
```

## r106
From: i1884 r106.

```reading
While a use case reads an element and the use case has a derived requirement that no aggregate has and a capability has the derived requirement, when the person generates the feature of the capability, the scenarios service shall not keep a scenario of the derived requirement.
shall [x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: use case, x2: element, x3: derived requirement, x5: capability]
    read#14(subject: x1, object: x2)
    not [x4: aggregate]
      of(x3, x4)
    of(x3, x1)
    of(x3, x5)
  when [x7: feature]
    of(x7, x5)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response
    not [x9: scenario]
      of(x9, x3)
      keep(e2, subject: x8, object: x9)
```

## r107
Retires: r56. From: i1884 r107.

```reading
While a capability has a derived requirement that an aggregate has, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the derived requirement.
shall [x4: agent the person (constant), x6: service the scenarios service (constant)]
  while [x1: capability, x2: derived requirement, x3: aggregate]
    of(x2, x3)
    of(x2, x1)
  when [x5: feature]
    of(x5, x1)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response [x7: scenario]
    of(x7, x2)
    keep(e2, subject: x6, object: x7)
```

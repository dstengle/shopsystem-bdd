# scenarios: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: feature-file-tools#r106, reworded in request words (0.38.0).

```reading
While the feature of a capability has a scenario that no requirement group has, if the person generates the feature of the capability with the audit, then the scenarios service shall fail the check, name the feature and change no file.
shall [x5: agent the person (constant), x6: service the scenarios service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: capability, x2: feature, x3: scenario]
    of(x2, x1)
    not [x4: requirement group]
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

## r3
From: feature-file-tools#r108, reworded in request words (0.38.0).

```reading
While the language of a capability is `codified-2` and every requirement of the capability conforms to the language reference and every requirement of the capability uses the `shall` construct, when the person generates the feature of the capability, the scenarios service shall keep the scenario of every requirement group of the capability.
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
    every [x9: requirement group]
      of(x9, x1)
      scope [x10: scenario]
        of(x10, x9)
        keep(e2, subject: x8, object: x10)
```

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

## r9
From: feature-file-tools#r117, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability uses `every` and the requirement has a restriction, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example.
shall [x4: thing `every` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x5: restriction]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    of(x5, x1)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario, x10: counter-example]
    of(x9, x2)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r10
From: feature-file-tools#r118, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability uses `only` and the requirement has a restriction, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example and not keep a step that asserts an act that the requirement allows.
shall [x4: thing `only` (constant), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x5: restriction]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    of(x5, x1)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario, x10: counter-example]
    of(x9, x2)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
    not [x11: step, x12: act]
      allow(subject: x1, object: x12)
      assert(subject: x11, object: x12)
      keep(e3, subject: x8, object: x11)
```

## r11
From: feature-file-tools#r119, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability has an upper bound, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example.
shall [x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x4: upper bound]
    of(x2, x3)
    of(x1, x2)
    of(x4, x1)
  when [x6: feature]
    of(x6, x3)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: counter-example]
    of(x8, x2)
    of(x9, x8)
    keep(e2, subject: x7, object: x8)
```

## r12
From: feature-file-tools#r114, reworded in request words (0.38.0).

```reading
While the precondition of a requirement of a requirement group of a capability uses `every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that satisfies the precondition.
shall [x5: thing `every` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x4: precondition]
    of(x2, x3)
    of(x1, x2)
    of(x4, x1)
    use(subject: x4, object: x5)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario]
    of(x9, x2)
    satisfy(subject: x9, object: x4)
    keep(e2, subject: x8, object: x9)
```

## r13
From: feature-file-tools#r115, reworded in request words (0.38.0).

```reading
While the precondition of a requirement of a requirement group of a capability holds a count, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has the boundary of the count.
shall [x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x4: precondition, x5: count]
    of(x2, x3)
    of(x1, x2)
    of(x4, x1)
    in(x5, x4)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario, x10: boundary]
    of(x9, x2)
    of(x10, x5)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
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

## r17
From: feature-file-tools#r122, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability uses an order, when the person generates the feature of the capability, the scenarios service shall keep a scenario that has an order counter-example.
shall [x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x4: order]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x3)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: scenario, x9: order counter-example]
    of(x9, x8)
    keep(e2, subject: x7, object: x8)
```

## r18
From: feature-file-tools#r123, reworded in request words (0.38.0).

```reading
While a term has two senses and a requirement of a requirement group of a capability uses the term and `order-by`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.
shall [x7: thing `order-by` (parameter), x8: agent the person (constant), x10: service the scenarios service (constant)]
  while [x1: term, x2: sense, x3: sense, x4: requirement, x5: requirement group, x6: capability]
    of(x2, x1)
    distinct(x3, x2)
    of(x3, x1)
    of(x5, x6)
    of(x4, x5)
    use(subject: x4, object: x1)
    use(subject: x4, object: x7)
  when [x9: feature]
    of(x9, x6)
    request(e1, scenarios.generate, subject: x8, object: x9)
  response [x11: scenario, x12: order counter-example]
    of(x11, x5)
    of(x12, x11)
    keep(e2, subject: x10, object: x11)
```

## r19
From: feature-file-tools#r124, reworded in request words (0.38.0).

```reading
While a term has two senses and a requirement of a requirement group of a capability uses the term and `order-by-every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.
shall [x7: thing `order-by-every` (parameter), x8: agent the person (constant), x10: service the scenarios service (constant)]
  while [x1: term, x2: sense, x3: sense, x4: requirement, x5: requirement group, x6: capability]
    of(x2, x1)
    distinct(x3, x2)
    of(x3, x1)
    of(x5, x6)
    of(x4, x5)
    use(subject: x4, object: x1)
    use(subject: x4, object: x7)
  when [x9: feature]
    of(x9, x6)
    request(e1, scenarios.generate, subject: x8, object: x9)
  response [x11: scenario, x12: order counter-example]
    of(x11, x5)
    of(x12, x11)
    keep(e2, subject: x10, object: x11)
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

## r22
From: feature-file-tools#r127, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability uses `order-by` and the requirement uses a verb that has no frame that takes `thing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.
shall [x4: thing `order-by` (parameter), x7: noun phrase `thing` (constant), x8: agent the person (constant), x10: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x5: verb]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    not [x6: frame]
      take(subject: x6, object: x7)
      of(x6, x5)
    use(subject: x1, object: x5)
  when [x9: feature]
    of(x9, x3)
    request(e1, scenarios.generate, subject: x8, object: x9)
  response [x11: scenario, x12: order counter-example]
    of(x11, x2)
    of(x12, x11)
    keep(e2, subject: x10, object: x11)
```

## r23
From: feature-file-tools#r128, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability uses `no-noun` and `holds-relation` and the precondition of the requirement does not use `no-noun`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example.
shall [x4: thing `no-noun` (parameter), x5: thing `holds-relation` (parameter), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x6: precondition]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    of(x6, x1)
    not
      use(subject: x6, object: x4)
  when [x8: feature]
    of(x8, x3)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: scenario, x11: counter-example]
    of(x10, x2)
    of(x11, x10)
    keep(e2, subject: x9, object: x10)
```

## r24
From: feature-file-tools#r129, reworded in request words (0.38.0).

```reading
While the precondition of a requirement of a requirement group of a capability uses `every` and `not-condition`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that satisfies the precondition.
shall [x5: thing `every` (parameter), x6: thing `not-condition` (parameter), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x4: precondition]
    of(x2, x3)
    of(x1, x2)
    of(x4, x1)
    use(subject: x4, object: x5)
    use(subject: x4, object: x6)
  when [x8: feature]
    of(x8, x3)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: scenario]
    of(x10, x2)
    satisfy(subject: x10, object: x4)
    keep(e2, subject: x9, object: x10)
```

## r25
From: feature-file-tools#r130, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability uses `order-by-every` and the requirement uses a verb that has no frame that takes `thing`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.
shall [x4: thing `order-by-every` (parameter), x7: noun phrase `thing` (constant), x8: agent the person (constant), x10: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x5: verb]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    not [x6: frame]
      take(subject: x6, object: x7)
      of(x6, x5)
    use(subject: x1, object: x5)
  when [x9: feature]
    of(x9, x3)
    request(e1, scenarios.generate, subject: x8, object: x9)
  response [x11: scenario, x12: order counter-example]
    of(x11, x2)
    of(x12, x11)
    keep(e2, subject: x10, object: x11)
```

## r28
From: feature-file-tools#r133, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability uses `order-by-every` and `of-relation`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has an order counter-example.
shall [x4: thing `order-by-every` (parameter), x5: thing `of-relation` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario, x10: order counter-example]
    of(x9, x2)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r29
From: feature-file-tools#r134, reworded in request words (0.38.0).

```reading
While a requirement of a requirement group of a capability uses `count` and `holds-relation` and the requirement has an upper bound, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that has a counter-example.
shall [x4: thing `count` (constant), x5: thing `holds-relation` (parameter), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x6: upper bound]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    of(x6, x1)
  when [x8: feature]
    of(x8, x3)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: scenario, x11: counter-example]
    of(x10, x2)
    of(x11, x10)
    keep(e2, subject: x9, object: x10)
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

## r36
From: b418 r36.

```reading
While a requirement of a requirement group of a capability uses `param-of`, when the person generates the feature of the capability, the scenarios service shall keep a given step that mentions a code and keep a when step that mentions the code.
shall [x4: thing `param-of` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x3)
    request(e1, scenarios.generate, subject: x5, object: x6)
  response [x8: given step, x9: code, x10: when step]
    mention(subject: x8, object: x9)
    keep(e2, subject: x7, object: x8)
    mention(subject: x10, object: x9)
    keep(e3, subject: x7, object: x10)
```

## r37
From: b418 r37.

```reading
While a requirement of a requirement group of a capability governs an operation that makes a referent, when the person generates the feature of the capability, the scenarios service shall keep a when step that introduces the instance of the referent and not keep a given step that introduces the instance of the referent.
shall [x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x4: operation, x5: referent]
    of(x2, x3)
    of(x1, x2)
    make(subject: x4, object: x5)
    govern(subject: x1, object: x4)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: when step, x10: instance]
    of(x10, x5)
    introduce(subject: x9, object: x10)
    keep(e2, subject: x8, object: x9)
    not [x11: given step]
      introduce(subject: x11, object: x10)
      keep(e3, subject: x8, object: x11)
```

## r38
Retires: r14. From: b418 r38.

```reading
While a requirement of a requirement group of a capability uses `two`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x4: thing `two` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x3)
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

## r39
Retires: r26. From: b418 r39.

```reading
While a requirement of a requirement group of a capability uses `holds-relation` and `rc-subject`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x4: thing `holds-relation` (parameter), x5: thing `rc-subject` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response
    not [x9: step, x10: instance]
      not [x11: given step]
        introduce(subject: x11, object: x10)
      not [x12: when step]
        introduce(subject: x12, object: x10)
      mention(subject: x9, object: x10)
      keep(e2, subject: x8, object: x9)
```

## r40
Retires: r27. From: b418 r40.

```reading
While a requirement of a requirement group of a capability uses `order-by`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x4: thing `order-by` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x3)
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

## r41
Retires: r33. From: b418 r41.

```reading
While a requirement of a requirement group of a capability uses `of-relation` and the precondition of the requirement does not use `of-relation`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x4: thing `of-relation` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x5: precondition]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    of(x5, x1)
    not
      use(subject: x5, object: x4)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response
    not [x9: step, x10: instance]
      not [x11: given step]
        introduce(subject: x11, object: x10)
      not [x12: when step]
        introduce(subject: x12, object: x10)
      mention(subject: x9, object: x10)
      keep(e2, subject: x8, object: x9)
```

## r42
Retires: r34. From: b418 r42.

```reading
While a requirement of a requirement group of a capability uses `of-relation` and `this`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x4: thing `of-relation` (parameter), x5: thing `this` (constant), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response
    not [x9: step, x10: instance]
      not [x11: given step]
        introduce(subject: x11, object: x10)
      not [x12: when step]
        introduce(subject: x12, object: x10)
      mention(subject: x9, object: x10)
      keep(e2, subject: x8, object: x9)
```

## r43
Retires: r35. From: b418 r43.

```reading
While a requirement of a requirement group of a capability uses `of-relation` and `while`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x4: thing `of-relation` (parameter), x5: thing `while` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response
    not [x9: step, x10: instance]
      not [x11: given step]
        introduce(subject: x11, object: x10)
      not [x12: when step]
        introduce(subject: x12, object: x10)
      mention(subject: x9, object: x10)
      keep(e2, subject: x8, object: x9)
```

## r44
From: b724 r44.

```reading
While a requirement of a requirement group of a capability uses `reply-trigger`, when the person generates the feature of the capability, the scenarios service shall not keep a step that mentions an instance that no given step and no when step introduce.
shall [x4: thing `reply-trigger` (parameter), x5: agent the person (constant), x7: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
  when [x6: feature]
    of(x6, x3)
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

## r45
From: b716 r45.

```reading
While a requirement of a requirement group of a capability uses `no-noun`, `of-relation` and a code, when the person generates the feature of the capability, the scenarios service shall keep a given step that uses the code.
shall [x4: thing `no-noun` (parameter), x5: thing `of-relation` (parameter), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x6: code]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    use(subject: x1, object: x6)
  when [x8: feature]
    of(x8, x3)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: given step]
    use(subject: x10, object: x6)
    keep(e2, subject: x9, object: x10)
```

## r46
From: b728 r46.

```reading
While a requirement of a requirement group of a capability uses `reply-trigger` and the requirement has a requester, when the person generates the feature of the capability, the scenarios service shall complete the request and keep a given step that mentions the requester.
shall [x4: thing `reply-trigger` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: requirement group, x3: capability, x5: requester]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    of(x5, x1)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x10: given step]
    complete(e2, subject: x8, object: x9)
    mention(subject: x10, object: x5)
    keep(e3, subject: x8, object: x10)
```

## r47
From: b732 r47.

```reading
While a requirement of a requirement group of a capability uses `every` and the requirement has a restriction and the precondition of the requirement uses `no-noun` and a code, when the person generates the feature of the capability, the scenarios service shall keep a counter-example that does not use the code.
shall [x4: thing `every` (parameter), x7: thing `no-noun` (parameter), x9: agent the person (constant), x11: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x5: restriction, x6: precondition, x8: code]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    of(x5, x1)
    of(x6, x1)
    use(subject: x6, object: x7)
    use(subject: x6, object: x8)
  when [x10: feature]
    of(x10, x3)
    request(e1, scenarios.generate, subject: x9, object: x10)
  response [x12: counter-example]
    not
      use(subject: x12, object: x8)
    keep(e2, subject: x11, object: x12)
```

## r48
From: b733 r48.

```reading
While a requirement of a requirement group of a capability uses `no-noun`, `rc-object` and `named`, when the person generates the feature of the capability, the scenarios service shall not keep a step that has an ambiguous text.
shall [x4: thing `no-noun` (parameter), x5: thing `rc-object` (parameter), x6: thing `named` (constant), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    use(subject: x1, object: x6)
  when [x8: feature]
    of(x8, x3)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response
    not [x10: step, x11: ambiguous text]
      of(x11, x10)
      keep(e2, subject: x9, object: x10)
```

## r49
From: b743 r49.

```reading
While a requirement of a requirement group of a capability uses `every` and the requirement has a restriction and the precondition of the requirement uses `no-noun` and `and-condition`, when the person generates the feature of the capability, the scenarios service shall keep a counter-example that uses `has-no-value`.
shall [x4: thing `every` (parameter), x7: thing `no-noun` (parameter), x8: thing `and-condition` (parameter), x9: agent the person (constant), x11: service the scenarios service (constant), x13: thing `has-no-value` (parameter)]
  while [x1: requirement, x2: requirement group, x3: capability, x5: restriction, x6: precondition]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    of(x5, x1)
    of(x6, x1)
    use(subject: x6, object: x7)
    use(subject: x6, object: x8)
  when [x10: feature]
    of(x10, x3)
    request(e1, scenarios.generate, subject: x9, object: x10)
  response [x12: counter-example]
    use(subject: x12, object: x13)
    keep(e2, subject: x11, object: x12)
```

## r50
From: b737 r50.

```reading
While a requirement of a requirement group of a capability uses `no-noun`, `rc-object`, `named` and a code and another requirement of the requirement group uses `named` and the code, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group.
shall [x4: thing `no-noun` (parameter), x5: thing `rc-object` (parameter), x6: thing `named` (constant), x9: agent the person (constant), x11: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x7: code, x8: requirement]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
    use(subject: x1, object: x6)
    use(subject: x1, object: x7)
    distinct(x8, x1)
    of(x8, x2)
    use(subject: x8, object: x6)
    use(subject: x8, object: x7)
  when [x10: feature]
    of(x10, x3)
    request(e1, scenarios.generate, subject: x9, object: x10)
  response [x12: scenario]
    of(x12, x2)
    keep(e2, subject: x11, object: x12)
```

## r51
From: b319 r51.

```reading
While the precondition of a requirement of a requirement group of a capability uses `every` and `value-compare`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group that satisfies the precondition.
shall [x5: thing `every` (parameter), x6: thing `value-compare` (parameter), x7: agent the person (constant), x9: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability, x4: precondition]
    of(x2, x3)
    of(x1, x2)
    of(x4, x1)
    use(subject: x4, object: x5)
    use(subject: x4, object: x6)
  when [x8: feature]
    of(x8, x3)
    request(e1, scenarios.generate, subject: x7, object: x8)
  response [x10: scenario]
    of(x10, x2)
    satisfy(subject: x10, object: x4)
    keep(e2, subject: x9, object: x10)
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

## r56
From: i1600 r56.

```reading
While a capability has a derived requirement, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the derived requirement.
shall [x3: agent the person (constant), x5: service the scenarios service (constant)]
  while [x1: capability, x2: derived requirement]
    of(x2, x1)
  when [x4: feature]
    of(x4, x1)
    request(e1, scenarios.generate, subject: x3, object: x4)
  response [x6: scenario]
    of(x6, x2)
    keep(e2, subject: x5, object: x6)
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

## r58
From: i1702 r58.

```reading
While a requirement of a requirement group of a capability uses `always-never` and `every`, when the person generates the feature of the capability, the scenarios service shall keep a scenario of the requirement group.
shall [x4: thing `always-never` (parameter), x5: thing `every` (parameter), x6: agent the person (constant), x8: service the scenarios service (constant)]
  while [x1: requirement, x2: requirement group, x3: capability]
    of(x2, x3)
    of(x1, x2)
    use(subject: x1, object: x4)
    use(subject: x1, object: x5)
  when [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response [x9: scenario]
    of(x9, x2)
    keep(e2, subject: x8, object: x9)
```

## r60
From: i1759 r60.

```reading
While a requirement group has a requirement of a capability and the capability has another requirement that no requirement group has, if the person generates the feature of the capability, then the scenarios service shall refuse the request and name the capability.
shall [x6: agent the person (constant), x8: service the scenarios service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: requirement group, x2: requirement, x3: capability, x4: requirement]
    of(x2, x3)
    of(x2, x1)
    distinct(x4, x2)
    not [x5: requirement group]
      of(x4, x5)
    of(x4, x3)
  if [x7: feature]
    of(x7, x3)
    request(e1, scenarios.generate, subject: x6, object: x7)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
```

## r61
Retires: r59. From: i1542 r61.

```reading
While a capability has a requirement and no requirement group has the requirement, when the person generates the feature of the capability, the scenarios service shall keep a scenario that has the requirement title of the requirement and the requirement tag of the requirement and keep no scenario that has a group tag.
shall [x4: agent the person (constant), x6: service the scenarios service (constant)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
    not [x3: requirement group]
      of(x2, x3)
  when [x5: feature]
    of(x5, x1)
    request(e1, scenarios.generate, subject: x4, object: x5)
  response [x7: scenario, x8: requirement title, x9: requirement tag]
    of(x8, x2)
    of(x8, x7)
    keep(e2, subject: x6, object: x7)
    of(x9, x2)
    keep(e3, subject: x6, object: x9)
    not [x10: scenario, x11: group tag]
      of(x11, x10)
      keep(e4, subject: x6, object: x10)
```

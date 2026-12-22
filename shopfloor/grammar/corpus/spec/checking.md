# checking: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: design-model-check#r54, reworded in request words (0.38.0).

```reading
When the person consults the rule catalogue, the specification service shall return every rule and complete the request.
shall [x1: agent the person (constant), x2: rule catalogue "the rule catalogue of the plugin" (indexical), x3: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  when
    request(e1, specification.consult, subject: x1, object: x2)
  response
    every [x4: rule]
      scope
        return(e2, subject: x3, object: x4)
    complete(e3, subject: x3, object: x5)
```

## r2
From: design-model-check#r55, reworded in request words (0.38.0).

```reading
When the person inventories this specification, the specification service shall return every file form and complete the request.
shall [x1: agent the person (constant), x2: specification "the specification of this bounded context" (indexical), x3: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  when
    request(e1, specification.inventory, subject: x1, object: x2)
  response
    every [x4: file form]
      scope
        return(e2, subject: x3, object: x4)
    complete(e3, subject: x3, object: x5)
```

## r3
From: design-model-check#r174, reworded in request words (0.38.0).

```reading
While nothing violates a rule, when the person validates this specification, the specification service shall return `0 violations` and complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: thing `0 violations` (parameter), x7: request "the request the trigger makes" (indexical)]
  while
    not [x1: thing, x2: rule]
      violate(subject: x1, object: x2)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    return(e2, subject: x5, object: x6)
    complete(e3, subject: x5, object: x7)
```

## r18
From: design-model-check#r189, reworded in request words (0.38.0).

```reading
While a request does not conform to the request form, if the person validates this specification, then the specification service shall fail the check and name the request.
shall [x2: artifact the request form (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: request]
    not
      conforms(x1, x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r19
From: design-model-check#r190, reworded in request words (0.38.0).

```reading
While a scenario refers to a requirement id that the capability of the scenario does not hold, if the person validates this specification, then the specification service shall fail the check and name the scenario.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: scenario, x2: requirement id, x3: capability]
    of(x3, x1)
    not
      in(x2, x3)
    refer(subject: x1, to: x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
```

## r20
From: design-model-check#r191, reworded in request words (0.38.0).

```reading
While a capability does not conform to the capability id form, if the person validates this specification, then the specification service shall fail the check and name the capability.
shall [x2: artifact the capability id form (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: capability]
    not
      conforms(x1, x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r21
From: design-model-check#r192, reworded in request words (0.38.0).

```reading
While a capability has no section whose heading is `Behaviour`, if the person validates this specification, then the specification service shall fail the check and name the capability.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: capability]
    not [x2: section]
      heading(x2) = `Behaviour`
      of(x2, x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r22
From: design-model-check#r193, reworded in request words (0.38.0).

```reading
While a feature does not conform to the feature form, if the person validates this specification, then the specification service shall fail the check and name the feature.
shall [x2: artifact the feature form (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: feature]
    not
      conforms(x1, x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r23
From: design-model-check#r195, reworded in request words (0.38.0).

```reading
While a term does not conform to the entry form, if the person validates this specification, then the specification service shall fail the check and name the term.
shall [x2: artifact the entry form (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: term]
    not
      conforms(x1, x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r24
From: design-model-check#r196, reworded in request words (0.38.0).

```reading
While this bounded context does not conform to the final layout, if the person validates this specification, then the specification service shall fail the check and name `scripts/migrate`.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x2: artifact the final layout (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical), x7: thing `scripts/migrate` (parameter)]
  while
    not
      conforms(x1, x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x7)
```

## r26
From: design-model-check#r198, reworded in request words (0.38.0).

```reading
While this bounded context has no job, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x7: rule `w_unserved_cap` (parameter)]
  while
    not [x2: job]
      of(x2, x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    not [x6: capability]
      violate(subject: x6, object: x7)
      return(e2, subject: x5, object: x6)
```

## r27
From: design-model-check#r199, reworded in request words (0.38.0).

```reading
While this interpreter does not import `clingo` and another interpreter imports `clingo`, when the person validates this specification, the specification service shall return `0 violations`.
shall [x1: interpreter "the interpreter the request is answered with" (indexical), x2: agent `clingo` (constant), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: thing `0 violations` (parameter)]
  while [x3: interpreter]
    not
      import#2(subject: x1, object: x2)
    distinct(x3, x1)
    import#2(subject: x3, object: x2)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x7)
```

## r29
From: design-model-check#r201, reworded in request words (0.38.0).

```reading
When the person translates this specification, the specification service shall return every fact of this bounded context.
shall [x1: agent the person (constant), x2: specification "the specification of this bounded context" (indexical), x3: service the specification service (constant), x5: bounded context "the bounded context the request is made in" (indexical)]
  when
    request(e1, specification.translate, subject: x1, object: x2)
  response
    every [x4: fact]
      of(x4, x5)
      scope
        return(e2, subject: x3, object: x4)
```

## r30
From: design-model-check#r207, reworded in request words (0.38.0).

```reading
While a verb has no frame, if the person validates this specification, then the specification service shall fail the check and name the verb.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: verb]
    not [x2: frame]
      of(x2, x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r32
From: design-model-check#r214, reworded in request words (0.38.0).

```reading
While a term has no part of speech, if the person validates this specification, then the specification service shall fail the check and name the term.
shall [x2: agent the person (constant), x3: specification "the specification of this bounded context" (indexical), x4: service the specification service (constant), x5: check "the check the trigger makes" (indexical)]
  while [x1: term]
    part of speech(x1) = none
  if
    request(e1, specification.check, subject: x2, object: x3)
  response
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r33
From: design-model-check#r215, reworded in request words (0.38.0).

```reading
While a frame of a term has a preposition, when the person validates this specification, the specification service shall complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: frame, x2: term, x3: preposition]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    complete(e2, subject: x6, object: x7)
```

## r35
From: design-model-check#r219, reworded in request words (0.38.0).

```reading
When the person renews the rule catalogue, the specification service shall keep a rule catalogue and complete the request.
shall [x1: agent the person (constant), x2: rule catalogue "the rule catalogue of the plugin" (indexical), x3: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  when
    request(e1, specification.renew, subject: x1, object: x2)
  response [x4: rule catalogue]
    keep(e2, subject: x3, object: x4)
    complete(e3, subject: x3, object: x5)
```

## r36
From: design-model-check#r220, reworded in request words (0.38.0).

```reading
While a rule has a catalogue entry that a rule catalogue does not hold, if the person renews the rule catalogue with the audit, then the specification service shall fail the check, name the rule catalogue and change no file.
shall [x4: agent the person (constant), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: rule, x2: catalogue entry, x3: rule catalogue]
    not
      in(x2, x3)
    of(x2, x1)
  if
    request(e1, specification.renew, subject: x4, object: x3)
    param(e1, audit, on)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
    not [x7: file]
      change(e4, subject: x5, object: x7)
```

## r38
From: design-model-check#r222, reworded in request words (0.38.0).

```reading
While a term has more than one frame, when the person validates this specification, the specification service shall complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: term]
    count more than 1 [x2: frame]
      scope
        of(x2, x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    complete(e2, subject: x5, object: x6)
```

## r39
From: design-model-check#r223, reworded in request words (0.38.0).

```reading
While a term has more than one sense, when the person validates this specification, the specification service shall complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: term]
    count more than 1 [x2: sense]
      scope
        of(x2, x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    complete(e2, subject: x5, object: x6)
```

## r41
From: design-model-check#r225, reworded in request words (0.38.0).

```reading
While this bounded context imports a pack, when the person looks up the pack, the language service shall return every term of the pack and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x3: agent the person (constant), x4: service the language service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x2: pack]
    import#2(subject: x1, object: x2)
  when
    request(e1, language.look up, subject: x3, object: x2)
  response
    every [x5: term]
      of(x5, x2)
      scope
        return(e2, subject: x4, object: x5)
    complete(e3, subject: x4, object: x6)
```

## r44
From: design-model-check#r228, reworded in request words (0.38.0).

```reading
While a term redefines a pack, when the person validates this specification, the specification service shall complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: term, x2: pack]
    redefine(subject: x1, object: x2)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    complete(e2, subject: x5, object: x6)
```

## r46
From: design-model-check#r287, reworded in request words (0.38.0).

```reading
If the person validates this specification with a capability whose language is `codified-1`, then the specification service shall refuse the request and name the capability.
shall [x1: agent the person (constant), x2: specification "the specification of this bounded context" (indexical), x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x3: capability]
    language(x3) = `codified-1`
    request(e1, specification.check, subject: x1, object: x2)
    param(e1, capability, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r47
From: design-model-check#r324, reworded in request words (0.38.0).

```reading
While the writer of a file form is `hand`, when the person inventories this specification with the audit, the specification service shall fail the check and name the file form.
shall [x2: agent the person (constant), x3: specification "the specification of this bounded context" (indexical), x4: service the specification service (constant), x5: check "the check the trigger makes" (indexical)]
  while [x1: file form]
    writer(x1) = `hand`
  when
    request(e1, specification.inventory, subject: x2, object: x3)
    param(e1, audit, on)
  response
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r48
From: b368 r48.

```reading
While a requirement governs an operation that an adapter contract holds, when the person annotates the adapter contract, the specification service shall keep an adapter contract that holds an operation that holds the requirement and complete the request.
shall [x4: agent the person (constant), x5: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: operation, x3: adapter contract]
    in(x2, x3)
    govern(subject: x1, object: x2)
  when
    request(e1, specification.annotate, subject: x4, object: x3)
  response [x6: adapter contract, x7: operation]
    in(x1, x7)
    in(x7, x6)
    keep(e2, subject: x5, object: x6)
    complete(e3, subject: x5, object: x8)
```

## r49
From: b368 r49.

```reading
While a requirement governs an operation that an adapter contract holds and the operation does not hold the requirement, if the person validates this specification, then the specification service shall fail the check and name the operation and the requirement.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: requirement, x2: operation, x3: adapter contract]
    in(x2, x3)
    govern(subject: x1, object: x2)
    not
      in(x1, x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x1)
```

## r50
From: b368 r50.

```reading
While an adapter contract holds an operation and the operation holds a requirement and the requirement does not govern the operation, if the person validates this specification, then the specification service shall fail the check and name the operation and the requirement.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: adapter contract, x2: operation, x3: requirement]
    in(x2, x1)
    in(x3, x2)
    not
      govern(subject: x3, object: x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x3)
```

## r51
From: b368 r51.

```reading
While a requirement governs an operation that an adapter contract holds and the operation does not hold the requirement, if the person annotates the adapter contract with the audit, then the specification service shall fail the check, name the adapter contract and change no file.
shall [x4: agent the person (constant), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: requirement, x2: operation, x3: adapter contract]
    in(x2, x3)
    govern(subject: x1, object: x2)
    not
      in(x1, x2)
  if
    request(e1, specification.annotate, subject: x4, object: x3)
    param(e1, audit, on)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
    not [x7: file]
      change(e4, subject: x5, object: x7)
```

## r52
From: b370 r52.

```reading
While a capability violates a rule whose severity is `error`, if the person validates this specification, then the specification service shall fail the check and name the rule.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: capability, x2: rule]
    severity(x2) = `error`
    violate(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r53
From: b370 r53.

```reading
While a capability violates a rule whose severity is `warning` and nothing violates a rule whose severity is `error`, when the person validates this specification, the specification service shall name the rule and complete the request.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: capability, x2: rule]
    severity(x2) = `warning`
    violate(subject: x1, object: x2)
    not [x3: thing, x4: rule]
      severity(x4) = `error`
      violate(subject: x3, object: x4)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    name(e2, subject: x7, object: x2)
    complete(e3, subject: x7, object: x8)
```

## r54
From: b370 r54.

```reading
While a requirement uses a rule that has no catalogue entry, if the person validates this specification, then the specification service shall fail the check and name the rule.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: requirement, x2: rule]
    not [x3: catalogue entry]
      of(x3, x2)
    use(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r55
From: b370 r55.

```reading
While a catalogue entry has no purpose, if the person validates this specification, then the specification service shall fail the check and name the catalogue entry.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: catalogue entry]
    not [x2: purpose]
      of(x2, x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r58
Retires: r56. From: b370 r58.

```reading
While a catalogue entry mentions no item and the catalogue entry mentions no release, if the person validates this specification, then the specification service shall fail the check and name the catalogue entry.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: catalogue entry]
    not [x2: item]
      mention(subject: x1, object: x2)
    not [x3: release]
      mention(subject: x1, object: x3)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
```

## r59
From: b462 r59.

```reading
When the person describes a catalogue entry with a purpose, the specification service shall keep a catalogue entry that has the purpose and complete the request.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  when [x2: catalogue entry, x3: purpose]
    request(e1, specification.describe, subject: x1, object: x2)
    param(e1, purpose, x3)
  response [x5: catalogue entry]
    of(x3, x5)
    keep(e2, subject: x4, object: x5)
    complete(e3, subject: x4, object: x6)
```

## r60
From: b462 r60.

```reading
When the person describes a catalogue entry with an item, the specification service shall keep a catalogue entry that mentions the item and complete the request.
shall [x1: agent the person (constant), x4: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  when [x2: catalogue entry, x3: item]
    request(e1, specification.describe, subject: x1, object: x2)
    param(e1, item, x3)
  response [x5: catalogue entry]
    mention(subject: x5, object: x3)
    keep(e2, subject: x4, object: x5)
    complete(e3, subject: x4, object: x6)
```

## r61
From: b462 r61.

```reading
If the person describes a catalogue entry in the rule catalogue that no rule has, then the specification service shall refuse the request and name the catalogue entry.
shall [x1: agent the person (constant), x3: rule catalogue "the rule catalogue of the plugin" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: catalogue entry]
    in(x2, x3)
    not [x4: rule]
      of(x2, x4)
    request(e1, specification.describe, subject: x1, object: x2)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r62
From: b462 r62.

```reading
If the person describes a catalogue entry in the construct catalogue that no construct has, then the specification service shall refuse the request and name the catalogue entry.
shall [x1: agent the person (constant), x3: construct catalogue "the construct catalogue of the bounded context the command runs in" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: catalogue entry]
    in(x2, x3)
    not [x4: construct]
      of(x2, x4)
    request(e1, specification.describe, subject: x1, object: x2)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r63
From: b538 r63.

```reading
While a term whose part of speech is `attribute` has more than one sense, when the person validates this specification, the specification service shall complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: term]
    part of speech(x1) = `attribute`
    count more than 1 [x2: sense]
      scope
        of(x2, x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    complete(e2, subject: x5, object: x6)
```

## r64
From: b547 r64.

```reading
When the person prepares a contract, the specification service shall return a contract that conforms to the contract form and change nothing.
shall [x1: agent the person (constant), x3: service the specification service (constant), x5: artifact the contract form (constant)]
  when [x2: contract]
    request(e1, specification.prepare, subject: x1, object: x2)
  response [x4: contract]
    conforms(x4, x5)
    return(e2, subject: x3, object: x4)
    not [x6: thing]
      change(e3, subject: x3, object: x6)
```

## r65
From: b547 r65.

```reading
While a requirement governs an operation, when the person prepares a contract, the specification service shall return a contract that holds the requirement.
shall [x3: agent the person (constant), x5: service the specification service (constant)]
  while [x1: requirement, x2: operation]
    govern(subject: x1, object: x2)
  when [x4: contract]
    request(e1, specification.prepare, subject: x3, object: x4)
  response [x6: contract]
    in(x1, x6)
    return(e2, subject: x5, object: x6)
```

## r66
From: b547 r66.

```reading
While an operation has a property, when the person prepares a contract, the specification service shall return a contract that holds the property.
shall [x3: agent the person (constant), x5: service the specification service (constant)]
  while [x1: operation, x2: property]
    of(x2, x1)
  when [x4: contract]
    request(e1, specification.prepare, subject: x3, object: x4)
  response [x6: contract]
    in(x2, x6)
    return(e2, subject: x5, object: x6)
```

## r67
From: b547 r67.

```reading
While a property refers to an operation that does not exist, if the person validates this specification, then the specification service shall fail the check and name the property.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: property, x2: operation]
    not
      exists(x2)
    refer#2(subject: x1, to: x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r70
From: b548 r70.

```reading
While a requirement supports a requirement id that no requirement has, if the person validates this specification, then the specification service shall fail the check and name the requirement id.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: requirement, x2: requirement id]
    not [x3: requirement]
      of(x2, x3)
    support(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r71
From: b543 r71.

```reading
While a requirement uses `response-request` and the requirement uses an operation and no requirement governs the operation, when the person validates this specification, the specification service shall complete the request.
shall [x2: thing `response-request` (parameter), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x3: operation]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    not [x4: requirement]
      govern(subject: x4, object: x3)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    complete(e2, subject: x7, object: x8)
```

## r72
From: b543 r72.

```reading
While a requirement uses `response-request` and the requirement uses an operation and another requirement has a trigger that uses a refusal and the operation, when the person validates this specification, the specification service shall complete the request.
shall [x2: thing `response-request` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x3: operation, x4: requirement, x5: trigger, x6: refusal]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    distinct(x4, x1)
    use(subject: x5, object: x6)
    use(subject: x5, object: x3)
    of(x5, x4)
  when
    request(e1, specification.check, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r73
From: b348 r73.

```reading
When the person publishes a contract with the `1.2.0` version, the specification service shall keep a contract that has the `1.2.0` version.
shall [x1: agent the person (constant), x3: version `1.2.0` (parameter), x4: service the specification service (constant)]
  when [x2: contract]
    request(e1, specification.publish, subject: x1, object: x2)
    param(e1, version, x3)
  response [x5: contract]
    of(x3, x5)
    keep(e2, subject: x4, object: x5)
```

## r74
From: b348 r74.

```reading
When the person publishes a contract with the `1.3.0` version, the specification service shall set the status of every contract whose status is `published` to `superseded`.
shall [x1: agent the person (constant), x3: version `1.3.0` (parameter), x4: service the specification service (constant)]
  when [x2: contract]
    request(e1, specification.publish, subject: x1, object: x2)
    param(e1, version, x3)
  response
    every [x5: contract]
      status(x5) = `published`
      scope
        initiates(e2, subject: x4, status(x5) = `superseded`)
```

## r75
From: b348 r75.

```reading
While a contract has the `1.2.0` version, if the person publishes a contract with the `1.2.0` version, then the specification service shall refuse the request and name the version.
shall [x2: version `1.2.0` (parameter), x3: agent the person (constant), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: contract]
    of(x2, x1)
  if [x4: contract]
    request(e1, specification.publish, subject: x3, object: x4)
    param(e1, version, x2)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r76
From: b348 r76.

```reading
While a requirement does not conform to the language reference, if the person publishes a contract, then the specification service shall refuse the request and name the requirement.
shall [x2: artifact the language reference (constant), x3: agent the person (constant), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: requirement]
    not
      conforms(x1, x2)
  if [x4: contract]
    request(e1, specification.publish, subject: x3, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r77
From: b348 r77.

```reading
When the person publishes a contract, the specification service shall keep a contract whose status is `published` and keep every requirement and every term in the contract.
shall [x1: agent the person (constant), x3: service the specification service (constant)]
  when [x2: contract]
    request(e1, specification.publish, subject: x1, object: x2)
  response [x4: contract]
    status(x4) = `published`
    keep(e2, subject: x3, object: x4)
    every [x5: requirement]
      scope
        keep(e3, subject: x3, object: x5)
    every [x6: term]
      in(x6, x4)
      scope
        keep(e4, subject: x3, object: x6)
```

## r78
From: b348 r78.

```reading
When a downstream context fetches a contract, the specification service shall return the contract whose status is `published` and change nothing.
shall [x3: service the specification service (constant)]
  when [x1: downstream context, x2: contract]
    request(e1, specification.fetch, subject: x1, object: x2)
  response
    status(x2) = `published`
    return(e2, subject: x3, object: x2)
    not [x4: thing]
      change(e3, subject: x3, object: x4)
```

## r79
From: b348 r79.

```reading
While no contract has the `2.0.0` version, if a downstream context fetches a contract with the `2.0.0` version, then the specification service shall refuse the request and name the version.
shall [x2: version `2.0.0` (parameter), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    not [x1: contract]
      of(x2, x1)
  if [x3: downstream context, x4: contract]
    request(e1, specification.fetch, subject: x3, object: x4)
    param(e1, version, x2)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r80
From: b348 r80.

```reading
When a downstream context fetches a contract with the `1.2.0` version, the specification service shall return the contract that has the `1.2.0` version.
shall [x3: version `1.2.0` (parameter), x4: service the specification service (constant)]
  when [x1: downstream context, x2: contract]
    request(e1, specification.fetch, subject: x1, object: x2)
    param(e1, version, x3)
  response
    of(x3, x2)
    return(e2, subject: x4, object: x2)
```

## r81
From: b587 r81.

```reading
When the person obtains a contract from a bounded context, the specification service shall keep the contract and keep no context request.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: contract, x3: bounded context]
    request(e1, specification.obtain, subject: x1, object: x2, from: x3)
  response
    keep(e2, subject: x4, object: x2)
    not [x5: context request]
      keep(e3, subject: x4, object: x5)
```

## r82
From: b587 r82.

```reading
If the person obtains a contract from a bounded context that has no contract, then the specification service shall refuse the request and name the bounded context.
shall [x1: agent the person (constant), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: contract, x3: bounded context]
    not [x4: contract]
      of(x4, x3)
    request(e1, specification.obtain, subject: x1, object: x2, from: x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r83
From: b589 r83.

```reading
If the person publishes a contract with a version that does not conform to the version form, then the specification service shall refuse the request and name the version and the `version not in the version form` reason.
shall [x1: agent the person (constant), x4: artifact the version form (constant), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical), x7: reason `version not in the version form` (parameter)]
  if [x2: contract, x3: version]
    not
      conforms(x3, x4)
    request(e1, specification.publish, subject: x1, object: x2)
    param(e1, version, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
    name(e4, subject: x5, object: x7)
```

## r84
From: b540 r84.

```reading
While the id of an adapter spec does not conform to the adapter spec id form, if the person validates the adapter spec, then the specification service shall fail the check and name the id.
shall [x3: artifact the adapter spec id form (constant), x4: agent the person (constant), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: adapter spec, x2: id]
    of(x2, x1)
    not
      conforms(x2, x3)
  if
    request(e1, specification.check, subject: x4, object: x1)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r85
From: b540 r85.

```reading
While an adapter spec realises a requirement id that no requirement has, if the person validates the adapter spec, then the specification service shall fail the check and name the requirement id.
shall [x4: agent the person (constant), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: adapter spec, x2: requirement id]
    not [x3: requirement]
      of(x2, x3)
    realise(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x4, object: x1)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r86
From: b540 r86.

```reading
While a provider of an adapter spec has no contract that the adapter spec holds, if the person validates the adapter spec, then the specification service shall fail the check and name the provider.
shall [x4: agent the person (constant), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: provider, x2: adapter spec]
    of(x1, x2)
    not [x3: contract]
      in(x3, x2)
      of(x3, x1)
  if
    request(e1, specification.check, subject: x4, object: x2)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r87
From: b540 r87.

```reading
While an adapter spec holds an adapter decision and the adapter spec holds a contract of a provider of the adapter spec, when the person validates the adapter spec, the specification service shall complete the request.
shall [x5: agent the person (constant), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: adapter spec, x2: adapter decision, x3: contract, x4: provider]
    in(x2, x1)
    of(x4, x1)
    of(x3, x4)
    in(x3, x1)
  when
    request(e1, specification.check, subject: x5, object: x1)
  response
    complete(e2, subject: x6, object: x7)
```

## r88
From: b591 r88.

```reading
If the person obtains a contract from a bounded context whose id does not conform to the context id form, then the specification service shall refuse the request and name the id and the `id not in the context id form` reason.
shall [x1: agent the person (constant), x5: artifact the context id form (constant), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical), x8: reason `id not in the context id form` (parameter)]
  if [x2: contract, x3: bounded context, x4: id]
    of(x4, x3)
    not
      conforms(x4, x5)
    request(e1, specification.obtain, subject: x1, object: x2, from: x3)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
    name(e4, subject: x6, object: x8)
```

## r89
From: b591 r89.

```reading
If the person obtains a contract from a bounded context whose availability is `unreachable`, then the specification service shall refuse the request and name the bounded context and the `bounded context unreachable` reason.
shall [x1: agent the person (constant), x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical), x6: reason `bounded context unreachable` (parameter)]
  if [x2: contract, x3: bounded context]
    availability(x3) = `unreachable`
    request(e1, specification.obtain, subject: x1, object: x2, from: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
    name(e4, subject: x4, object: x6)
```

## r90
From: b591 r90.

```reading
While a bounded context has a contract, when the person obtains a contract from another bounded context, the specification service shall keep the contract and change no contract of a bounded context.
shall [x3: agent the person (constant), x6: service the specification service (constant)]
  while [x1: bounded context, x2: contract]
    of(x2, x1)
  when [x4: contract, x5: bounded context]
    distinct(x5, x1)
    request(e1, specification.obtain, subject: x3, object: x4, from: x5)
  response
    keep(e2, subject: x6, object: x4)
    not [x7: contract, x8: bounded context]
      of(x7, x8)
      change(e3, subject: x6, object: x7)
```

## r92
From: b595 r92.

```reading
While the id of an adapter spec does not match the adapter spec, if the person validates the adapter spec, then the specification service shall fail the check and name the id.
shall [x3: agent the person (constant), x4: service the specification service (constant), x5: check "the check the trigger makes" (indexical)]
  while [x1: adapter spec, x2: id]
    of(x2, x1)
    not
      match#3(subject: x2, object: x1)
  if
    request(e1, specification.check, subject: x3, object: x1)
  response
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r93
From: b595 r93.

```reading
While a provider of an adapter spec has a version that does not conform to the version form, if the person validates the adapter spec, then the specification service shall fail the check and name the version.
shall [x4: artifact the version form (constant), x5: agent the person (constant), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: provider, x2: adapter spec, x3: version]
    of(x1, x2)
    not
      conforms(x3, x4)
    of(x3, x1)
  if
    request(e1, specification.check, subject: x5, object: x2)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r95
From: b549 r95.

```reading
While a driven port holds an operation and no core line that uses `response-request` uses the operation, if the person validates this specification, then the specification service shall fail the check and name the operation.
shall [x4: thing `response-request` (parameter), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: driven port, x2: operation]
    in(x2, x1)
    not [x3: core line]
      use(subject: x3, object: x4)
      use(subject: x3, object: x2)
  if
    request(e1, specification.check, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r96
From: b549 r96.

```reading
While a driven port holds an operation that has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, if the person validates this specification, then the specification service shall fail the check and name the operation outcome.
shall [x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: check "the check the trigger makes" (indexical)]
  while [x1: driven port, x2: operation, x3: operation outcome]
    of(x3, x2)
    in(x2, x1)
    not [x4: core line]
      handle(subject: x4, object: x3)
    not [x5: port line]
      exclude(subject: x5, object: x3)
  if
    request(e1, specification.check, subject: x6, object: x7)
  response
    fail(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
```

## r97
From: b549 r97.

```reading
While a port line that governs an operation supports a requirement id and no core line that has the requirement id uses the operation, if the person validates this specification, then the specification service shall fail the check and name the requirement id.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: port line, x2: operation, x3: requirement id]
    govern(subject: x1, object: x2)
    support(subject: x1, object: x3)
    not [x4: core line]
      of(x3, x4)
      use(subject: x4, object: x2)
  if
    request(e1, specification.check, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x3)
```

## r98
From: b549 r98.

```reading
While a port line governs an operation and no core line relies on the port line, if the person validates this specification, then the specification service shall fail the check and name the port line.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: port line, x2: operation]
    govern(subject: x1, object: x2)
    not [x3: core line]
      rely on(subject: x3, object: x1)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
```

## r99
From: b549 r99.

```reading
While a core line that uses `response-request` uses an operation and a port line that governs the operation supports no requirement id and the port line excludes an operation outcome that no core line handles, when the person validates this specification, the specification service shall complete the request.
shall [x2: thing `response-request` (parameter), x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x1: core line, x3: operation, x4: port line, x6: operation outcome]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    govern(subject: x4, object: x3)
    not [x5: requirement id]
      support(subject: x4, object: x5)
    not [x7: core line]
      handle(subject: x7, object: x6)
    exclude(subject: x4, object: x6)
  when
    request(e1, specification.check, subject: x8, object: x9)
  response
    complete(e2, subject: x10, object: x11)
```

## r102
From: b596 r102.

```reading
If the person obtains a contract from a bounded context whose health is `failing`, then the specification service shall refuse the request and name the bounded context and the `bounded context failing` reason.
shall [x1: agent the person (constant), x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical), x6: reason `bounded context failing` (parameter)]
  if [x2: contract, x3: bounded context]
    health(x3) = `failing`
    request(e1, specification.obtain, subject: x1, object: x2, from: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
    name(e4, subject: x4, object: x6)
```

## r103
Retires: r94. From: b601 r103.

```reading
While the id of a provider conforms to the context id form and the provider is `available`, if the person obtains a contract from the provider that no adapter spec has, then the specification service shall refuse the request and name the provider and the `no adapter spec has the provider` reason.
shall [x3: artifact the context id form (constant), x4: agent the person (constant), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical), x9: reason `no adapter spec has the provider` (parameter)]
  while [x1: provider, x2: id]
    of(x2, x1)
    conforms(x2, x3)
    availability(x1) = `available`
  if [x5: contract]
    not [x6: adapter spec]
      of(x1, x6)
    request(e1, specification.obtain, subject: x4, object: x5, from: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x1)
    name(e4, subject: x7, object: x9)
```

## r104
From: b609 r104.

```reading
While this bounded context imports a pack and the pack has a term and an element refers to the term, when the person validates this specification, the specification service shall complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: pack, x3: term, x4: element]
    import#2(subject: x1, object: x2)
    of(x3, x2)
    refer#3(subject: x4, to: x3)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    complete(e2, subject: x7, object: x8)
```

## r105
From: b609 r105.

```reading
While this bounded context imports the `base` pack, when the person looks up the pack, the language service shall return every term of the pack and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x2: pack `base` (parameter), x3: agent the person (constant), x4: service the language service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    import#2(subject: x1, object: x2)
  when
    request(e1, language.look up, subject: x3, object: x2)
  response
    every [x5: term]
      of(x5, x2)
      scope
        return(e2, subject: x4, object: x5)
    complete(e3, subject: x4, object: x6)
```

## r106
From: b550 r106.

```reading
While an adapter spec holds a contract and a requirement of the adapter spec uses a term that the contract holds, when the person validates the adapter spec, the specification service shall complete the request.
shall [x5: agent the person (constant), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: adapter spec, x2: contract, x3: requirement, x4: term]
    in(x2, x1)
    of(x3, x1)
    in(x4, x2)
    use(subject: x3, object: x4)
  when
    request(e1, specification.check, subject: x5, object: x1)
  response
    complete(e2, subject: x6, object: x7)
```

## r107
From: b550 r107.

```reading
While an adapter spec holds a contract that holds a term and the term clashes with another term and the adapter spec renames the term, when the person validates the adapter spec, the specification service shall complete the request.
shall [x5: agent the person (constant), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: adapter spec, x2: contract, x3: term, x4: term]
    in(x3, x2)
    in(x2, x1)
    distinct(x4, x3)
    clash(subject: x3, with: x4)
    rename(subject: x1, object: x4)
  when
    request(e1, specification.check, subject: x5, object: x1)
  response
    complete(e2, subject: x6, object: x7)
```

## r108
From: b550 r108.

```reading
While an adapter spec holds a contract that holds a term and the term clashes with another term and the adapter spec does not rename the term, if the person validates the adapter spec, then the specification service shall fail the check and name the term.
shall [x5: agent the person (constant), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: adapter spec, x2: contract, x3: term, x4: term]
    in(x3, x2)
    in(x2, x1)
    distinct(x4, x3)
    clash(subject: x3, with: x4)
    not
      rename(subject: x1, object: x4)
  if
    request(e1, specification.check, subject: x5, object: x1)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x4)
```

## r109
From: b550 r109.

```reading
While an adapter spec holds an assumed description that holds a requirement id that no scenario refers to, if the person validates the adapter spec, then the specification service shall fail the check and name the requirement id.
shall [x5: agent the person (constant), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: adapter spec, x2: assumed description, x3: requirement id]
    not [x4: scenario]
      refer(subject: x4, to: x3)
    in(x3, x2)
    in(x2, x1)
  if
    request(e1, specification.check, subject: x5, object: x1)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r111
From: b604 r111.

```reading
While a requirement has a response that uses an operation and no parameter and no requirement governs the operation, when the person validates this specification, the specification service shall complete the request.
shall [x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: response, x3: operation]
    use(subject: x2, object: x3)
    not [x4: parameter]
      use(subject: x2, object: x4)
    of(x2, x1)
    not [x5: requirement]
      govern(subject: x5, object: x3)
  when
    request(e1, specification.check, subject: x6, object: x7)
  response
    complete(e2, subject: x8, object: x9)
```

## r112
From: b605 r112.

```reading
While a lifecycle has a transition and a requirement that forbids an act uses `set-attribute` and the transition and no operation performs the transition, when the person validates this specification, the specification service shall name the transition and complete the request.
shall [x5: thing `set-attribute` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: lifecycle, x2: transition, x3: requirement, x4: act]
    of(x2, x1)
    forbid(subject: x3, object: x4)
    use(subject: x3, object: x5)
    use(subject: x3, object: x2)
    not [x6: operation]
      perform(subject: x6, object: x2)
  when
    request(e1, specification.check, subject: x7, object: x8)
  response
    name(e2, subject: x9, object: x2)
    complete(e3, subject: x9, object: x10)
```

## r113
From: b688 r113.

```reading
While this bounded context imports a pack and the pack has a term and the term spells an element and no term means the element and another element refers to the term, when the person validates this specification, the specification service shall complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x2: pack, x3: term, x4: element, x6: element]
    import#2(subject: x1, object: x2)
    of(x3, x2)
    spell(subject: x3, object: x4)
    not [x5: term]
      mean(subject: x5, object: x4)
    distinct(x6, x4)
    refer#3(subject: x6, to: x3)
  when
    request(e1, specification.check, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r114
From: b643 r114.

```reading
While this product holds a job and no bounded context holds the job, when the person validates this specification, the specification service shall name the job and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: job]
    in(x2, x1)
    not [x3: bounded context]
      in(x2, x3)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    name(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x7)
```

## r116
From: b643 r116.

```reading
While this bounded context holds a job and an agent plays a product actor of the job and the agent triggers no requirement that the job reaches, when the person validates this specification, the specification service shall name the product actor and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x2: job, x3: agent, x4: product actor]
    in(x2, x1)
    of(x4, x2)
    play(subject: x3, object: x4)
    not [x5: requirement]
      reach(subject: x2, object: x5)
      trigger(subject: x3, object: x5)
  when
    request(e1, specification.check, subject: x6, object: x7)
  response
    name(e2, subject: x8, object: x4)
    complete(e3, subject: x8, object: x9)
```

## r117
From: b643 r117.

```reading
While this product holds a job and the job needs a need that depends on the job, if the person validates this specification, then the specification service shall fail the check and name the need.
shall [x1: product "the product this bounded context belongs to" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x2: job, x3: need]
    in(x2, x1)
    depend on(subject: x3, object: x2)
    need(subject: x2, object: x3)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r118
From: b643 r118.

```reading
While this product holds a subdomain and no bounded context addresses the subdomain, when the person validates this specification, the specification service shall name the subdomain and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: subdomain]
    in(x2, x1)
    not [x3: bounded context]
      address(subject: x3, object: x2)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    name(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x7)
```

## r119
From: b643 r119.

```reading
While this bounded context holds a job and a subdomain serves the job and the job reaches no bounded context that addresses the subdomain, when the person validates this specification, the specification service shall name the subdomain and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: job, x3: subdomain]
    in(x2, x1)
    serve#2(subject: x3, object: x2)
    not [x4: bounded context]
      address(subject: x4, object: x3)
      reach(subject: x2, object: x4)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    name(e2, subject: x7, object: x3)
    complete(e3, subject: x7, object: x8)
```

## r120
From: b643 r120.

```reading
While this bounded context has a job and the job reaches a capability, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: rule `w_unserved_cap` (parameter)]
  while [x2: job, x3: capability]
    of(x2, x1)
    reach(subject: x2, object: x3)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    not [x7: capability]
      violate(subject: x7, object: x8)
      return(e2, subject: x6, object: x7)
```

## r121
From: b643 r121.

```reading
While this bounded context has a job and a capability has a port line, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x9: rule `w_unserved_cap` (parameter)]
  while [x2: job, x3: capability, x4: port line]
    of(x2, x1)
    of(x4, x3)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    not [x8: capability]
      violate(subject: x8, object: x9)
      return(e2, subject: x7, object: x8)
```

## r124
From: b695 r124.

```reading
While this product does not conform to the product form, when the person validates this specification, the specification service shall name this product and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x2: artifact the product form (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    not
      conforms(x1, x2)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    name(e2, subject: x5, object: x1)
    complete(e3, subject: x5, object: x6)
```

## r125
From: b724 r125.

```reading
While a driven port holds an operation that has an operation outcome and a core line that uses `reply-trigger` handles the operation outcome, when the person validates this specification, the specification service shall complete the request.
shall [x5: thing `reply-trigger` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: driven port, x2: operation, x3: operation outcome, x4: core line]
    of(x3, x2)
    in(x2, x1)
    use(subject: x4, object: x5)
    handle(subject: x4, object: x3)
  when
    request(e1, specification.check, subject: x6, object: x7)
  response
    complete(e2, subject: x8, object: x9)
```

## r126
From: b636 r126.

```reading
When the person obtains a contract from a bounded context with a version, the specification service shall retrieve the contract with the bounded context and the version.
shall [x1: agent the person (constant), x5: service the specification service (constant)]
  when [x2: contract, x3: bounded context, x4: version]
    request(e1, specification.obtain, subject: x1, object: x2, from: x3)
    param(e1, version, x4)
  response
    request(e2, contract registry.retrieve, subject: x5, object: x2)
    param(e2, bounded context, x3)
    param(e2, version, x4)
```

## r127
From: b636 r127.

```reading
When the person publishes a contract with a version, the specification service shall deposit the contract with the version.
shall [x1: agent the person (constant), x4: service the specification service (constant)]
  when [x2: contract, x3: version]
    request(e1, specification.publish, subject: x1, object: x2)
    param(e1, version, x3)
  response
    request(e2, contract registry.deposit, subject: x4, object: x2)
    param(e2, version, x3)
```

## r128
From: b636 r128.

```reading
When the contract registry service completes the request to deposit a contract, the specification service shall keep the contract.
shall [x1: service the contract registry service (constant), x4: service the specification service (constant)]
  when [x2: request, x3: contract]
    request(x2, contract registry.deposit, object: x3)
    complete(e1, subject: x1, object: x2)
  response
    keep(e2, subject: x4, object: x3)
```

## r129
From: b636 r129.

```reading
When the contract registry service returns the request to retrieve a contract, the specification service shall return the contract.
shall [x1: service the contract registry service (constant), x4: service the specification service (constant)]
  when [x2: request, x3: contract]
    request(x2, contract registry.retrieve, object: x3)
    return(e1, subject: x1, object: x2)
  response
    return(e2, subject: x4, object: x3)
```

## r130
From: b636 r130.

```reading
When the contract registry service refuses the request to retrieve a contract, the specification service shall name the version of the contract and change nothing.
shall [x1: service the contract registry service (constant), x4: service the specification service (constant)]
  when [x2: request, x3: contract]
    request(x2, contract registry.retrieve, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x5: version]
    of(x5, x3)
    name(e2, subject: x4, object: x5)
    not [x6: thing]
      change(e3, subject: x4, object: x6)
```

## r131
From: b636 r131.

```reading
When a downstream context fetches a contract with a version, the specification service shall retrieve the contract with the version.
shall [x4: service the specification service (constant)]
  when [x1: downstream context, x2: contract, x3: version]
    request(e1, specification.fetch, subject: x1, object: x2)
    param(e1, version, x3)
  response
    request(e2, contract registry.retrieve, subject: x4, object: x2)
    param(e2, version, x3)
```

## r132
From: b736 r132.

```reading
While a bounded context is not in the shop, if the person obtains a contract from the bounded context that no upstream entry identifies, then the specification service shall refuse the request and name the bounded context and the `bounded context not an upstream` reason.
shall [x2: shop "the shop the request is made in" (indexical), x3: agent the person (constant), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical), x8: reason `bounded context not an upstream` (parameter)]
  while [x1: bounded context]
    not
      in(x1, x2)
  if [x4: contract]
    not [x5: upstream entry]
      identify#2(subject: x5, object: x1)
    request(e1, specification.obtain, subject: x3, object: x4, from: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    name(e4, subject: x6, object: x8)
```

## r133
From: b736 r133.

```reading
While the health of a provider is `failing`, if the person obtains a contract from the provider that no adapter spec has, then the specification service shall refuse the request and name the provider and the `bounded context failing` reason.
shall [x2: agent the person (constant), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical), x7: reason `bounded context failing` (parameter)]
  while [x1: provider]
    health(x1) = `failing`
  if [x3: contract]
    not [x4: adapter spec]
      of(x1, x4)
    request(e1, specification.obtain, subject: x2, object: x3, from: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    name(e4, subject: x5, object: x7)
```

## r134
From: b736 r134.

```reading
When the contract registry service refuses the request to deposit a contract, the specification service shall name the version of the contract and change nothing.
shall [x1: service the contract registry service (constant), x4: service the specification service (constant)]
  when [x2: request, x3: contract]
    request(x2, contract registry.deposit, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x5: version]
    of(x5, x3)
    name(e2, subject: x4, object: x5)
    not [x6: thing]
      change(e3, subject: x4, object: x6)
```

## r135
From: b637 r135.

```reading
While an adapter spec realises the requirement id of a port line that governs an operation and the operation uses another operation and the adapter spec holds no contract that holds the operation, if the person validates the adapter spec, then the specification service shall fail the check and name the operation.
shall [x7: agent the person (constant), x8: service the specification service (constant), x9: check "the check the trigger makes" (indexical)]
  while [x1: adapter spec, x2: port line, x3: operation, x4: requirement id, x5: operation]
    govern(subject: x2, object: x3)
    of(x4, x2)
    realise(subject: x1, object: x4)
    distinct(x5, x3)
    use#2(subject: x3, object: x5)
    not [x6: contract]
      in(x5, x6)
      in(x6, x1)
  if
    request(e1, specification.check, subject: x7, object: x1)
  response
    fail(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x5)
```

## r136
From: b637 r136.

```reading
While an adapter spec realises the requirement id of a port line that governs an operation and the operation uses no operation, if the person validates the adapter spec, then the specification service shall fail the check and name the operation.
shall [x6: agent the person (constant), x7: service the specification service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: adapter spec, x2: port line, x3: operation, x4: requirement id]
    govern(subject: x2, object: x3)
    of(x4, x2)
    realise(subject: x1, object: x4)
    not [x5: operation]
      use#2(subject: x3, object: x5)
  if
    request(e1, specification.check, subject: x6, object: x1)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x3)
```

## r137
Retires: r91. From: b735 r137.

```reading
While an adapter spec has a provider, when the person obtains a contract from the provider, the specification service shall register the contract for the adapter spec with the provider.
shall [x3: agent the person (constant), x5: service the specification service (constant)]
  while [x1: adapter spec, x2: provider]
    of(x2, x1)
  when [x4: contract]
    request(e1, specification.obtain, subject: x3, object: x4, from: x2)
  response
    request(e2, contract registry.register, subject: x5, object: x4, for: x1)
    param(e2, provider, x2)
```

## r138
Retires: r100. From: b735 r138.

```reading
While an adapter spec has a provider and the provider has the `1.2.0` version and the provider has a contract that has the `1.3.0` version, when the person obtains a contract from the provider, the specification service shall register the contract for the adapter spec with the provider and the `1.2.0` version.
shall [x3: version `1.2.0` (parameter), x5: version `1.3.0` (parameter), x6: agent the person (constant), x8: service the specification service (constant)]
  while [x1: adapter spec, x2: provider, x4: contract]
    of(x2, x1)
    of(x3, x2)
    of(x5, x4)
    of(x4, x2)
  when [x7: contract]
    request(e1, specification.obtain, subject: x6, object: x7, from: x2)
  response
    request(e2, contract registry.register, subject: x8, object: x7, for: x1)
    param(e2, provider, x2)
    param(e2, version, x3)
```

## r139
From: b735 r139.

```reading
When the contract registry service completes the request to register a contract for an adapter spec, the specification service shall keep the contract.
shall [x1: service the contract registry service (constant), x5: service the specification service (constant)]
  when [x2: request, x3: contract, x4: adapter spec]
    request(x2, contract registry.register, object: x3, for: x4)
    complete(e1, subject: x1, object: x2)
  response
    keep(e2, subject: x5, object: x3)
```

## r140
From: b735 r140.

```reading
When the contract registry service refuses the request to register a contract for an adapter spec, the specification service shall name the adapter spec and change nothing.
shall [x1: service the contract registry service (constant), x5: service the specification service (constant)]
  when [x2: request, x3: contract, x4: adapter spec]
    request(x2, contract registry.register, object: x3, for: x4)
    refuse(e1, subject: x1, object: x2)
  response
    name(e2, subject: x5, object: x4)
    not [x6: thing]
      change(e3, subject: x5, object: x6)
```

## r141
From: b739 r141.

```reading
While an upstream entry identifies a bounded context and the upstream entry holds no shared store, if the person obtains a contract from the bounded context, then the specification service shall refuse the request and name the bounded context and the `bounded context unreachable` reason.
shall [x4: agent the person (constant), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical), x8: reason `bounded context unreachable` (parameter)]
  while [x1: upstream entry, x2: bounded context]
    identify#2(subject: x1, object: x2)
    not [x3: shared store]
      in(x3, x1)
  if [x5: contract]
    request(e1, specification.obtain, subject: x4, object: x5, from: x2)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x8)
```

## r142
From: b743 r142.

```reading
While an adapter spec has a provider, when the contract registry service refuses the request to register a contract for the adapter spec, the specification service shall deregister the contract for a different adapter spec that has the provider.
shall [x3: service the contract registry service (constant), x6: service the specification service (constant)]
  while [x1: adapter spec, x2: provider]
    of(x2, x1)
  when [x4: request, x5: contract]
    request(x4, contract registry.register, object: x5, for: x1)
    refuse(e1, subject: x3, object: x4)
  response [x7: adapter spec]
    distinct(x7, x1)
    of(x2, x7)
    request(e2, contract registry.deregister, subject: x6, object: x5, for: x7)
```

## r143
From: b754 r143.

```reading
When the contract registry service completes the request to deregister a contract for an adapter spec, the specification service shall change nothing.
shall [x1: service the contract registry service (constant), x5: service the specification service (constant)]
  when [x2: request, x3: contract, x4: adapter spec]
    request(x2, contract registry.deregister, object: x3, for: x4)
    complete(e1, subject: x1, object: x2)
  response
    not [x6: thing]
      change(e2, subject: x5, object: x6)
```

## r150
From: b796 r150.

```reading
While a frame of a term has a fixed phrase and the frame takes a noun phrase, when the person validates this specification, the specification service shall complete the request.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: frame, x2: term, x3: fixed phrase, x4: noun phrase]
    of(x1, x2)
    of(x3, x1)
    take(subject: x1, object: x4)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    complete(e2, subject: x7, object: x8)
```

## r151
From: b796 r151.

```reading
While a term has a frame that violates `v_t13`, if the person validates this specification, then the specification service shall fail the check and name the frame.
shall [x3: rule `v_t13` (parameter), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: term, x2: frame]
    violate(subject: x2, object: x3)
    of(x2, x1)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r154
From: b808 r154.

```reading
While an item holds a requirement that governs an operation, when the person validates this specification with the item, the specification service shall return no operation that violates `v_a5`.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: rule `v_a5` (parameter)]
  while [x1: item, x2: requirement, x3: operation]
    govern(subject: x2, object: x3)
    in(x2, x1)
  when
    request(e1, specification.check, subject: x4, object: x5)
    param(e1, item, x1)
  response
    not [x7: operation]
      violate(subject: x7, object: x8)
      return(e2, subject: x6, object: x7)
```

## r155
From: b808 r155.

```reading
While an item holds a requirement that violates a rule whose severity is `error`, if the person validates this specification with the item, then the specification service shall fail the check and name the rule.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: item, x2: requirement, x3: rule]
    severity(x3) = `error`
    violate(subject: x2, object: x3)
    in(x2, x1)
  if
    request(e1, specification.check, subject: x4, object: x5)
    param(e1, item, x1)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r156
From: b811 r156.

```reading
While a term has a frame that takes no noun phrase, if the person validates this specification, then the specification service shall fail the check and name the frame.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: term, x2: frame]
    not [x3: noun phrase]
      take(subject: x2, object: x3)
    of(x2, x1)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
```

## r157
From: b825 r157.

```reading
While a term means an element that the term does not fit, if the person validates this specification, then the specification service shall fail the check and name the term.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: term, x2: element]
    not
      fit(subject: x1, object: x2)
    mean(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r158
From: b840 r158.

```reading
While a term has a frame that does not end the term, if the person validates this specification, then the specification service shall fail the check and name the frame.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: term, x2: frame]
    not
      end#2(subject: x2, object: x1)
    of(x2, x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r159
From: b840 r159.

```reading
While a frame of a term has a slot and the slot refers to no term whose part of speech is `noun` and the slot refers to no term whose part of speech is `proper noun` and the slot refers to no parameter, if the person validates this specification, then the specification service shall fail the check and name the slot.
shall [x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: check "the check the trigger makes" (indexical)]
  while [x1: frame, x2: term, x3: slot]
    of(x1, x2)
    of(x3, x1)
    not [x4: term]
      part of speech(x4) = `noun`
      refer#4(subject: x3, to: x4)
    not [x5: term]
      part of speech(x5) = `proper noun`
      refer#4(subject: x3, to: x5)
    not [x6: parameter]
      refer#4(subject: x3, to: x6)
  if
    request(e1, specification.check, subject: x7, object: x8)
  response
    fail(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x3)
```

## r160
From: b848 r160.

```reading
While an item holds a term that violates a rule whose severity is `error`, if the person validates this specification with the item, then the specification service shall fail the check and name the term and the rule.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: item, x2: term, x3: rule]
    severity(x3) = `error`
    violate(subject: x2, object: x3)
    in(x2, x1)
  if
    request(e1, specification.check, subject: x4, object: x5)
    param(e1, item, x1)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x3)
```

## r161
From: b849 r161.

```reading
While this bounded context holds a job and the job has a product actor and no agent plays the product actor, when the person validates this specification, the specification service shall name the product actor and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x2: job, x3: product actor]
    in(x2, x1)
    of(x3, x2)
    not [x4: agent]
      play(subject: x4, object: x3)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    name(e2, subject: x7, object: x3)
    complete(e3, subject: x7, object: x8)
```

## r162
From: b847 r162.

```reading
While a term redefines the `request` pack and the term does not violate `v_t15`, when the person validates this specification, the specification service shall return no term that violates `v_t6` and complete the request.
shall [x2: pack `request` (constant), x3: rule `v_t15` (parameter), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: rule `v_t6` (parameter), x9: request "the request the trigger makes" (indexical)]
  while [x1: term]
    redefine(subject: x1, object: x2)
    not
      violate(subject: x1, object: x3)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    not [x7: term]
      violate(subject: x7, object: x8)
      return(e2, subject: x6, object: x7)
    complete(e3, subject: x6, object: x9)
```

## r163
From: b847 r163.

```reading
While a term redefines the `request` pack and the term violates `v_t15`, if the person validates this specification, then the specification service shall fail the check and name the term and the pack.
shall [x2: pack `request` (constant), x3: rule `v_t15` (parameter), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: term]
    redefine(subject: x1, object: x2)
    violate(subject: x1, object: x3)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    name(e4, subject: x6, object: x2)
```

## r164
From: b871 r164.

```reading
While an item holds no requirement that violates a rule whose severity is `error`, when the person validates this specification with the item, the specification service shall complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: item]
    not [x2: requirement, x3: rule]
      severity(x3) = `error`
      violate(subject: x2, object: x3)
      in(x2, x1)
  when
    request(e1, specification.check, subject: x4, object: x5)
    param(e1, item, x1)
  response
    complete(e2, subject: x6, object: x7)
```

## r165
From: b871 r165.

```reading
While an item holds a port line that governs an operation and every port line that governs the operation is in the item and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, if the person validates this specification with the item, then the specification service shall fail the check and name the operation outcome.
shall [x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: check "the check the trigger makes" (indexical)]
  while [x1: item, x2: port line, x3: operation, x5: operation outcome]
    govern(subject: x2, object: x3)
    in(x2, x1)
    every [x4: port line]
      govern(subject: x4, object: x3)
      scope
        in(x4, x1)
    of(x5, x3)
    not [x6: core line]
      handle(subject: x6, object: x5)
    not [x7: port line]
      exclude(subject: x7, object: x5)
  if
    request(e1, specification.check, subject: x8, object: x9)
    param(e1, item, x1)
  response
    fail(e2, subject: x10, object: x11)
    name(e3, subject: x10, object: x5)
```

## r167
From: b871 r167.

```reading
While this specification holds a requirement that violates a rule whose severity is `error` and no item holds the requirement, when the person validates this specification with an item, the specification service shall not return the requirement.
shall [x1: specification "the specification of this bounded context" (indexical), x5: agent the person (constant), x7: service the specification service (constant)]
  while [x2: requirement, x3: rule]
    severity(x3) = `error`
    violate(subject: x2, object: x3)
    in(x2, x1)
    not [x4: item]
      in(x2, x4)
  when [x6: item]
    request(e1, specification.check, subject: x5, object: x1)
    param(e1, item, x6)
  response
    not
      return(e2, subject: x7, object: x2)
```

## r168
From: b871 r168.

```reading
While a workspace has a specification and the workspace has a feature generator and the feature generator is `unresponsive`, if the batches service applies an item to the specification, then the specification service shall refuse the request and name the feature generator.
shall [x4: service the batches service (constant), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: workspace, x2: specification, x3: feature generator]
    of(x2, x1)
    of(x3, x1)
    responsiveness(x3) = `unresponsive`
  if [x5: item]
    request(e1, specification.apply, subject: x4, object: x5, to: x2)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r169
Retires: r69. From: b790 r169.

```reading
While a driven port holds an operation and no adapter contract holds an operation table of the operation, when the person validates this specification, the specification service shall complete the request.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: driven port, x2: operation]
    in(x2, x1)
    not [x3: adapter contract, x4: operation table]
      of(x4, x2)
      in(x4, x3)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    complete(e2, subject: x7, object: x8)
```

## r170
Retires: r101. From: b790 r170.

```reading
While a module holds a lifecycle and the lifecycle has a transition and another module holds an operation that performs the transition, if the person validates this specification, then the specification service shall fail the check and name the transition.
shall [x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: check "the check the trigger makes" (indexical)]
  while [x1: module, x2: lifecycle, x3: transition, x4: module, x5: operation]
    in(x2, x1)
    of(x3, x2)
    distinct(x4, x1)
    perform(subject: x5, object: x3)
    in(x5, x4)
  if
    request(e1, specification.check, subject: x6, object: x7)
  response
    fail(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
```

## r171
Retires: r145. From: b790 r171.

```reading
While a module holds an element that refers to a term and the term means an element that another module holds, when the person reports on the shop, the specification service shall return a coupling of the module and name the element.
shall [x6: agent the person (constant), x7: shop "the shop the request is made in" (indexical), x8: service the specification service (constant)]
  while [x1: module, x2: element, x3: term, x4: element, x5: module]
    refer#3(subject: x2, to: x3)
    in(x2, x1)
    distinct(x5, x1)
    in(x4, x5)
    mean(subject: x3, object: x4)
  when
    request(e1, specification.report coupling, subject: x6, on: x7)
  response [x9: coupling]
    of(x9, x5)
    return(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x4)
```

## r172
Retires: r146. From: b790 r172.

```reading
While a module holds a capability and the capability has a requirement that uses a term and another module holds the term, when the person reports on the shop, the specification service shall return a coupling of the module that holds the requirement.
shall [x6: agent the person (constant), x7: shop "the shop the request is made in" (indexical), x8: service the specification service (constant)]
  while [x1: module, x2: capability, x3: requirement, x4: term, x5: module]
    in(x2, x1)
    use(subject: x3, object: x4)
    of(x3, x2)
    distinct(x5, x1)
    in(x4, x5)
  when
    request(e1, specification.report coupling, subject: x6, on: x7)
  response [x9: coupling]
    of(x9, x5)
    in(x3, x9)
    return(e2, subject: x8, object: x9)
```

## r173
Retires: r147. From: b790 r173.

```reading
While a module holds a Python file and the Python file imports a Python file that another module holds, when the person reports on the shop, the specification service shall return a coupling of the module and name the Python file.
shall [x5: agent the person (constant), x6: shop "the shop the request is made in" (indexical), x7: service the specification service (constant)]
  while [x1: module, x2: Python file, x3: Python file, x4: module]
    in(x2, x1)
    distinct(x4, x1)
    in(x3, x4)
    import(subject: x2, object: x3)
  when
    request(e1, specification.report coupling, subject: x5, on: x6)
  response [x8: coupling]
    of(x8, x4)
    return(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x3)
```

## r174
Retires: r149. From: b790 r174.

```reading
While a module holds a term that has a word and the term means an element that another module holds, when the person reports on the shop, the specification service shall return a coupling of the module and name the word.
shall [x6: agent the person (constant), x7: shop "the shop the request is made in" (indexical), x8: service the specification service (constant)]
  while [x1: module, x2: term, x3: word, x4: element, x5: module]
    of(x3, x2)
    in(x2, x1)
    distinct(x5, x1)
    in(x4, x5)
    mean(subject: x2, object: x4)
  when
    request(e1, specification.report coupling, subject: x6, on: x7)
  response [x9: coupling]
    of(x9, x5)
    return(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
```

## r175
Retires: r148. From: b790 r175.

```reading
While a module holds an element and the module holds a term that means the element and the term has a word and another module holds an element and the module holds a term that means the element and the term has the word, when the person reports on the shop, the specification service shall return a coupling of the module that holds a homonym that has the word.
shall [x8: agent the person (constant), x9: shop "the shop the request is made in" (indexical), x10: service the specification service (constant)]
  while [x1: module, x2: element, x3: term, x4: word, x5: module, x6: element, x7: term]
    in(x2, x1)
    mean(subject: x3, object: x2)
    in(x3, x1)
    of(x4, x3)
    distinct(x5, x1)
    in(x6, x5)
    mean(subject: x7, object: x6)
    in(x7, x5)
    of(x4, x7)
  when
    request(e1, specification.report coupling, subject: x8, on: x9)
  response [x11: coupling, x12: homonym]
    of(x11, x5)
    of(x4, x12)
    in(x12, x11)
    return(e2, subject: x10, object: x11)
```

## r176
Retires: r166. From: b790 r176.

```reading
While a module holds a lifecycle and the lifecycle has a transition and another module holds an operation that performs the transition and an item holds a core line that uses the operation, if the person validates this specification with the item, then the specification service shall fail the check and name the core line and `v_m9`.
shall [x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: check "the check the trigger makes" (indexical), x12: thing `v_m9` (parameter)]
  while [x1: module, x2: lifecycle, x3: transition, x4: module, x5: operation, x6: item, x7: core line]
    in(x2, x1)
    of(x3, x2)
    distinct(x4, x1)
    perform(subject: x5, object: x3)
    in(x5, x4)
    use(subject: x7, object: x5)
    in(x7, x6)
  if
    request(e1, specification.check, subject: x8, object: x9)
    param(e1, item, x6)
  response
    fail(e2, subject: x10, object: x11)
    name(e3, subject: x10, object: x7)
    name(e4, subject: x10, object: x12)
```

## r177
From: b930 r177.

```reading
While a file does not conform to the kind form, if the person validates this specification, then the specification service shall fail the check and name the file.
shall [x2: artifact the kind form (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: file]
    not
      conforms(x1, x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r178
From: b930 r178.

```reading
While a file does not conform to the id type form, if the person validates this specification, then the specification service shall fail the check and name the file.
shall [x2: artifact the id type form (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: file]
    not
      conforms(x1, x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r179
From: b930 r179.

```reading
While a file does not conform to the frontmatter form, if the person validates this specification, then the specification service shall fail the check and name the file.
shall [x2: artifact the frontmatter form (constant), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: file]
    not
      conforms(x1, x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r180
From: b681 r180.

```reading
While this product holds a bounded context that addresses no subdomain, when the person validates this specification, the specification service shall name the bounded context and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: bounded context]
    not [x3: subdomain]
      address(subject: x2, object: x3)
    in(x2, x1)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    name(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x7)
```

## r181
From: b682 r181.

```reading
While this product holds a third-party provider that addresses a core subdomain, when the person validates this specification, the specification service shall name the third-party provider and complete the request.
shall [x1: product "the product this bounded context belongs to" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: third-party provider, x3: core subdomain]
    address(subject: x2, object: x3)
    in(x2, x1)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    name(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x7)
```

## r182
From: b621 r182.

```reading
While an adapter spec holds a contract that does not conform to the contract form, if the person validates the adapter spec, then the specification service shall fail the check and name the contract.
shall [x3: artifact the contract form (constant), x4: agent the person (constant), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: adapter spec, x2: contract]
    not
      conforms(x2, x3)
    in(x2, x1)
  if
    request(e1, specification.check, subject: x4, object: x1)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r183
From: b927 r183.

```reading
While this specification has an old modules folder that holds a model file, if the person validates this specification, then the specification service shall fail the check and name the old modules folder.
shall [x1: specification "the specification of this bounded context" (indexical), x4: agent the person (constant), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x2: old modules folder, x3: model file]
    in(x3, x2)
    of(x2, x1)
  if
    request(e1, specification.check, subject: x4, object: x1)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r184
From: b1170 r184.

```reading
While a capability violates a rule whose severity is `warning` and the rule has a remedy, when the person validates this specification, the specification service shall name the rule and the remedy of the rule and complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: capability, x2: rule, x3: remedy]
    severity(x2) = `warning`
    violate(subject: x1, object: x2)
    of(x3, x2)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response [x7: remedy]
    name(e2, subject: x6, object: x2)
    of(x7, x2)
    name(e3, subject: x6, object: x7)
    complete(e4, subject: x6, object: x8)
```

## r185
From: b101 r185.

```reading
While the status of a capability is `retired` and no design-decision retires the capability, if the person validates this specification, then the specification service shall fail the check and name the capability.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: capability]
    status(x1) = `retired`
    not [x2: design-decision]
      retire#2(subject: x2, object: x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r186
From: b101 r186.

```reading
While the status of a capability is `retired` and the capability has a requirement, if the person validates this specification, then the specification service shall fail the check and name the requirement.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: capability, x2: requirement]
    status(x1) = `retired`
    of(x2, x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r187
From: b101 r187.

```reading
While a capability that this specification does not hold replaces a capability, if the person validates this specification, then the specification service shall fail the check and name the capability.
shall [x2: specification "the specification of this bounded context" (indexical), x4: agent the person (constant), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: capability, x3: capability]
    not
      in(x1, x2)
    replace(subject: x1, object: x3)
  if
    request(e1, specification.check, subject: x4, object: x2)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r188
From: b101 r188.

```reading
While the status of a capability is `retired` and a design-decision retires the capability and the capability has no requirement, when the person validates this specification, the specification service shall complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: capability, x2: design-decision]
    status(x1) = `retired`
    retire#2(subject: x2, object: x1)
    not [x3: requirement]
      of(x3, x1)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    complete(e2, subject: x6, object: x7)
```

## r189
From: b206 r189.

```reading
While the base grammar has a term and an element refers to the term, when the person validates this specification, the specification service shall complete the request.
shall [x1: base grammar "the base grammar of the plugin" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: term, x3: element]
    of(x2, x1)
    refer#3(subject: x3, to: x2)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    complete(e2, subject: x6, object: x7)
```

## r190
From: b206 r190.

```reading
While the base grammar has a term and an element belongs to an element that the term spells and no term means the element, when the person validates this specification, the specification service shall complete the request.
shall [x1: base grammar "the base grammar of the plugin" (indexical), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x2: term, x3: element, x4: element]
    of(x2, x1)
    spell(subject: x2, object: x4)
    belong(subject: x3, to: x4)
    not [x5: term]
      mean(subject: x5, object: x4)
  when
    request(e1, specification.check, subject: x6, object: x7)
  response
    complete(e2, subject: x8, object: x9)
```

## r191
From: b111 r191.

```reading
While a frame of a term has a slot that refers to a term whose word begins with a preposition, when the person validates this specification, the specification service shall complete the request.
shall [x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: frame, x2: term, x3: slot, x4: term, x5: word, x6: preposition]
    of(x1, x2)
    of(x5, x4)
    begin with(subject: x5, object: x6)
    refer#4(subject: x3, to: x4)
    of(x3, x1)
  when
    request(e1, specification.check, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r192
From: b186 r192.

```reading
While a relation has a relation phrase that stands for no preposition and no term means the relation, when the person validates this specification, the specification service shall name the relation and complete the request.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: relation, x2: relation phrase]
    not [x3: preposition]
      stand(subject: x2, for: x3)
    of(x2, x1)
    not [x4: term]
      mean(subject: x4, object: x1)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    name(e2, subject: x7, object: x1)
    complete(e3, subject: x7, object: x8)
```

## r193
From: i1229 r193.

```reading
While a driven port holds an operation that has an operation outcome and a core line that uses `reply-reason` handles the operation outcome, when the person validates this specification, the specification service shall complete the request.
shall [x5: thing `reply-reason` (parameter), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x1: driven port, x2: operation, x3: operation outcome, x4: core line]
    of(x3, x2)
    in(x2, x1)
    use(subject: x4, object: x5)
    handle(subject: x4, object: x3)
  when
    request(e1, specification.check, subject: x6, object: x7)
  response
    complete(e2, subject: x8, object: x9)
```

## r194
From: i1229 r194.

```reading
While a driven port holds an operation that has an operation outcome and a core line that uses `reply-reason` has a replied reason that the operation outcome does not have and no core line handles the operation outcome and no port line excludes the operation outcome, if the person validates this specification, then the specification service shall fail the check and name the operation outcome.
shall [x5: thing `reply-reason` (parameter), x9: agent the person (constant), x10: specification "the specification of this bounded context" (indexical), x11: service the specification service (constant), x12: check "the check the trigger makes" (indexical)]
  while [x1: driven port, x2: operation, x3: operation outcome, x4: core line, x6: replied reason]
    of(x3, x2)
    in(x2, x1)
    use(subject: x4, object: x5)
    not
      of(x6, x3)
    of(x6, x4)
    not [x7: core line]
      handle(subject: x7, object: x3)
    not [x8: port line]
      exclude(subject: x8, object: x3)
  if
    request(e1, specification.check, subject: x9, object: x10)
  response
    fail(e2, subject: x11, object: x12)
    name(e3, subject: x11, object: x3)
```

## r195
From: i1230 r195.

```reading
While a driven port holds an operation and a core line that uses `response-request` uses the operation and the response of the core line has no parameter, when the person validates this specification, the specification service shall complete the request.
shall [x4: thing `response-request` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: driven port, x2: operation, x3: core line, x5: response]
    in(x2, x1)
    use(subject: x3, object: x4)
    use(subject: x3, object: x2)
    of(x5, x3)
    not [x6: parameter]
      of(x6, x5)
  when
    request(e1, specification.check, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r196
From: i1230 r196.

```reading
While a requirement uses `response-request` and the requirement uses an operation and the response of the requirement has no parameter and no requirement governs the operation, when the person validates this specification, the specification service shall complete the request.
shall [x2: thing `response-request` (parameter), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x3: operation, x4: response]
    use(subject: x1, object: x2)
    use(subject: x1, object: x3)
    of(x4, x1)
    not [x5: parameter]
      of(x5, x4)
    not [x6: requirement]
      govern(subject: x6, object: x3)
  when
    request(e1, specification.check, subject: x7, object: x8)
  response
    complete(e2, subject: x9, object: x10)
```

## r199
From: i1260 r199.

```reading
While this specification holds two graph declarations for an operation, if the person validates this specification, then the specification service shall fail the check and name the operation.
shall [x1: specification "the specification of this bounded context" (indexical), x5: agent the person (constant), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x2: graph declaration, x3: operation, x4: graph declaration]
    for(x2, x3)
    in(x2, x1)
    distinct(x4, x2)
    for(x4, x3)
    in(x4, x1)
  if
    request(e1, specification.check, subject: x5, object: x1)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r200
From: i1260 r200.

```reading
While this specification holds a graph declaration for an operation and no domain model holds the operation, if the person validates this specification, then the specification service shall fail the check and name the graph declaration and the operation.
shall [x1: specification "the specification of this bounded context" (indexical), x5: agent the person (constant), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x2: graph declaration, x3: operation]
    for(x2, x3)
    in(x2, x1)
    not [x4: domain model]
      in(x3, x4)
  if
    request(e1, specification.check, subject: x5, object: x1)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x3)
```

## r201
From: i1413 r201.

```reading
While a graph declaration holds a requirement that requests an operation that has no graph declaration and no adapter contract holds a node binding for the operation, if the person validates this specification, then the specification service shall fail the check and name the operation.
shall [x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: check "the check the trigger makes" (indexical)]
  while [x1: graph declaration, x2: requirement, x3: operation]
    not [x4: graph declaration]
      of(x4, x3)
    request(subject: x2, object: x3)
    in(x2, x1)
    not [x5: adapter contract, x6: node binding]
      for(x6, x3)
      in(x6, x5)
  if
    request(e1, specification.check, subject: x7, object: x8)
  response
    fail(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x3)
```

## r202
From: i1413 r202.

```reading
While an adapter contract holds a node binding for an operation and no domain model holds the operation, if the person validates this specification, then the specification service shall fail the check and name the node binding and the operation.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: adapter contract, x2: node binding, x3: operation]
    for(x2, x3)
    in(x2, x1)
    not [x4: domain model]
      in(x3, x4)
  if
    request(e1, specification.check, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
    name(e4, subject: x7, object: x3)
```

## r203
From: i1413 r203.

```reading
While an adapter contract holds a node binding for an operation and no graph declaration holds a requirement that requests the operation, if the person validates this specification, then the specification service shall fail the check and name the node binding.
shall [x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: check "the check the trigger makes" (indexical)]
  while [x1: adapter contract, x2: node binding, x3: operation]
    for(x2, x3)
    in(x2, x1)
    not [x4: graph declaration, x5: requirement]
      request(subject: x5, object: x3)
      in(x5, x4)
  if
    request(e1, specification.check, subject: x6, object: x7)
  response
    fail(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x2)
```

## r204
From: i1598 r204.

```reading
While an aggregate holds an element that no domain model holds, if the person validates this specification, then the specification service shall fail the check and name the aggregate and the element.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: aggregate, x2: element]
    not [x3: domain model]
      in(x2, x3)
    in(x2, x1)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    name(e4, subject: x6, object: x2)
```

## r205
From: i1598 r205.

```reading
While two aggregates hold an element, if the person validates this specification, then the specification service shall fail the check and name the element.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: aggregate, x3: element, x2: aggregate]
    in(x3, x1)
    distinct(x2, x1)
    in(x3, x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r206
From: i1598 r206.

```reading
While this specification holds a use case for an operation and no domain model holds the operation, if the person validates this specification, then the specification service shall fail the check and name the use case and the operation.
shall [x1: specification "the specification of this bounded context" (indexical), x5: agent the person (constant), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x2: use case, x3: operation]
    for(x2, x3)
    in(x2, x1)
    not [x4: domain model]
      in(x3, x4)
  if
    request(e1, specification.check, subject: x5, object: x1)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    name(e4, subject: x6, object: x3)
```

## r207
From: i1598 r207.

```reading
While this specification holds two use cases for an operation, if the person validates this specification, then the specification service shall fail the check and name the operation.
shall [x1: specification "the specification of this bounded context" (indexical), x5: agent the person (constant), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x2: use case, x3: operation, x4: use case]
    for(x2, x3)
    in(x2, x1)
    distinct(x4, x2)
    for(x4, x3)
    in(x4, x1)
  if
    request(e1, specification.check, subject: x5, object: x1)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r208
From: i1598 r208.

```reading
While a use case adds an element that no aggregate holds, if the person validates this specification, then the specification service shall fail the check and name the use case and the element.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: use case, x2: element]
    not [x3: aggregate]
      in(x2, x3)
    add#4(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    name(e4, subject: x6, object: x2)
```

## r209
From: i1598 r209.

```reading
While a use case removes an element that no aggregate holds, if the person validates this specification, then the specification service shall fail the check and name the use case and the element.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: use case, x2: element]
    not [x3: aggregate]
      in(x2, x3)
    remove(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    name(e4, subject: x6, object: x2)
```

## r210
From: i1598 r210.

```reading
While a use case adds an element and an aggregate holds the element, when the person validates this specification, the specification service shall complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: use case, x2: element, x3: aggregate]
    add#4(subject: x1, object: x2)
    in(x2, x3)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    complete(e2, subject: x6, object: x7)
```

## r211
From: i1599 r211.

```reading
While an aggregate has a root and no domain model holds the root, if the person validates this specification, then the specification service shall fail the check and name the aggregate.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: aggregate, x2: root]
    of(x2, x1)
    not [x3: domain model]
      in(x2, x3)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
```

## r212
From: i1599 r212.

```reading
While a requirement restates a derived requirement, if the person validates this specification, then the specification service shall fail the check and name the requirement and the derived requirement.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: requirement, x2: derived requirement]
    restate#2(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    name(e4, subject: x5, object: x2)
```

## r213
From: i1600 r213.

```reading
While a derived requirement has no parse, if the person validates this specification, then the specification service shall fail the check and name the derived requirement.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: derived requirement]
    not [x2: parse]
      of(x2, x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r214
From: i1600 r214.

```reading
While a derived requirement gives a reason, when the person validates this specification, the specification service shall complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: derived requirement, x2: reason]
    give(subject: x1, object: x2)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    complete(e2, subject: x5, object: x6)
```

## r215
From: i1604 r215.

```reading
While a use case removes an element and an aggregate holds the element and the element reaches the element, when the person validates this specification, the specification service shall complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: use case, x2: element, x3: aggregate]
    remove(subject: x1, object: x2)
    in(x2, x3)
    reach#4(subject: x2, object: x2)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    complete(e2, subject: x6, object: x7)
```

## r216
From: i1607 r216.

```reading
While a feature has a scenario and a derived requirement has the scenario, when the person validates this specification, the specification service shall complete the request.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: feature, x2: scenario, x3: derived requirement]
    of(x2, x1)
    of(x2, x3)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    complete(e2, subject: x6, object: x7)
```

## r218
From: i1633 r218.

```reading
While a context request addresses this bounded context and the context request does not originate from this bounded context and the context request has a thread, when the person validates this specification, the specification service shall return no context request that violates `v17`.
shall [x2: bounded context "the bounded context the request is made in" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: rule `v17` (parameter)]
  while [x1: context request, x3: thread]
    address#2(subject: x1, object: x2)
    not
      originate(subject: x1, from: x2)
    of(x3, x1)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    not [x7: context request]
      violate(subject: x7, object: x8)
      return(e2, subject: x6, object: x7)
```

## r219
From: i1661 r219.

```reading
While a context request originates from this bounded context and the context request addresses another bounded context, when the person validates this specification, the specification service shall return no context request that violates `v3`.
shall [x2: bounded context "the bounded context the request is made in" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x8: rule `v3` (parameter)]
  while [x1: context request, x3: bounded context]
    originate(subject: x1, from: x2)
    distinct(x3, x2)
    address#2(subject: x1, object: x3)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    not [x7: context request]
      violate(subject: x7, object: x8)
      return(e2, subject: x6, object: x7)
```

## r220
From: i1662 r220.

```reading
While a context request has a job-thread, when the person validates this specification, the specification service shall return no context request that violates `v17`.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x7: rule `v17` (parameter)]
  while [x1: context request, x2: job-thread]
    of(x2, x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    not [x6: context request]
      violate(subject: x6, object: x7)
      return(e2, subject: x5, object: x6)
```

## r221
From: i1666 r221.

```reading
While a context request addresses this bounded context and the context request originates from no bounded context and the context request has a thread, when the person validates this specification, the specification service shall return no context request that violates `v17`.
shall [x2: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x9: rule `v17` (parameter)]
  while [x1: context request, x4: thread]
    address#2(subject: x1, object: x2)
    not [x3: bounded context]
      originate(subject: x1, from: x3)
    of(x4, x1)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    not [x8: context request]
      violate(subject: x8, object: x9)
      return(e2, subject: x7, object: x8)
```

## r222
From: i1667 r222.

```reading
While a record concerns an initiative, when the person validates this specification, the specification service shall return no record that violates `v10c`.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x7: rule `v10c` (parameter)]
  while [x1: record, x2: initiative]
    concern(subject: x1, object: x2)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    not [x6: record]
      violate(subject: x6, object: x7)
      return(e2, subject: x5, object: x6)
```

## r223
From: i1667 r223.

```reading
While an observation concerns an initiative, when the person validates this specification, the specification service shall return no observation that violates `v10c`.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x7: rule `v10c` (parameter)]
  while [x1: observation, x2: initiative]
    concern#3(subject: x1, object: x2)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    not [x6: observation]
      violate(subject: x6, object: x7)
      return(e2, subject: x5, object: x6)
```

## r224
From: i1665 r224.

```reading
While a capability has no language, if the person validates this specification, then the specification service shall fail the check and name the capability.
shall [x2: agent the person (constant), x3: specification "the specification of this bounded context" (indexical), x4: service the specification service (constant), x5: check "the check the trigger makes" (indexical)]
  while [x1: capability]
    language(x1) = none
  if
    request(e1, specification.check, subject: x2, object: x3)
  response
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r225
From: i1668 r225.

```reading
While the cli of this bounded context is `absent` and the domain model holds an operation and no adapter contract holds an operation table of the operation, when the person validates this specification, the specification service shall complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x2: domain model "the domain model of this bounded context" (indexical), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: request "the request the trigger makes" (indexical)]
  while [x3: operation]
    cli(x1) = `absent`
    in(x3, x2)
    not [x4: adapter contract, x5: operation table]
      of(x5, x3)
      in(x5, x4)
  when
    request(e1, specification.check, subject: x6, object: x7)
  response
    complete(e2, subject: x8, object: x9)
```

## r227
From: i1682 r227.

```reading
While a term has a location definition, when the person validates this specification, the specification service shall name the term and complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: term, x2: location definition]
    of(x2, x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    name(e2, subject: x5, object: x1)
    complete(e3, subject: x5, object: x6)
```

## r228
From: i1682 r228.

```reading
While a definition of a term uses an id form and no id follows the id form, when the person validates this specification, the specification service shall name the term and the id form and complete the request.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: definition, x2: term, x3: id form]
    of(x1, x2)
    use(subject: x1, object: x3)
    not [x4: id]
      follow#4(subject: x4, object: x3)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    name(e2, subject: x7, object: x2)
    name(e3, subject: x7, object: x3)
    complete(e4, subject: x7, object: x8)
```

## r229
From: i1682 r229.

```reading
While a design-decision revises a term and the term predates the design-decision, when the person validates this specification, the specification service shall name the term and the design-decision and complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: design-decision, x2: term]
    revise(subject: x1, object: x2)
    predate(subject: x2, object: x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    name(e2, subject: x5, object: x2)
    name(e3, subject: x5, object: x1)
    complete(e4, subject: x5, object: x6)
```

## r230
Retires: r226. From: i1699 r230.

```reading
While the domain model holds a model object and no term whose part of speech is `noun` means the model object and no term whose part of speech is `proper noun` means the model object and no term of a pack that this bounded context imports means the model object, when the person validates this specification, the specification service shall name the model object and complete the request.
shall [x1: domain model "the domain model of this bounded context" (indexical), x7: bounded context "the bounded context the request is made in" (indexical), x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x2: model object]
    in(x2, x1)
    not [x3: term]
      part of speech(x3) = `noun`
      mean(subject: x3, object: x2)
    not [x4: term]
      part of speech(x4) = `proper noun`
      mean(subject: x4, object: x2)
    not [x5: term, x6: pack]
      import#2(subject: x7, object: x6)
      of(x5, x6)
      mean(subject: x5, object: x2)
  when
    request(e1, specification.check, subject: x8, object: x9)
  response
    name(e2, subject: x10, object: x2)
    complete(e3, subject: x10, object: x11)
```

## r231
From: i1701 r231.

```reading
While a relation row violates `v_t10`, if the person validates this specification, then the specification service shall fail the check and name the relation row.
shall [x2: rule `v_t10` (parameter), x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: relation row]
    violate(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r239
Retires: r233. From: i1769 r239.

```reading
If the person validates this specification with a capability that has a requirement group, then the specification service shall refuse the request and name the capability.
shall [x1: agent the person (constant), x2: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x3: capability, x4: requirement group]
    of(x4, x3)
    request(e1, specification.check, subject: x1, object: x2)
    param(e1, capability, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r240
Retires: r110. From: i1777 r240.

```reading
While this bounded context has a job and a requirement of a capability serves the job, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x9: rule `w_unserved_cap` (parameter)]
  while [x2: job, x3: requirement, x4: capability]
    of(x2, x1)
    of(x3, x4)
    serve#4(subject: x3, object: x2)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    not [x8: capability]
      violate(subject: x8, object: x9)
      return(e2, subject: x7, object: x8)
```

## r241
Retires: r123. From: i1777 r241.

```reading
While a requirement serves a job and this bounded context has the job and another bounded context holds the job, if the person validates this specification, then the specification service shall fail the check and name the job.
shall [x3: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: requirement, x2: job, x4: bounded context]
    serve#4(subject: x1, object: x2)
    of(x2, x3)
    distinct(x4, x3)
    in(x2, x4)
  if
    request(e1, specification.check, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r242
Retires: r115. From: i1777 r242.

```reading
While this bounded context holds a job and no requirement serves the job, when the person validates this specification, the specification service shall name the job and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: job]
    in(x2, x1)
    not [x3: requirement]
      serve#4(subject: x3, object: x2)
  when
    request(e1, specification.check, subject: x4, object: x5)
  response
    name(e2, subject: x6, object: x2)
    complete(e3, subject: x6, object: x7)
```

## r243
Retires: r122. From: i1777 r243.

```reading
While this bounded context has a job and a requirement serves the job and the group of a capability is `guarantees`, when the person validates this specification, the specification service shall return no capability that violates `w_unserved_cap`.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x9: rule `w_unserved_cap` (parameter)]
  while [x2: job, x3: requirement, x4: capability]
    of(x2, x1)
    serve#4(subject: x3, object: x2)
    group(x4) = `guarantees`
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    not [x8: capability]
      violate(subject: x8, object: x9)
      return(e2, subject: x7, object: x8)
```

## r244
Retires: r152. From: i1777 r244.

```reading
While this bounded context holds a job and an item holds a requirement that serves the job, when the person validates this specification with the item, the specification service shall return no job that violates `w_unserved_job`.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x9: rule `w_unserved_job` (parameter)]
  while [x2: job, x3: item, x4: requirement]
    in(x2, x1)
    serve#4(subject: x4, object: x2)
    in(x4, x3)
  when
    request(e1, specification.check, subject: x5, object: x6)
    param(e1, item, x3)
  response
    not [x8: job]
      violate(subject: x8, object: x9)
      return(e2, subject: x7, object: x8)
```

## r245
Retires: r153. From: i1777 r245.

```reading
While an item holds a requirement, when the person validates this specification with the item, the specification service shall return no requirement that violates `v_s3`.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x7: rule `v_s3` (parameter)]
  while [x1: item, x2: requirement]
    in(x2, x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
    param(e1, item, x1)
  response
    not [x6: requirement]
      violate(subject: x6, object: x7)
      return(e2, subject: x5, object: x6)
```

## r246
Retires: r217. From: i1777 r246.

```reading
While a feature has a scenario that no requirement has and no derived requirement has the scenario, if the person validates this specification, then the specification service shall fail the check and name the scenario.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: feature, x2: scenario]
    not [x3: requirement]
      of(x2, x3)
    of(x2, x1)
    not [x4: derived requirement]
      of(x2, x4)
  if
    request(e1, specification.check, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
```

## r247
Retires: r232. From: i1777 r247.

```reading
While a capability has a requirement and nothing violates a rule, when the person validates this specification, the specification service shall return `0 violations` and complete the request.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: thing `0 violations` (parameter), x9: request "the request the trigger makes" (indexical)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
    not [x3: thing, x4: rule]
      violate(subject: x3, object: x4)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    return(e2, subject: x7, object: x8)
    complete(e3, subject: x7, object: x9)
```

## r248
Retires: r234. From: i1777 r248.

```reading
While a capability has a requirement and a scenario of the feature of the capability refers to no requirement id, if the person validates this specification, then the specification service shall fail the check and name the scenario and `v_s1`.
shall [x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: check "the check the trigger makes" (indexical), x10: thing `v_s1` (parameter)]
  while [x1: capability, x2: requirement, x3: scenario, x4: feature]
    of(x2, x1)
    of(x4, x1)
    of(x3, x4)
    not [x5: requirement id]
      refer(subject: x3, to: x5)
  if
    request(e1, specification.check, subject: x6, object: x7)
  response
    fail(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
    name(e4, subject: x8, object: x10)
```

## r249
Retires: r235. From: i1777 r249.

```reading
While a capability has a requirement and a scenario of the feature of the capability refers to at least two requirement ids, if the person validates this specification, then the specification service shall fail the check and name the scenario and `v_s2`.
shall [x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x9: check "the check the trigger makes" (indexical), x10: thing `v_s2` (parameter)]
  while [x1: capability, x2: requirement, x3: scenario, x4: feature]
    of(x2, x1)
    of(x4, x1)
    of(x3, x4)
    count at least 2 [x5: requirement id]
      scope
        refer(subject: x3, to: x5)
  if
    request(e1, specification.check, subject: x6, object: x7)
  response
    fail(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x3)
    name(e4, subject: x8, object: x10)
```

## r250
Retires: r236. From: i1777 r250.

```reading
While a capability has a requirement and no scenario refers to the requirement id of the requirement, if the person validates this specification, then the specification service shall fail the check and name the requirement and `v_s3`.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: check "the check the trigger makes" (indexical), x9: thing `v_s3` (parameter)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
    not [x3: scenario, x4: requirement id]
      of(x4, x2)
      refer(subject: x3, to: x4)
  if
    request(e1, specification.check, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
    name(e4, subject: x7, object: x9)
```

## r251
Retires: r237. From: i1777 r251.

```reading
While a capability has a requirement, when the person validates this specification, the specification service shall return no requirement that violates `v_s4`.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x7: rule `v_s4` (parameter)]
  while [x1: capability, x2: requirement]
    of(x2, x1)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    not [x6: requirement]
      violate(subject: x6, object: x7)
      return(e2, subject: x5, object: x6)
```

## r252
Retires: r238. From: i1777 r252.

```reading
While a requirement joins an operation that has no graph declaration, if the person validates this specification, then the specification service shall fail the check and name the requirement, the operation and `v_graph_undeclared`.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical), x8: thing `v_graph_undeclared` (parameter)]
  while [x1: requirement, x2: operation]
    not [x3: graph declaration]
      of(x3, x2)
    join#3(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    name(e4, subject: x6, object: x2)
    name(e5, subject: x6, object: x8)
```

## r253
Retires: r57. From: i1816 r253.

```reading
While a catalogue entry mentions an item and the status of the item is not `delivered` and the status of the item is not `in-batch`, if the person validates this specification, then the specification service shall fail the check and name the catalogue entry and the item.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: catalogue entry, x2: item]
    mention(subject: x1, object: x2)
    not
      status(x2) = `delivered`
    not
      status(x2) = `in-batch`
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    name(e4, subject: x5, object: x2)
```

## r254
From: i1816 r254.

```reading
While a catalogue entry mentions an item whose status is `in-batch`, when the person validates this specification, the specification service shall not name the catalogue entry.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant)]
  while [x1: catalogue entry, x2: item]
    status(x2) = `in-batch`
    mention(subject: x1, object: x2)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    not
      name(e2, subject: x5, object: x1)
```

## r258
Retires: r256. From: i1837 r258.

```reading
While the interface word list holds an interface word and the interface word spells no element and a requirement of a capability uses the interface word and the capability does not specify the pages service, when the person validates this specification, the specification service shall name the requirement and the interface word, not name an interface word that spells an element and complete the request.
shall [x1: interface word list "the interface word list the check reads" (indexical), x6: service the pages service (constant), x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x12: request "the request the trigger makes" (indexical)]
  while [x2: interface word, x4: requirement, x5: capability]
    in(x2, x1)
    not [x3: element]
      spell#2(subject: x2, object: x3)
    of(x4, x5)
    use(subject: x4, object: x2)
    not
      specify(subject: x5, object: x6)
  when
    request(e1, specification.check, subject: x7, object: x8)
  response
    name(e2, subject: x9, object: x4)
    name(e3, subject: x9, object: x2)
    not [x10: interface word, x11: element]
      spell#2(subject: x10, object: x11)
      name(e4, subject: x9, object: x10)
    complete(e5, subject: x9, object: x12)
```

## r259
Retires: r257. From: i1837 r259.

```reading
While the interface word list holds an interface word and the interface word spells no element and an item holds a requirement that uses the interface word and no capability that specifies the pages service has the requirement, when the person validates this specification with the item, the specification service shall name the requirement and the interface word, not name an interface word that spells an element and complete the request.
shall [x1: interface word list "the interface word list the check reads" (indexical), x7: service the pages service (constant), x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant), x13: request "the request the trigger makes" (indexical)]
  while [x2: interface word, x4: item, x5: requirement]
    in(x2, x1)
    not [x3: element]
      spell#2(subject: x2, object: x3)
    use(subject: x5, object: x2)
    in(x5, x4)
    not [x6: capability]
      specify(subject: x6, object: x7)
      of(x5, x6)
  when
    request(e1, specification.check, subject: x8, object: x9)
    param(e1, item, x4)
  response
    name(e2, subject: x10, object: x5)
    name(e3, subject: x10, object: x2)
    not [x11: interface word, x12: element]
      spell#2(subject: x11, object: x12)
      name(e4, subject: x10, object: x11)
    complete(e5, subject: x10, object: x13)
```

## r260
Retires: r255. From: i1837 r260.

```reading
While a capability specifies the pages service and the interface word list holds an interface word and a requirement of the capability borrows the interface word, when the person validates this specification, the specification service shall return the number of requirements of the capability that borrow an interface word, not name the requirement and complete the request.
shall [x2: service the pages service (constant), x3: interface word list "the interface word list the check reads" (indexical), x6: agent the person (constant), x7: specification "the specification of this bounded context" (indexical), x8: service the specification service (constant), x12: request "the request the trigger makes" (indexical)]
  while [x1: capability, x4: interface word, x5: requirement]
    specify(subject: x1, object: x2)
    in(x4, x3)
    of(x5, x1)
    borrow(subject: x5, object: x4)
  when
    request(e1, specification.check, subject: x6, object: x7)
  response [x9: number]
    number x9 of [x10: requirement, x11: interface word]
      of(x10, x1)
      borrow(subject: x10, object: x11)
    return(e2, subject: x8, object: x9)
    not
      name(e3, subject: x8, object: x5)
    complete(e4, subject: x8, object: x12)
```

## r261
From: i1841 r261.

```reading
While a graph declaration holds a requirement that requests an operation and an adapter contract holds a node binding for the operation and the operation has an operation outcome that has a replied reason and no routing decision of the graph declaration takes the operation outcome and the node binding has no run ending for the replied reason, if the person validates this specification, then the specification service shall fail the check and name the operation and the replied reason.
shall [x10: agent the person (constant), x11: specification "the specification of this bounded context" (indexical), x12: service the specification service (constant), x13: check "the check the trigger makes" (indexical)]
  while [x1: graph declaration, x2: requirement, x3: operation, x4: adapter contract, x5: node binding, x6: operation outcome, x7: replied reason]
    request(subject: x2, object: x3)
    in(x2, x1)
    for(x5, x3)
    in(x5, x4)
    of(x7, x6)
    of(x6, x3)
    not [x8: routing decision]
      of(x8, x1)
      take#7(subject: x8, object: x6)
    not [x9: run ending]
      for(x9, x7)
      of(x9, x5)
  if
    request(e1, specification.check, subject: x10, object: x11)
  response
    fail(e2, subject: x12, object: x13)
    name(e3, subject: x12, object: x3)
    name(e4, subject: x12, object: x7)
```

## r262
From: i1841 r262.

```reading
While an adapter contract holds a node binding for an operation and the operation has an operation outcome that has a replied reason and the node binding has a run ending for the replied reason and the run ending has an ending rationale, when the person validates this specification, the specification service shall not name the replied reason.
shall [x8: agent the person (constant), x9: specification "the specification of this bounded context" (indexical), x10: service the specification service (constant)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: operation outcome, x5: replied reason, x6: run ending, x7: ending rationale]
    for(x2, x3)
    in(x2, x1)
    of(x5, x4)
    of(x4, x3)
    for(x6, x5)
    of(x6, x2)
    of(x7, x6)
  when
    request(e1, specification.check, subject: x8, object: x9)
  response
    not
      name(e2, subject: x10, object: x5)
```

## r263
From: i1841 r263.

```reading
While an adapter contract holds a node binding for an operation and the node binding has a run ending for a replied reason and the run ending has no ending rationale, if the person validates this specification, then the specification service shall fail the check and name the operation and the replied reason.
shall [x7: agent the person (constant), x8: specification "the specification of this bounded context" (indexical), x9: service the specification service (constant), x10: check "the check the trigger makes" (indexical)]
  while [x1: adapter contract, x2: node binding, x3: operation, x4: run ending, x5: replied reason]
    for(x2, x3)
    in(x2, x1)
    for(x4, x5)
    of(x4, x2)
    not [x6: ending rationale]
      of(x6, x4)
  if
    request(e1, specification.check, subject: x7, object: x8)
  response
    fail(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x3)
    name(e4, subject: x9, object: x5)
```

## r264
From: i1884 r264.

```reading
While a use case reads an element, when the person validates this specification, the specification service shall complete the request.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: use case, x2: element]
    read#14(subject: x1, object: x2)
  when
    request(e1, specification.check, subject: x3, object: x4)
  response
    complete(e2, subject: x5, object: x6)
```

## r265
From: i1884 r265.

```reading
While a use case reads an element and the use case has a derived requirement and a requirement restates the derived requirement, if the person validates this specification, then the specification service shall fail the check and name the requirement and the derived requirement.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: check "the check the trigger makes" (indexical)]
  while [x1: use case, x2: element, x3: derived requirement, x4: requirement]
    read#14(subject: x1, object: x2)
    of(x3, x1)
    restate#2(subject: x4, object: x3)
  if
    request(e1, specification.check, subject: x5, object: x6)
  response
    fail(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    name(e4, subject: x7, object: x3)
```

## r266
From: i1869 r266.

```reading
While the progress of a requirement is `unbuilt`, when a session marks the requirement id of the requirement, the specification service shall set the progress of the requirement to `built`.
shall [x4: service the specification service (constant)]
  while [x1: requirement]
    progress(x1) = `unbuilt`
  when [x2: session, x3: requirement id]
    of(x3, x1)
    request(e1, specification.mark requirement, subject: x2, object: x3)
  response
    initiates(e2, subject: x4, progress(x1) = `built`)
```

## r267
From: i1869 r267.

```reading
While the progress of a requirement is `built`, if a session marks the requirement id of the requirement, then the specification service shall refuse the request and name the requirement id.
shall [x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: requirement]
    progress(x1) = `built`
  if [x2: session, x3: requirement id]
    of(x3, x1)
    request(e1, specification.mark requirement, subject: x2, object: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r268
From: i1869 r268.

```reading
If a session marks a requirement id that no requirement has, then the specification service shall refuse the request and name the requirement id.
shall [x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: requirement id]
    not [x3: requirement]
      of(x2, x3)
    request(e1, specification.mark requirement, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

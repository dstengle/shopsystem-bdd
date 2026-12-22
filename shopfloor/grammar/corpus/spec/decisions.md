# decisions: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: decision-tiers#r13, reworded in request words (0.38.0).

```reading
While a design-decision is not `superseded` or `rejected` and the design-decision has no tier, when the person validates this specification, the specification service shall return `w_untiered`.
shall [x2: agent the person (constant), x3: specification "the specification of this bounded context" (indexical), x4: service the specification service (constant), x5: thing `w_untiered` (parameter)]
  while [x1: design-decision]
    not
      status(x1) = `superseded`
    not
      status(x1) = `rejected`
    tier(x1) = none
  when
    request(e1, specification.check, subject: x2, object: x3)
  response
    return(e2, subject: x4, object: x5)
```

## r2
From: decision-tiers#r26, reworded in request words (0.38.0).

```reading
While the tier of a design-decision is `check` and no test enforces the design-decision, if the person validates this specification, then the specification service shall fail the check and name `v_d6`.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical), x7: thing `v_d6` (parameter)]
  while [x1: design-decision]
    tier(x1) = `check`
    not [x2: test]
      enforce(subject: x2, object: x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x7)
```

## r3
From: decision-tiers#r27, reworded in request words (0.38.0).

```reading
While the tier of a design-decision is `requirement` and no requirement enforces the design-decision, if the person validates this specification, then the specification service shall fail the check and name `v_d7`.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical), x7: thing `v_d7` (parameter)]
  while [x1: design-decision]
    tier(x1) = `requirement`
    not [x2: requirement]
      enforce(subject: x2, object: x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x7)
```

## r4
From: decision-tiers#r28, reworded in request words (0.38.0).

```reading
While the tier of a design-decision is `check` and a test enforces the design-decision, when the person rebuilds the decisions index with the audit, the decisions service shall return the verdict of the test.
shall [x3: agent the person (constant), x4: decisions index "the decisions index of this bounded context" (indexical), x5: service the decisions service (constant)]
  while [x1: design-decision, x2: test]
    tier(x1) = `check`
    enforce(subject: x2, object: x1)
  when
    request(e1, decisions.rebuild, subject: x3, object: x4)
    param(e1, audit, on)
  response [x6: verdict]
    verdict(x2) = x6
    return(e2, subject: x5, object: x6)
```

## r5
From: decision-tiers#r29, reworded in request words (0.38.0).

```reading
While the tier of a design-decision is `check` and a test whose verdict is `failed` enforces the design-decision, if the person rebuilds the decisions index with the audit, then the decisions service shall fail the check and name the design-decision.
shall [x3: agent the person (constant), x4: decisions index "the decisions index of this bounded context" (indexical), x5: service the decisions service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: design-decision, x2: test]
    tier(x1) = `check`
    verdict(x2) = `failed`
    enforce(subject: x2, object: x1)
  if
    request(e1, decisions.rebuild, subject: x3, object: x4)
    param(e1, audit, on)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r6
From: decision-tiers#r18, reworded in request words (0.38.0).

```reading
While a design-decision whose status is `accepted` supersedes a design-decision whose status is `accepted`, if the person validates this specification, then the specification service shall fail the check and name `v_d8`.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical), x7: thing `v_d8` (parameter)]
  while [x1: design-decision, x2: design-decision]
    status(x1) = `accepted`
    status(x2) = `accepted`
    supersede(subject: x1, object: x2)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x7)
```

## r8
From: decision-tiers#r20, reworded in request words (0.38.0).

```reading
If the person enters a design-decision without a tier, then the decisions service shall refuse the request and name the tier.
shall [x1: agent the person (constant), x3: service the decisions service (constant), x4: request "the request the trigger makes" (indexical), x5: parameter tier (constant)]
  if [x2: design-decision]
    request(e1, decisions.enter, subject: x1, object: x2)
    noparam(e1, tier)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x5)
```

## r9
From: decision-tiers#r24, reworded in request words (0.38.0).

```reading
If the person enters a design-decision without a summary, then the decisions service shall refuse the request and name the summary.
shall [x1: agent the person (constant), x3: service the decisions service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x2: design-decision]
    request(e1, decisions.enter, subject: x1, object: x2)
    noparam(e1, summary)
  response [x5: summary]
    refuse(e2, subject: x3, object: x4)
    of(x5, x2)
    name(e3, subject: x3, object: x5)
```

## r10
From: decision-tiers#r25, reworded in request words (0.38.0).

```reading
If the person enters a design-decision without a wording, then the decisions service shall refuse the request and name the wording.
shall [x1: agent the person (constant), x3: service the decisions service (constant), x4: request "the request the trigger makes" (indexical), x5: parameter wording (constant)]
  if [x2: design-decision]
    request(e1, decisions.enter, subject: x1, object: x2)
    noparam(e1, wording)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x5)
```

## r11
From: decision-tiers#r21, reworded in request words (0.38.0).

```reading
When the person enters a design-decision with a route, the decisions service shall keep a design-decision that has a route.
shall [x1: agent the person (constant), x4: service the decisions service (constant)]
  when [x2: design-decision, x3: route]
    request(e1, decisions.enter, subject: x1, object: x2)
    param(e1, route, x3)
  response [x5: design-decision, x6: route]
    of(x6, x5)
    keep(e2, subject: x4, object: x5)
```

## r12
From: decision-tiers#r22, reworded in request words (0.38.0).

```reading
When the person validates this specification, the specification service shall return every universal condition that no design-decision verifies.
shall [x1: agent the person (constant), x2: specification "the specification of this bounded context" (indexical), x3: service the specification service (constant)]
  when
    request(e1, specification.check, subject: x1, object: x2)
  response
    every [x4: universal condition]
      not [x5: design-decision]
        verify(subject: x5, object: x4)
      scope
        return(e2, subject: x3, object: x4)
```

## r13
From: decision-tiers#r30, reworded in request words (0.38.0).

```reading
While the kind of a route of a design-decision is not `scenario`, `check`, `judgement` or `monitor`, if the person validates this specification, then the specification service shall fail the check and name the design-decision.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: route, x2: design-decision]
    of(x1, x2)
    not
      kind(x1) = `scenario`
    not
      kind(x1) = `check`
    not
      kind(x1) = `judgement`
    not
      kind(x1) = `monitor`
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r14
From: decision-tiers#r31, reworded in request words (0.38.0).

```reading
When the person enters a design-decision over a design-decision whose status is `accepted`, the decisions service shall set the status of the design-decision to `superseded` and keep the design-decision.
shall [x1: agent the person (constant), x4: service the decisions service (constant)]
  when [x2: design-decision, x3: design-decision]
    status(x3) = `accepted`
    request(e1, decisions.enter, subject: x1, object: x2, over: x3)
  response
    initiates(e2, subject: x4, status(x3) = `superseded`)
    keep(e3, subject: x4, object: x3)
```

## r15
From: decision-tiers#r32, reworded in request words (0.38.0).

```reading
If the person enters a design-decision over a design-decision whose status is not `accepted`, then the decisions service shall refuse the request and name the design-decision.
shall [x1: agent the person (constant), x4: service the decisions service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: design-decision, x3: design-decision]
    not
      status(x3) = `accepted`
    request(e1, decisions.enter, subject: x1, object: x2, over: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r16
From: design-model-check#r50, reworded in request words (0.38.0).

```reading
When the person rebuilds the decisions index, the decisions service shall keep the decisions index.
shall [x1: agent the person (constant), x2: decisions index "the decisions index of this bounded context" (indexical), x3: service the decisions service (constant)]
  when
    request(e1, decisions.rebuild, subject: x1, object: x2)
  response
    keep(e2, subject: x3, object: x2)
```

## r17
From: design-model-check#r194, reworded in request words (0.38.0).

```reading
While a design-decision has no id, if the person validates this specification, then the specification service shall fail the check and name the design-decision.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: design-decision]
    not [x2: id]
      of(x2, x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r18
From: design-model-check#r202, reworded in request words (0.38.0).

```reading
While a design-decision has an index entry that a decisions index does not hold, if the person rebuilds the decisions index with the audit, then the decisions service shall fail the check, name the decisions index and change no file.
shall [x4: agent the person (constant), x5: service the decisions service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: design-decision, x2: index entry, x3: decisions index]
    not
      in(x2, x3)
    of(x2, x1)
  if
    request(e1, decisions.rebuild, subject: x4, object: x3)
    param(e1, audit, on)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
    not [x7: file]
      change(e4, subject: x5, object: x7)
```

## r19
From: design-model-check#r203, reworded in request words (0.38.0).

```reading
While no decisions index lacks an index entry, when the person rebuilds the decisions index with the audit, the decisions service shall complete the request.
shall [x3: agent the person (constant), x4: decisions index "the decisions index of this bounded context" (indexical), x5: service the decisions service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    not [x1: decisions index, x2: index entry]
      lack(subject: x1, object: x2)
  when
    request(e1, decisions.rebuild, subject: x3, object: x4)
    param(e1, audit, on)
  response
    complete(e2, subject: x5, object: x6)
```

## r20
From: design-model-check#r286, reworded in request words (0.38.0).

```reading
While a design-decision has no section whose heading is `Decision`, if the person validates this specification, then the specification service shall fail the check and name the design-decision.
shall [x3: agent the person (constant), x4: specification "the specification of this bounded context" (indexical), x5: service the specification service (constant), x6: check "the check the trigger makes" (indexical)]
  while [x1: design-decision]
    not [x2: section]
      heading(x2) = `Decision`
      of(x2, x1)
  if
    request(e1, specification.check, subject: x3, object: x4)
  response
    fail(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r21
From: b458 r21.

```reading
When the person amends a design-decision whose status is `accepted` with an enforcer, the decisions service shall keep a design-decision that has an enforcer and keep the decisions index.
shall [x1: agent the person (constant), x4: service the decisions service (constant), x7: decisions index "the decisions index of this bounded context" (indexical)]
  when [x2: design-decision, x3: enforcer]
    status(x2) = `accepted`
    request(e1, decisions.amend, subject: x1, object: x2)
    param(e1, enforcer, x3)
  response [x5: design-decision, x6: enforcer]
    of(x6, x5)
    keep(e2, subject: x4, object: x5)
    keep(e3, subject: x4, object: x7)
```

## r22
From: b458 r22.

```reading
When the person amends a design-decision whose status is `accepted` with a foundation, the decisions service shall keep a design-decision that has a foundation and keep the decisions index.
shall [x1: agent the person (constant), x4: service the decisions service (constant), x7: decisions index "the decisions index of this bounded context" (indexical)]
  when [x2: design-decision, x3: foundation]
    status(x2) = `accepted`
    request(e1, decisions.amend, subject: x1, object: x2)
    param(e1, foundation, x3)
  response [x5: design-decision, x6: foundation]
    of(x6, x5)
    keep(e2, subject: x4, object: x5)
    keep(e3, subject: x4, object: x7)
```

## r23
From: b458 r23.

```reading
If the person amends a design-decision whose status is not `accepted`, then the decisions service shall refuse the request and name the design-decision.
shall [x1: agent the person (constant), x3: service the decisions service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x2: design-decision]
    not
      status(x2) = `accepted`
    request(e1, decisions.amend, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r24
From: b481 r24.

```reading
While a design-decision whose status is `accepted` has an enforcer, when the person amends the design-decision with the enforcer, the decisions service shall complete the request and change no file.
shall [x3: agent the person (constant), x4: service the decisions service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: design-decision, x2: enforcer]
    status(x1) = `accepted`
    of(x2, x1)
  when
    request(e1, decisions.amend, subject: x3, object: x1)
    param(e1, enforcer, x2)
  response
    complete(e2, subject: x4, object: x5)
    not [x6: file]
      change(e3, subject: x4, object: x6)
```

## r25
From: b481 r25.

```reading
While a design-decision whose status is `accepted` has a foundation, when the person amends the design-decision with the foundation, the decisions service shall complete the request and change no file.
shall [x3: agent the person (constant), x4: service the decisions service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x1: design-decision, x2: foundation]
    status(x1) = `accepted`
    of(x2, x1)
  when
    request(e1, decisions.amend, subject: x3, object: x1)
    param(e1, foundation, x2)
  response
    complete(e2, subject: x4, object: x5)
    not [x6: file]
      change(e3, subject: x4, object: x6)
```

## r26
From: b735 r26.

```reading
While a requirement retires the requirement id of a requirement that enforces a design-decision whose status is `superseded`, when the person validates this specification, the specification service shall complete the request.
shall [x5: agent the person (constant), x6: specification "the specification of this bounded context" (indexical), x7: service the specification service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: requirement, x2: requirement, x3: design-decision, x4: requirement id]
    status(x3) = `superseded`
    enforce(subject: x2, object: x3)
    of(x4, x2)
    retire(subject: x1, object: x4)
  when
    request(e1, specification.check, subject: x5, object: x6)
  response
    complete(e2, subject: x7, object: x8)
```

## r27
Retires: r7. From: b928 r27.

```reading
When the person enters a design-decision, the decisions service shall keep a design-decision that conforms to the kind form and keep the decisions index.
shall [x1: agent the person (constant), x3: service the decisions service (constant), x5: artifact the kind form (constant), x6: decisions index "the decisions index of this bounded context" (indexical)]
  when [x2: design-decision]
    request(e1, decisions.enter, subject: x1, object: x2)
  response [x4: design-decision]
    conforms(x4, x5)
    keep(e2, subject: x3, object: x4)
    keep(e3, subject: x3, object: x6)
```

## r28
From: b1043 r28.

```reading
While a context folder holds a layout file that has a spec folder, when the person enters a design-decision, the decisions service shall keep a design-decision in the spec folder of the layout file.
shall [x4: agent the person (constant), x6: service the decisions service (constant)]
  while [x1: context folder, x2: layout file, x3: spec folder]
    of(x3, x2)
    in(x2, x1)
  when [x5: design-decision]
    request(e1, decisions.enter, subject: x4, object: x5)
  response [x7: design-decision, x8: spec folder]
    of(x8, x2)
    in(x7, x8)
    keep(e2, subject: x6, object: x7)
```

## r29
From: b172 r29.

```reading
If the person enters a design-decision with a foundation that refers to no universal condition, then the decisions service shall refuse the request and name the foundation.
shall [x1: agent the person (constant), x5: service the decisions service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: design-decision, x3: foundation]
    not [x4: universal condition]
      refer#5(subject: x3, to: x4)
    request(e1, decisions.enter, subject: x1, object: x2)
    param(e1, foundation, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r30
From: b172 r30.

```reading
If the person amends a design-decision with a foundation that refers to no universal condition, then the decisions service shall refuse the request and name the foundation.
shall [x1: agent the person (constant), x5: service the decisions service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: design-decision, x3: foundation]
    not [x4: universal condition]
      refer#5(subject: x3, to: x4)
    request(e1, decisions.amend, subject: x1, object: x2)
    param(e1, foundation, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r31
From: b172 r31.

```reading
While a design-decision has a foundation that refers to no universal condition, if the person validates this specification, then the specification service shall fail the check and name the design-decision and the foundation.
shall [x4: agent the person (constant), x5: specification "the specification of this bounded context" (indexical), x6: service the specification service (constant), x7: check "the check the trigger makes" (indexical)]
  while [x1: design-decision, x2: foundation]
    not [x3: universal condition]
      refer#5(subject: x2, to: x3)
    of(x2, x1)
  if
    request(e1, specification.check, subject: x4, object: x5)
  response
    fail(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x1)
    name(e4, subject: x6, object: x2)
```

## r32
From: b172 r32.

```reading
When the person enters a design-decision with a foundation that refers to a universal condition, the decisions service shall keep a design-decision that verifies the universal condition and keep the decisions index.
shall [x1: agent the person (constant), x5: service the decisions service (constant), x7: decisions index "the decisions index of this bounded context" (indexical)]
  when [x2: design-decision, x3: foundation, x4: universal condition]
    refer#5(subject: x3, to: x4)
    request(e1, decisions.enter, subject: x1, object: x2)
    param(e1, foundation, x3)
  response [x6: design-decision]
    verify(subject: x6, object: x4)
    keep(e2, subject: x5, object: x6)
    keep(e3, subject: x5, object: x7)
```

## r33
From: b207 r33.

```reading
When the person enters a design-decision with an item, the decisions service shall keep a kept change that cites the item and keep the design-decision.
shall [x1: agent the person (constant), x4: service the decisions service (constant)]
  when [x2: design-decision, x3: item]
    request(e1, decisions.enter, subject: x1, object: x2)
    param(e1, item, x3)
  response [x5: kept change]
    cite(subject: x5, object: x3)
    keep(e2, subject: x4, object: x5)
    keep(e3, subject: x4, object: x2)
```

## r34
From: i1782 r34.

```reading
When a session reads a design-decision, the decisions service shall return the design-decision.
shall [x3: service the decisions service (constant)]
  when [x1: session, x2: design-decision]
    request(e1, decisions.read, subject: x1, object: x2)
  response
    return(e2, subject: x3, object: x2)
```

## r37
From: i1782 r37.

```reading
When a session lists the judgement decisions, the decisions service shall return every design-decision whose tier is `judgement` and whose status is `accepted`, ordered by decision number, in ascending order.
shall [x2: service the decisions service (constant)]
  when [x1: session]
    request(e1, decisions.list judgement decisions, subject: x1, the judgement decisions)
  response
    every [x3: design-decision]
      tier(x3) = `judgement`
      status(x3) = `accepted`
      scope
        return(e2, subject: x2, object: x3)
        ordered(x3, decision number, ascending)
```

## r38
From: i1782 r38.

```reading
If a session reads a design-decision that does not exist, then the decisions service shall refuse the request and name the design-decision.
shall [x3: service the decisions service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: design-decision]
    not
      exists(x2)
    request(e1, decisions.read, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r39
From: b1198 r39.

```reading
While the tier of a design-decision is `check` and a test enforces the design-decision and the test has a check result for the head of this repository and this repository holds no uncommitted change, when the person rebuilds the decisions index with the audit, the decisions service shall return the verdict of the test and keep no test run that selects the test.
shall [x4: repository "the repository the request is made in" (indexical), x7: agent the person (constant), x9: service the decisions service (constant)]
  while [x1: design-decision, x2: test, x3: check result, x5: head]
    tier(x1) = `check`
    enforce(subject: x2, object: x1)
    of(x5, x4)
    for(x3, x5)
    of(x3, x2)
    not [x6: uncommitted change]
      in(x6, x4)
  when [x8: decisions index]
    of(x8, x4)
    request(e1, decisions.rebuild, subject: x7, object: x8)
    param(e1, audit, on)
  response [x10: verdict]
    verdict(x2) = x10
    return(e2, subject: x9, object: x10)
    not [x11: test run]
      select(subject: x11, object: x2)
      keep(e3, subject: x9, object: x11)
```

## r40
From: b1198 r40.

```reading
While the tier of a design-decision is `check` and a test enforces the design-decision and this repository holds an uncommitted change, when the person rebuilds the decisions index with the audit, the decisions service shall keep a test run that selects the test and return the verdict of the test.
shall [x3: repository "the repository the request is made in" (indexical), x5: agent the person (constant), x7: service the decisions service (constant)]
  while [x1: design-decision, x2: test, x4: uncommitted change]
    tier(x1) = `check`
    enforce(subject: x2, object: x1)
    in(x4, x3)
  when [x6: decisions index]
    of(x6, x3)
    request(e1, decisions.rebuild, subject: x5, object: x6)
    param(e1, audit, on)
  response [x8: test run, x9: verdict]
    select(subject: x8, object: x2)
    keep(e2, subject: x7, object: x8)
    verdict(x2) = x9
    return(e3, subject: x7, object: x9)
```

## r41
From: b1198 r41.

```reading
While the tier of a design-decision is `check` and a test enforces the design-decision and the test has no check result for the head of this repository, when the person rebuilds the decisions index with the audit, the decisions service shall keep a test run that selects the test and return the verdict of the test.
shall [x4: repository "the repository the request is made in" (indexical), x6: agent the person (constant), x8: service the decisions service (constant)]
  while [x1: design-decision, x2: test]
    tier(x1) = `check`
    enforce(subject: x2, object: x1)
    not [x3: check result, x5: head]
      of(x5, x4)
      for(x3, x5)
      of(x3, x2)
  when [x7: decisions index]
    of(x7, x4)
    request(e1, decisions.rebuild, subject: x6, object: x7)
    param(e1, audit, on)
  response [x9: test run, x10: verdict]
    select(subject: x9, object: x2)
    keep(e2, subject: x8, object: x9)
    verdict(x2) = x10
    return(e3, subject: x8, object: x10)
```

## r42
From: i1860 r42.

```reading
When a session reads a short name that identifies a design-decision, the decisions service shall return the design-decision.
shall [x4: service the decisions service (constant)]
  when [x1: session, x2: short name, x3: design-decision]
    identify#5(subject: x2, object: x3)
    request(e1, decisions.read short name, subject: x1, object: x2)
  response
    return(e2, subject: x4, object: x3)
```

## r43
Retires: r36. From: i1860 r43.

```reading
While the tier of a design-decision is `judgement` and the status of the design-decision is `accepted`, when a session lists the judgement decisions, the decisions service shall return the short name of the design-decision and the summary of the design-decision.
shall [x3: service the decisions service (constant)]
  while [x1: design-decision]
    tier(x1) = `judgement`
    status(x1) = `accepted`
  when [x2: session]
    request(e1, decisions.list judgement decisions, subject: x2, the judgement decisions)
  response [x4: short name, x5: summary]
    of(x4, x1)
    return(e2, subject: x3, object: x4)
    of(x5, x1)
    return(e3, subject: x3, object: x5)
```

## r44
From: i1860 r44.

```reading
When a session lists the judgement decisions, the decisions service shall return a judgement list that does not exceed the answer limit.
shall [x2: service the decisions service (constant), x4: agent the answer limit (constant)]
  when [x1: session]
    request(e1, decisions.list judgement decisions, subject: x1, the judgement decisions)
  response [x3: judgement list]
    not
      exceed#5(subject: x3, object: x4)
    return(e2, subject: x2, object: x3)
```

## r45
From: i1860 r45.

```reading
If a session reads a short name that identifies no design-decision, then the decisions service shall refuse the request and name the short name.
shall [x4: service the decisions service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: short name]
    not [x3: design-decision]
      identify#5(subject: x2, object: x3)
    request(e1, decisions.read short name, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r46
From: i1861 r46.

```reading
When the person enters a design-decision with the audience `any code`, the decisions service shall keep a design-decision whose audience is `any code` and keep the decisions index.
shall [x1: agent the person (constant), x3: service the decisions service (constant), x5: decisions index "the decisions index of this bounded context" (indexical)]
  when [x2: design-decision]
    request(e1, decisions.enter, subject: x1, object: x2)
    param(e1, audience, `any code`)
  response [x4: design-decision]
    audience(x4) = `any code`
    keep(e2, subject: x3, object: x4)
    keep(e3, subject: x3, object: x5)
```

## r47
From: i1861 r47.

```reading
When the person amends a design-decision whose status is `accepted` with the audience `any code`, the decisions service shall set the audience of the design-decision to `any code` and keep the decisions index.
shall [x1: agent the person (constant), x3: service the decisions service (constant), x4: decisions index "the decisions index of this bounded context" (indexical)]
  when [x2: design-decision]
    status(x2) = `accepted`
    request(e1, decisions.amend, subject: x1, object: x2)
    param(e1, audience, `any code`)
  response
    initiates(e2, subject: x3, audience(x2) = `any code`)
    keep(e3, subject: x3, object: x4)
```

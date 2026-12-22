# upgrades: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: migration-tools#r27, reworded in request words (0.38.0).

```reading
While this repository holds an old-layout directory, when the person relocates a bounded context, the upgrades service shall change every old-layout directory and every file that mentions an old-layout directory.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x5: service the upgrades service (constant)]
  while [x2: old-layout directory]
    in(x2, x1)
  when [x4: bounded context]
    request(e1, upgrades.relocate, subject: x3, object: x4)
  response
    every [x6: old-layout directory]
      scope
        change(e2, subject: x5, object: x6)
    every [x7: file, x8: old-layout directory]
      mention(subject: x7, object: x8)
      scope
        change(e3, subject: x5, object: x7)
```

## r2
From: migration-tools#r28, reworded in request words (0.38.0).

```reading
While a decision ledger of this repository has a ledger entry, when the person relocates a bounded context, the upgrades service shall keep a design-decision of the ledger entry, keep no decision ledger, change the decisions index of this repository and complete the request.
shall [x2: repository "the repository the request is made in" (indexical), x4: agent the person (constant), x6: service the upgrades service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: decision ledger, x3: ledger entry]
    of(x1, x2)
    of(x3, x1)
  when [x5: bounded context]
    request(e1, upgrades.relocate, subject: x4, object: x5)
  response [x7: design-decision, x9: decisions index]
    of(x7, x3)
    keep(e2, subject: x6, object: x7)
    not [x8: decision ledger]
      keep(e3, subject: x6, object: x8)
    of(x9, x2)
    change(e4, subject: x6, object: x9)
    complete(e5, subject: x6, object: x10)
```

## r3
From: migration-tools#r58, reworded in request words (0.38.0).

```reading
While a ledger entry supersedes another ledger entry, when the person relocates a bounded context, the upgrades service shall keep a design-decision of the ledger entry whose status is `superseded` and keep another design-decision that supersedes the design-decision.
shall [x3: agent the person (constant), x5: service the upgrades service (constant)]
  while [x1: ledger entry, x2: ledger entry]
    distinct(x2, x1)
    supersede(subject: x1, object: x2)
  when [x4: bounded context]
    request(e1, upgrades.relocate, subject: x3, object: x4)
  response [x6: design-decision, x7: design-decision]
    of(x6, x2)
    status(x6) = `superseded`
    keep(e2, subject: x5, object: x6)
    distinct(x7, x6)
    supersede(subject: x7, object: x6)
    keep(e3, subject: x5, object: x7)
```

## r4
From: migration-tools#r31, reworded in request words (0.38.0).

```reading
While a ledger entry that has a qualifier supersedes another ledger entry, when the person relocates a bounded context, the upgrades service shall keep a design-decision that holds the qualifier.
shall [x4: agent the person (constant), x6: service the upgrades service (constant)]
  while [x1: ledger entry, x2: qualifier, x3: ledger entry]
    of(x2, x1)
    distinct(x3, x1)
    supersede(subject: x1, object: x3)
  when [x5: bounded context]
    request(e1, upgrades.relocate, subject: x4, object: x5)
  response [x7: design-decision]
    in(x2, x7)
    keep(e2, subject: x6, object: x7)
```

## r5
From: migration-tools#r32, reworded in request words (0.38.0).

```reading
While a ledger entry of a decision ledger has no ledger number, when the person relocates a bounded context, the upgrades service shall keep a ledger number of the ledger entry.
shall [x4: agent the person (constant), x6: service the upgrades service (constant)]
  while [x1: ledger entry, x2: decision ledger]
    of(x1, x2)
    not [x3: ledger number]
      of(x3, x1)
  when [x5: bounded context]
    request(e1, upgrades.relocate, subject: x4, object: x5)
  response [x7: ledger number]
    of(x7, x1)
    keep(e2, subject: x6, object: x7)
```

## r6
From: migration-tools#r33, reworded in request words (0.38.0).

```reading
While a Behaviour line of a capability has no line id, when the person relocates a bounded context, the upgrades service shall keep a line id of the Behaviour line.
shall [x4: agent the person (constant), x6: service the upgrades service (constant)]
  while [x1: Behaviour line, x2: capability]
    of(x1, x2)
    not [x3: line id]
      of(x3, x1)
  when [x5: bounded context]
    request(e1, upgrades.relocate, subject: x4, object: x5)
  response [x7: line id]
    of(x7, x1)
    keep(e2, subject: x6, object: x7)
```

## r7
From: migration-tools#r34, reworded in request words (0.38.0).

```reading
While a ledger entry has a stem and a tracked file in an old-layout directory has the same stem, if the person relocates a bounded context, then the upgrades service shall refuse the request and name the tracked file.
shall [x5: agent the person (constant), x7: service the upgrades service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: ledger entry, x2: stem, x3: tracked file, x4: old-layout directory]
    of(x2, x1)
    in(x3, x4)
    of(x2, x3)
  if [x6: bounded context]
    request(e1, upgrades.relocate, subject: x5, object: x6)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x3)
```

## r8
From: migration-tools#r35, reworded in request words (0.38.0).

```reading
While this repository holds an uncommitted change, if the person relocates a bounded context, then the upgrades service shall refuse the request and name the uncommitted change.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x5: service the upgrades service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x2: uncommitted change]
    in(x2, x1)
  if [x4: bounded context]
    request(e1, upgrades.relocate, subject: x3, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
```

## r9
From: migration-tools#r36, reworded in request words (0.38.0).

```reading
While this repository holds an uncommitted change, if the person upgrades this repository, then the upgrades service shall refuse the request and name the uncommitted change.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x2: uncommitted change]
    in(x2, x1)
  if
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r10
From: migration-tools#r37, reworded in request words (0.38.0).

```reading
While the release of this repository is before `0.24.0`, when the person queries this repository, the upgrades service shall return the release of this repository and every upgrade step and complete the request.
shall [x1: repository "the repository the request is made in" (indexical), x2: agent the person (constant), x3: service the upgrades service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    cmp(release(x1)) before `0.24.0`
  when
    request(e1, upgrades.query, subject: x2, object: x1)
  response [x4: release]
    release(x1) = x4
    return(e2, subject: x3, object: x4)
    every [x5: upgrade step]
      scope
        return(e3, subject: x3, object: x5)
    complete(e4, subject: x3, object: x6)
```

## r11
From: migration-tools#r38, reworded in request words (0.38.0).

```reading
While this repository has a shop directory and this repository has no plugin version file, when the person queries this repository, the upgrades service shall return every upgrade step.
shall [x1: repository "the repository the request is made in" (indexical), x4: agent the person (constant), x5: service the upgrades service (constant)]
  while [x2: shop directory]
    of(x2, x1)
    not [x3: plugin version file]
      of(x3, x1)
  when
    request(e1, upgrades.query, subject: x4, object: x1)
  response
    every [x6: upgrade step]
      scope
        return(e2, subject: x5, object: x6)
```

## r12
From: migration-tools#r39, reworded in request words (0.38.0).

```reading
While a plugin version file of this repository holds no version, if the person queries this repository, then the upgrades service shall refuse the request and name the content of the plugin version file.
shall [x2: repository "the repository the request is made in" (indexical), x4: agent the person (constant), x5: service the upgrades service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: plugin version file]
    of(x1, x2)
    not [x3: version]
      in(x3, x1)
  if
    request(e1, upgrades.query, subject: x4, object: x2)
  response [x7: content]
    refuse(e2, subject: x5, object: x6)
    of(x7, x1)
    name(e3, subject: x5, object: x7)
```

## r13
From: migration-tools#r59, reworded in request words (0.38.0).

```reading
While the release of this repository is before `0.24.0`, when the person upgrades this repository, the upgrades service shall return every upgrade step and change the plugin version file of this repository, every work-item file, every stage directory and every initiative log.
shall [x1: repository "the repository the request is made in" (indexical), x2: agent the person (constant), x3: service the upgrades service (constant)]
  while
    cmp(release(x1)) before `0.24.0`
  when
    request(e1, upgrades.upgrade, subject: x2, object: x1)
  response [x5: plugin version file]
    every [x4: upgrade step]
      scope
        return(e2, subject: x3, object: x4)
    of(x5, x1)
    change(e3, subject: x3, object: x5)
    every [x6: work-item file]
      scope
        change(e4, subject: x3, object: x6)
    every [x7: stage directory]
      scope
        change(e5, subject: x3, object: x7)
    every [x8: initiative log]
      scope
        change(e6, subject: x3, object: x8)
```

## r14
From: migration-tools#r43, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.23.1` and before `0.25.0`, when the person upgrades this repository, the upgrades service shall change every work-item file.
shall [x1: repository "the repository the request is made in" (indexical), x2: agent the person (constant), x3: service the upgrades service (constant)]
  while
    cmp(release(x1)) after `0.23.1`
    cmp(release(x1)) before `0.25.0`
  when
    request(e1, upgrades.upgrade, subject: x2, object: x1)
  response
    every [x4: work-item file]
      scope
        change(e2, subject: x3, object: x4)
```

## r15
From: migration-tools#r69, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.25.0` and before `0.30.0` and a capability of this repository has no language, when the person upgrades this repository, the upgrades service shall keep a restated file, change the capability and return the restated file and the capability.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant)]
  while [x2: capability]
    cmp(release(x1)) after `0.25.0`
    cmp(release(x1)) before `0.30.0`
    of(x2, x1)
    language(x2) = none
  when
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response [x5: restated file]
    keep(e2, subject: x4, object: x5)
    change(e3, subject: x4, object: x2)
    return(e4, subject: x4, object: x5)
    return(e5, subject: x4, object: x2)
```

## r16
From: migration-tools#r70, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.25.0` and before `0.30.0`, when the person upgrades this repository, the upgrades service shall change every work-item file that mentions a requirement and change every feature that holds a scenario that has the `@deprecated` tag.
shall [x1: repository "the repository the request is made in" (indexical), x2: agent the person (constant), x3: service the upgrades service (constant), x8: tag `@deprecated` (parameter)]
  while
    cmp(release(x1)) after `0.25.0`
    cmp(release(x1)) before `0.30.0`
  when
    request(e1, upgrades.upgrade, subject: x2, object: x1)
  response
    every [x4: work-item file, x5: requirement]
      mention(subject: x4, object: x5)
      scope
        change(e2, subject: x3, object: x4)
    every [x6: feature, x7: scenario]
      of(x8, x7)
      in(x7, x6)
      scope
        change(e3, subject: x3, object: x6)
```

## r19
From: migration-tools#r51, reworded in request words (0.38.0).

```reading
While a plugin version file of this repository holds no version, when a session starts, the upgrades service shall notify the session of `holds no version` and the content of the plugin version file.
shall [x2: repository "the repository the request is made in" (indexical), x5: service the upgrades service (constant), x6: text `holds no version` (constant)]
  while [x1: plugin version file]
    of(x1, x2)
    not [x3: version]
      in(x3, x1)
  when [x4: session]
    start(e1, subject: x4)
  response [x7: content]
    notify(e2, subject: x5, object: x4, of: x6)
    of(x7, x1)
    notify(e3, subject: x5, object: x4, of: x7)
```

## r20
From: migration-tools#r71, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.29.0` and before `0.31.0`, when the person upgrades this repository, the upgrades service shall keep a frozen notice and change the decisions index of this repository.
shall [x1: repository "the repository the request is made in" (indexical), x2: agent the person (constant), x3: service the upgrades service (constant)]
  while
    cmp(release(x1)) after `0.29.0`
    cmp(release(x1)) before `0.31.0`
  when
    request(e1, upgrades.upgrade, subject: x2, object: x1)
  response [x4: frozen notice, x5: decisions index]
    keep(e2, subject: x3, object: x4)
    of(x5, x1)
    change(e3, subject: x3, object: x5)
```

## r21
From: migration-tools#r72, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.29.0` and before `0.31.0` and the asker of a frozen request is not `internal` and the frozen request is not `delivered`, `refused` or `withdrawn`, when the person upgrades this repository, the upgrades service shall change the frozen request.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant)]
  while [x2: frozen request]
    cmp(release(x1)) after `0.29.0`
    cmp(release(x1)) before `0.31.0`
    not
      asker(x2) = `internal`
    not
      status(x2) = `delivered`
    not
      status(x2) = `refused`
    not
      status(x2) = `withdrawn`
  when
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response
    change(e2, subject: x4, object: x2)
```

## r22
From: migration-tools#r73, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.29.0` and before `0.31.0` and an initiative of this repository is not `done` or `abandoned`, when the person upgrades this repository, the upgrades service shall return every upgrade step whose release is `0.31.0` and the initiative.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant)]
  while [x2: initiative]
    cmp(release(x1)) after `0.29.0`
    cmp(release(x1)) before `0.31.0`
    of(x2, x1)
    not
      status(x2) = `done`
    not
      status(x2) = `abandoned`
  when
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response
    every [x5: upgrade step]
      release(x5) = `0.31.0`
      scope
        return(e2, subject: x4, object: x5)
    return(e3, subject: x4, object: x2)
```

## r23
From: migration-tools#r74, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.29.0` and before `0.31.0` and the asker of a frozen request is `internal` and the frozen request is not `delivered`, `refused` or `withdrawn`, when the person upgrades this repository, the upgrades service shall return the frozen request.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant)]
  while [x2: frozen request]
    cmp(release(x1)) after `0.29.0`
    cmp(release(x1)) before `0.31.0`
    asker(x2) = `internal`
    not
      status(x2) = `delivered`
    not
      status(x2) = `refused`
    not
      status(x2) = `withdrawn`
  when
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response
    return(e2, subject: x4, object: x2)
```

## r24
From: migration-tools#r75, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.30.0` and before `0.32.0`, when the person upgrades this repository, the upgrades service shall change the index file of this bounded context and return every upgrade step whose release is `0.32.0` and every term that violates `v_t11`.
shall [x1: repository "the repository the request is made in" (indexical), x2: agent the person (constant), x3: service the upgrades service (constant), x4: bounded context "the bounded context the request is made in" (indexical), x8: rule `v_t11` (parameter)]
  while
    cmp(release(x1)) after `0.30.0`
    cmp(release(x1)) before `0.32.0`
  when
    request(e1, upgrades.upgrade, subject: x2, object: x1)
  response [x5: index file]
    of(x5, x4)
    change(e2, subject: x3, object: x5)
    every [x6: upgrade step]
      release(x6) = `0.32.0`
      scope
        return(e3, subject: x3, object: x6)
    every [x7: term]
      violate(subject: x7, object: x8)
      scope
        return(e4, subject: x3, object: x7)
```

## r25
From: migration-tools#r76, reworded in request words (0.38.0).

```reading
While the release of this repository is after `0.32.0` and before `0.33.0`, when the person upgrades this repository, the upgrades service shall change the index file of this bounded context and every capability and return every upgrade step whose release is `0.33.0`.
shall [x1: repository "the repository the request is made in" (indexical), x2: agent the person (constant), x3: service the upgrades service (constant), x4: bounded context "the bounded context the request is made in" (indexical)]
  while
    cmp(release(x1)) after `0.32.0`
    cmp(release(x1)) before `0.33.0`
  when
    request(e1, upgrades.upgrade, subject: x2, object: x1)
  response [x5: index file]
    of(x5, x4)
    change(e2, subject: x3, object: x5)
    every [x6: capability]
      scope
        change(e3, subject: x3, object: x6)
    every [x7: upgrade step]
      release(x7) = `0.33.0`
      scope
        return(e4, subject: x3, object: x7)
```

## r26
From: migration-tools#r80, reworded in request words (0.38.0).

```reading
While the release of this repository is `0.33.0`, when the person upgrades this repository, the upgrades service shall return every upgrade step whose release is `0.34.0` and every term that violates `w_value_kind`.
shall [x1: repository "the repository the request is made in" (indexical), x2: agent the person (constant), x3: service the upgrades service (constant), x6: rule `w_value_kind` (parameter)]
  while
    release(x1) = `0.33.0`
  when
    request(e1, upgrades.upgrade, subject: x2, object: x1)
  response
    every [x4: upgrade step]
      release(x4) = `0.34.0`
      scope
        return(e2, subject: x3, object: x4)
    every [x5: term]
      violate(subject: x5, object: x6)
      scope
        return(e3, subject: x3, object: x5)
```

## r27
From: migration-tools#r81, reworded in request words (0.38.0).

```reading
While the release of this repository is the same as the release of the plugin and the release of this repository is after `0.34.0`, when the person upgrades this repository, the upgrades service shall return `no upgrade step is pending` and change no file.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant), x5: text `no upgrade step is pending` (constant)]
  while
    cmp(release(x1), same, release(x2))
    cmp(release(x1)) after `0.34.0`
  when
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response
    return(e2, subject: x4, object: x5)
    not [x6: file]
      change(e3, subject: x4, object: x6)
```

## r28
From: migration-tools#r82, reworded in request words (0.38.0).

```reading
While the release of this repository is after the release of the plugin, when a session starts, the upgrades service shall notify the session of `update the plugin`.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x4: service the upgrades service (constant), x5: text `update the plugin` (constant)]
  while
    cmp(release(x1), after, release(x2))
  when [x3: session]
    start(e1, subject: x3)
  response
    notify(e2, subject: x4, object: x3, of: x5)
```

## r29
From: migration-tools#r83, reworded in request words (0.38.0).

```reading
While the release of this repository is the same as the release of the plugin and the release of this repository is after `0.24.0` and every initiative of this repository is one of `done` or `abandoned`, when a session starts, the upgrades service shall not notify the session of an upgrade step and not notify the session of an initiative.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: service the upgrades service (constant)]
  while
    cmp(release(x1), same, release(x2))
    cmp(release(x1)) after `0.24.0`
    every [x3: initiative]
      of(x3, x1)
      scope
        or
          case
            status(x3) = `done`
          case
            status(x3) = `abandoned`
  when [x4: session]
    start(e1, subject: x4)
  response
    not [x6: upgrade step]
      notify(e2, subject: x5, object: x4, of: x6)
    not [x7: initiative]
      notify(e3, subject: x5, object: x4, of: x7)
```

## r32
From: b318 r32.

```reading
If the person founds this bounded context without a context id, then the upgrades service shall refuse the request and name this bounded context.
shall [x1: agent the person (constant), x2: bounded context "the bounded context the request is made in" (indexical), x3: service the upgrades service (constant), x4: request "the request the trigger makes" (indexical)]
  if
    request(e1, upgrades.found, subject: x1, object: x2)
    noparam(e1, context id)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r33
From: b318 r33.

```reading
If the person founds this bounded context with a context id that does not conform to the bounded context id form, then the upgrades service shall refuse the request and name the context id.
shall [x1: agent the person (constant), x2: bounded context "the bounded context the request is made in" (indexical), x4: artifact the bounded context id form (constant), x5: service the upgrades service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x3: context id]
    not
      conforms(x3, x4)
    request(e1, upgrades.found, subject: x1, object: x2)
    param(e1, context id, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r34
From: b318 r34.

```reading
While this bounded context has an index file, if the person founds this bounded context with a context id, then the upgrades service shall refuse the request, name the index file and change no file.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x3: agent the person (constant), x5: service the upgrades service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x2: index file]
    of(x2, x1)
  if [x4: context id]
    request(e1, upgrades.found, subject: x3, object: x1)
    param(e1, context id, x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
    not [x7: file]
      change(e4, subject: x5, object: x7)
```

## r35
From: b318 r35.

```reading
While this repository has a shop directory, if the person founds this bounded context with a context id, then the upgrades service shall refuse the request, name the shop directory and change no file.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x4: bounded context "the bounded context the request is made in" (indexical), x6: service the upgrades service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x2: shop directory]
    of(x2, x1)
  if [x5: context id]
    request(e1, upgrades.found, subject: x3, object: x4)
    param(e1, context id, x5)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x2)
    not [x8: file]
      change(e4, subject: x6, object: x8)
```

## r36
From: b423 r36.

```reading
While the release of this repository is before the release of the plugin and the scenario conftest of this repository conforms to the old scenario conftest form, when the person upgrades this repository, the upgrades service shall change the scenario conftest of this repository and keep the scenario conftest.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x4: artifact the old scenario conftest form (constant), x5: agent the person (constant), x6: service the upgrades service (constant)]
  while [x3: scenario conftest]
    cmp(release(x1), before, release(x2))
    of(x3, x1)
    conforms(x3, x4)
  when
    request(e1, upgrades.upgrade, subject: x5, object: x1)
  response
    change(e2, subject: x6, object: x3)
    keep(e3, subject: x6, object: x3)
```

## r37
From: b423 r37.

```reading
While the release of this repository is before the release of the plugin and the scenario conftest of this repository does not conform to the old scenario conftest form and the scenario conftest of this repository does not conform to the scenario conftest form, when the person upgrades this repository, the upgrades service shall return the scenario conftest and not change the scenario conftest.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x4: artifact the old scenario conftest form (constant), x5: artifact the scenario conftest form (constant), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: scenario conftest]
    cmp(release(x1), before, release(x2))
    of(x3, x1)
    not
      conforms(x3, x4)
    not
      conforms(x3, x5)
  when
    request(e1, upgrades.upgrade, subject: x6, object: x1)
  response
    return(e2, subject: x7, object: x3)
    not
      change(e3, subject: x7, object: x3)
```

## r41
From: b464 r41.

```reading
While this bounded context has no index file and this repository has no shop directory, when the person founds this bounded context with a context id and a context purpose, the upgrades service shall keep an index file that has the context purpose and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x3: repository "the repository the request is made in" (indexical), x5: agent the person (constant), x8: service the upgrades service (constant), x10: request "the request the trigger makes" (indexical)]
  while
    not [x2: index file]
      of(x2, x1)
    not [x4: shop directory]
      of(x4, x3)
  when [x6: context id, x7: context purpose]
    request(e1, upgrades.found, subject: x5, object: x1)
    param(e1, context id, x6)
    param(e1, context purpose, x7)
  response [x9: index file]
    of(x7, x9)
    keep(e2, subject: x8, object: x9)
    complete(e3, subject: x8, object: x10)
```

## r42
Retires: r39. From: b487 r42.

```reading
While this bounded context has no index file and this repository has no shop directory and the ignore file of this repository does not conform to the ignore file form, when the person founds this bounded context with a context id, the upgrades service shall change the ignore file of this repository, keep the context scaffold and the ignore file of this repository and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x3: repository "the repository the request is made in" (indexical), x6: artifact the ignore file form (constant), x7: agent the person (constant), x9: service the upgrades service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x5: ignore file]
    not [x2: index file]
      of(x2, x1)
    not [x4: shop directory]
      of(x4, x3)
    of(x5, x3)
    not
      conforms(x5, x6)
  when [x8: context id]
    request(e1, upgrades.found, subject: x7, object: x1)
    param(e1, context id, x8)
  response [x10: context scaffold]
    change(e2, subject: x9, object: x5)
    of(x10, x3)
    keep(e3, subject: x9, object: x10)
    keep(e4, subject: x9, object: x5)
    complete(e5, subject: x9, object: x11)
```

## r43
Retires: r40. From: b487 r43.

```reading
While this bounded context has no index file and this repository has no shop directory and the ignore file of this repository conforms to the ignore file form, when the person founds this bounded context with a context id, the upgrades service shall keep the context scaffold, not change the ignore file and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x3: repository "the repository the request is made in" (indexical), x6: artifact the ignore file form (constant), x7: agent the person (constant), x9: service the upgrades service (constant), x11: request "the request the trigger makes" (indexical)]
  while [x5: ignore file]
    not [x2: index file]
      of(x2, x1)
    not [x4: shop directory]
      of(x4, x3)
    of(x5, x3)
    conforms(x5, x6)
  when [x8: context id]
    request(e1, upgrades.found, subject: x7, object: x1)
    param(e1, context id, x8)
  response [x10: context scaffold]
    of(x10, x3)
    keep(e2, subject: x9, object: x10)
    not
      change(e3, subject: x9, object: x5)
    complete(e4, subject: x9, object: x11)
```

## r46
From: b802 r46.

```reading
While the branch differs from the base branch and this bounded context has no index file and this repository has no shop directory, when the person founds this bounded context with a context id, the upgrades service shall keep the context scaffold of this repository, name the branch and complete the request.
shall [x1: branch "the branch checked out in the repository the request is made in" (indexical), x2: base branch "the base branch of the repository the request is made in" (indexical), x3: bounded context "the bounded context the request is made in" (indexical), x5: repository "the repository the request is made in" (indexical), x7: agent the person (constant), x9: service the upgrades service (constant), x11: request "the request the trigger makes" (indexical)]
  while
    differ#4(subject: x1, from: x2)
    not [x4: index file]
      of(x4, x3)
    not [x6: shop directory]
      of(x6, x5)
  when [x8: context id]
    request(e1, upgrades.found, subject: x7, object: x3)
    param(e1, context id, x8)
  response [x10: context scaffold]
    of(x10, x5)
    keep(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x1)
    complete(e4, subject: x9, object: x11)
```

## r48
Retires: r47. From: b853 r48.

```reading
While the release of this repository is after `0.34.0` and before `0.45.0` and the release of this repository is before the release of the plugin, when the person upgrades this repository, the upgrades service shall change the index file of this bounded context and return every term that violates `v_t13`, every term that violates `v_t22`, every transition that violates `v_m9` and every requirement that does not conform to the language reference.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant), x5: bounded context "the bounded context the request is made in" (indexical), x8: rule `v_t13` (parameter), x10: rule `v_t22` (parameter), x12: rule `v_m9` (parameter), x14: artifact the language reference (constant)]
  while
    cmp(release(x1)) after `0.34.0`
    cmp(release(x1)) before `0.45.0`
    cmp(release(x1), before, release(x2))
  when
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response [x6: index file]
    of(x6, x5)
    change(e2, subject: x4, object: x6)
    every [x7: term]
      violate(subject: x7, object: x8)
      scope
        return(e3, subject: x4, object: x7)
    every [x9: term]
      violate(subject: x9, object: x10)
      scope
        return(e4, subject: x4, object: x9)
    every [x11: transition]
      violate(subject: x11, object: x12)
      scope
        return(e5, subject: x4, object: x11)
    every [x13: requirement]
      not
        conforms(x13, x14)
      scope
        return(e6, subject: x4, object: x13)
```

## r49
From: b920 r49.

```reading
While the release of this repository is after `0.45.0` and before `0.46.0` and the release of this repository is before the release of the plugin, when the person upgrades this repository, the upgrades service shall change every model file that does not conform to the model form, change every vocabulary file that does not conform to the vocabulary form, change every capability that does not conform to the capability form, keep a model file that conforms to the model form, keep a vocabulary file that conforms to the vocabulary form and keep a capability that conforms to the capability form.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant), x6: artifact the model form (constant), x8: artifact the vocabulary form (constant), x10: artifact the capability form (constant)]
  while
    cmp(release(x1)) after `0.45.0`
    cmp(release(x1)) before `0.46.0`
    cmp(release(x1), before, release(x2))
  when
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response [x11: model file, x12: vocabulary file, x13: capability]
    every [x5: model file]
      not
        conforms(x5, x6)
      scope
        change(e2, subject: x4, object: x5)
    every [x7: vocabulary file]
      not
        conforms(x7, x8)
      scope
        change(e3, subject: x4, object: x7)
    every [x9: capability]
      not
        conforms(x9, x10)
      scope
        change(e4, subject: x4, object: x9)
    conforms(x11, x6)
    keep(e5, subject: x4, object: x11)
    conforms(x12, x8)
    keep(e6, subject: x4, object: x12)
    conforms(x13, x10)
    keep(e7, subject: x4, object: x13)
```

## r50
From: b933 r50.

```reading
While the release of this repository is after `0.45.0` and before `0.46.0` and the release of this repository is before the release of the plugin and a capability has no requirement, when the person upgrades this repository, the upgrades service shall change the capability and keep the capability that has a section whose heading is `Behaviour`.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: agent the person (constant), x6: service the upgrades service (constant)]
  while [x3: capability]
    cmp(release(x1)) after `0.45.0`
    cmp(release(x1)) before `0.46.0`
    cmp(release(x1), before, release(x2))
    not [x4: requirement]
      of(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x5, object: x1)
  response [x7: section]
    change(e2, subject: x6, object: x3)
    heading(x7) = `Behaviour`
    of(x7, x3)
    keep(e3, subject: x6, object: x3)
```

## r52
From: b3 r52.

```reading
While the release of this repository is after `0.52.0` and before `0.53.0` and the release of this repository is before the release of the plugin and a tracked file holds a status gate, when the person upgrades this repository, the upgrades service shall return the tracked file and the status gate and keep the tracked file.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: agent the person (constant), x6: service the upgrades service (constant)]
  while [x3: tracked file, x4: status gate]
    cmp(release(x1)) after `0.52.0`
    cmp(release(x1)) before `0.53.0`
    cmp(release(x1), before, release(x2))
    in(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x5, object: x1)
  response
    return(e2, subject: x6, object: x3)
    return(e3, subject: x6, object: x4)
    keep(e4, subject: x6, object: x3)
```

## r53
From: b928 r53.

```reading
While the release of this repository is after `0.46.0` and before `0.47.0` and the release of this repository is before the release of the plugin, when the person upgrades this repository, the upgrades service shall change every design-decision that does not conform to the kind form, change every capability that does not conform to the kind form, change every vocabulary file that does not conform to the kind form, change every index file that does not conform to the kind form and keep a design-decision that conforms to the kind form.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant), x6: artifact the kind form (constant)]
  while
    cmp(release(x1)) after `0.46.0`
    cmp(release(x1)) before `0.47.0`
    cmp(release(x1), before, release(x2))
  when
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response [x10: design-decision]
    every [x5: design-decision]
      not
        conforms(x5, x6)
      scope
        change(e2, subject: x4, object: x5)
    every [x7: capability]
      not
        conforms(x7, x6)
      scope
        change(e3, subject: x4, object: x7)
    every [x8: vocabulary file]
      not
        conforms(x8, x6)
      scope
        change(e4, subject: x4, object: x8)
    every [x9: index file]
      not
        conforms(x9, x6)
      scope
        change(e5, subject: x4, object: x9)
    conforms(x10, x6)
    keep(e6, subject: x4, object: x10)
```

## r54
Retires: r45. From: b928 r54.

```reading
While this bounded context has no index file and this repository has no shop directory, when the person founds this bounded context with a context id, the upgrades service shall keep a bounded context that imports the `base` pack, keep an index file that conforms to the kind form, keep a capability that conforms to the kind form and complete the request.
shall [x1: bounded context "the bounded context the request is made in" (indexical), x3: repository "the repository the request is made in" (indexical), x5: agent the person (constant), x7: service the upgrades service (constant), x9: pack `base` (parameter), x11: artifact the kind form (constant), x13: request "the request the trigger makes" (indexical)]
  while
    not [x2: index file]
      of(x2, x1)
    not [x4: shop directory]
      of(x4, x3)
  when [x6: context id]
    request(e1, upgrades.found, subject: x5, object: x1)
    param(e1, context id, x6)
  response [x8: bounded context, x10: index file, x12: capability]
    import#2(subject: x8, object: x9)
    keep(e2, subject: x7, object: x8)
    conforms(x10, x11)
    keep(e3, subject: x7, object: x10)
    conforms(x12, x11)
    keep(e4, subject: x7, object: x12)
    complete(e5, subject: x7, object: x13)
```

## r56
Retires: r55. From: b964 r56.

```reading
While the release of this repository is after `0.46.0` and before `0.47.0` and the release of this repository is before the release of the plugin and an old modules folder holds a model file and the index file of this bounded context mentions the old modules folder, when the person upgrades this repository, the upgrades service shall change the index file.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: bounded context "the bounded context the request is made in" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: old modules folder, x4: model file, x6: index file]
    cmp(release(x1)) after `0.46.0`
    cmp(release(x1)) before `0.47.0`
    cmp(release(x1), before, release(x2))
    in(x4, x3)
    of(x6, x5)
    mention(subject: x6, object: x3)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response
    change(e2, subject: x8, object: x6)
```

## r57
From: b964 r57.

```reading
While the release of this repository is after `0.46.0` and before `0.47.0` and the release of this repository is before the release of the plugin and an old modules folder holds a model file, when the person upgrades this repository, the upgrades service shall keep a modules folder that holds the model file, keep no old modules folder and return every tracked file that relies on an old modules folder.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: agent the person (constant), x6: service the upgrades service (constant)]
  while [x3: old modules folder, x4: model file]
    cmp(release(x1)) after `0.46.0`
    cmp(release(x1)) before `0.47.0`
    cmp(release(x1), before, release(x2))
    in(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x5, object: x1)
  response [x7: modules folder]
    in(x4, x7)
    keep(e2, subject: x6, object: x7)
    not [x8: old modules folder]
      keep(e3, subject: x6, object: x8)
    every [x9: tracked file, x10: old modules folder]
      rely on#2(subject: x9, object: x10)
      scope
        return(e4, subject: x6, object: x9)
```

## r58
From: b963 r58.

```reading
While the release of this repository is not before `0.47.0` and the release of this repository is before `0.48.0` and the release of this repository is before the release of the plugin and an adapter spec holds a capability that does not conform to the kind form, when the person upgrades this repository, the upgrades service shall change the capability and keep a capability that conforms to the kind form.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: artifact the kind form (constant), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: adapter spec, x4: capability]
    not
      cmp(release(x1)) before `0.47.0`
    cmp(release(x1)) before `0.48.0`
    cmp(release(x1), before, release(x2))
    not
      conforms(x4, x5)
    in(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x6, object: x1)
  response [x8: capability]
    change(e2, subject: x7, object: x4)
    conforms(x8, x5)
    keep(e3, subject: x7, object: x8)
```

## r59
From: b963 r59.

```reading
While the release of this repository is not before `0.47.0` and the release of this repository is before `0.48.0` and the release of this repository is before the release of the plugin and an adapter spec holds a capability that does not conform to the capability form, when the person upgrades this repository, the upgrades service shall change the capability and keep a capability that conforms to the capability form.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: artifact the capability form (constant), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: adapter spec, x4: capability]
    not
      cmp(release(x1)) before `0.47.0`
    cmp(release(x1)) before `0.48.0`
    cmp(release(x1), before, release(x2))
    not
      conforms(x4, x5)
    in(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x6, object: x1)
  response [x8: capability]
    change(e2, subject: x7, object: x4)
    conforms(x8, x5)
    keep(e3, subject: x7, object: x8)
```

## r60
From: b963 r60.

```reading
While the release of this repository is not before `0.47.0` and the release of this repository is before `0.48.0` and the release of this repository is before the release of the plugin and an adapter spec holds an old modules folder that holds a model file, when the person upgrades this repository, the upgrades service shall keep a modules folder that holds the model file and keep no old modules folder.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: adapter spec, x4: old modules folder, x5: model file]
    not
      cmp(release(x1)) before `0.47.0`
    cmp(release(x1)) before `0.48.0`
    cmp(release(x1), before, release(x2))
    in(x5, x4)
    in(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x6, object: x1)
  response [x8: modules folder]
    in(x5, x8)
    keep(e2, subject: x7, object: x8)
    not [x9: old modules folder]
      keep(e3, subject: x7, object: x9)
```

## r63
From: b971 r63.

```reading
While a bounded context has an index file that does not conform to the kind form, when the person relocates the bounded context, the upgrades service shall keep an index file that conforms to the kind form, keep a design-decision that conforms to the kind form and keep a capability that conforms to the kind form.
shall [x3: artifact the kind form (constant), x4: agent the person (constant), x5: service the upgrades service (constant)]
  while [x1: bounded context, x2: index file]
    not
      conforms(x2, x3)
    of(x2, x1)
  when
    request(e1, upgrades.relocate, subject: x4, object: x1)
  response [x6: index file, x7: design-decision, x8: capability]
    conforms(x6, x3)
    keep(e2, subject: x5, object: x6)
    conforms(x7, x3)
    keep(e3, subject: x5, object: x7)
    conforms(x8, x3)
    keep(e4, subject: x5, object: x8)
```

## r64
From: b997 r64.

```reading
While the release of this repository is before `0.47.0` and the status of a batch is one of `building`, `in-review` or `awaiting-merge`, if the person upgrades this repository, then the upgrades service shall refuse the request, name the batch and change no file.
shall [x1: repository "the repository the request is made in" (indexical), x3: agent the person (constant), x4: service the upgrades service (constant), x5: request "the request the trigger makes" (indexical)]
  while [x2: batch]
    cmp(release(x1)) before `0.47.0`
    or
      case
        status(x2) = `building`
      case
        status(x2) = `in-review`
      case
        status(x2) = `awaiting-merge`
  if
    request(e1, upgrades.upgrade, subject: x3, object: x1)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
    not [x6: file]
      change(e4, subject: x4, object: x6)
```

## r65
Retires: r18. From: b1141 r65.

```reading
While this repository has no shop directory, when a session starts, the upgrades service shall notify the session of `Set up this repository for the plugin` and `/tutorial` and change no file.
shall [x1: repository "the repository the request is made in" (indexical), x4: service the upgrades service (constant), x5: text `Set up this repository for the plugin` (constant), x6: text `/tutorial` (constant)]
  while
    not [x2: shop directory]
      of(x2, x1)
  when [x3: session]
    start(e1, subject: x3)
  response
    notify(e2, subject: x4, object: x3, of: x5)
    notify(e3, subject: x4, object: x3, of: x6)
    not [x7: file]
      change(e4, subject: x4, object: x7)
```

## r66
Retires: r17. From: b110 r66.

```reading
While the release of this repository is before `0.24.0`, when a session starts, the upgrades service shall notify the session of the release of this repository, every upgrade step, `only on the person's yes`, `commits` and `pushes`.
shall [x1: repository "the repository the request is made in" (indexical), x3: service the upgrades service (constant), x6: text `only on the person's yes` (constant), x7: thing `commits` (parameter), x8: thing `pushes` (parameter)]
  while
    cmp(release(x1)) before `0.24.0`
  when [x2: session]
    start(e1, subject: x2)
  response [x4: release]
    release(x1) = x4
    notify(e2, subject: x3, object: x2, of: x4)
    every [x5: upgrade step]
      scope
        notify(e3, subject: x3, object: x2, of: x5)
    notify(e4, subject: x3, object: x2, of: x6)
    notify(e5, subject: x3, object: x2, of: x7)
    notify(e6, subject: x3, object: x2, of: x8)
```

## r67
Retires: r30. From: b1174 r67.

```reading
While the release of every upgrade step is not after the release of this repository and the release of this repository is before the release of the plugin, when the person upgrades this repository, the upgrades service shall return `no upgrade step is pending`, change the plugin version file of this repository and keep the plugin version file.
shall [x2: repository "the repository the request is made in" (indexical), x3: plugin "the plugin the request is made with" (indexical), x4: agent the person (constant), x5: service the upgrades service (constant), x6: text `no upgrade step is pending` (constant)]
  while
    every [x1: upgrade step]
      scope
        not
          cmp(release(x1), after, release(x2))
    cmp(release(x2), before, release(x3))
  when
    request(e1, upgrades.upgrade, subject: x4, object: x2)
  response [x7: plugin version file]
    return(e2, subject: x5, object: x6)
    of(x7, x2)
    change(e3, subject: x5, object: x7)
    keep(e4, subject: x5, object: x7)
```

## r68
Retires: r51. From: i1511 r68.

```reading
While the release of this repository is before the release of the plugin and an instructions file of this repository holds no old program name, when the person upgrades this repository, the upgrades service shall keep the instructions file.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: agent the person (constant), x6: service the upgrades service (constant)]
  while [x3: instructions file]
    cmp(release(x1), before, release(x2))
    of(x3, x1)
    not [x4: old program name]
      in(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x5, object: x1)
  response
    keep(e2, subject: x6, object: x3)
```

## r69
Retires: r61. From: i1511 r69.

```reading
While the release of this repository is before `0.45.0` and the release of this repository is before the release of the plugin and an instructions file of this repository holds an old program name, when the person upgrades this repository, the upgrades service shall change the old program name and keep the instructions file.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: agent the person (constant), x6: service the upgrades service (constant)]
  while [x3: instructions file, x4: old program name]
    cmp(release(x1)) before `0.45.0`
    cmp(release(x1), before, release(x2))
    of(x3, x1)
    in(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x5, object: x1)
  response
    change(e2, subject: x6, object: x4)
    keep(e3, subject: x6, object: x3)
```

## r70
Retires: r62. From: i1511 r70.

```reading
While the release of this repository is not before `0.45.0` and the release of this repository is before the release of the plugin and an instructions file of this repository holds an old program name, when the person upgrades this repository, the upgrades service shall not change the old program name.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x5: agent the person (constant), x6: service the upgrades service (constant)]
  while [x3: instructions file, x4: old program name]
    not
      cmp(release(x1)) before `0.45.0`
    cmp(release(x1), before, release(x2))
    of(x3, x1)
    in(x4, x3)
  when
    request(e1, upgrades.upgrade, subject: x5, object: x1)
  response
    not
      change(e2, subject: x6, object: x4)
```

## r71
From: i1542 r71.

```reading
While the release of this repository is before the release of the plugin and a requirement group of a capability has a requirement, when the person upgrades this repository, the upgrades service shall change the capability, keep the requirement that has a requirement title and keep no requirement group of the capability.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: requirement group, x4: capability, x5: requirement]
    cmp(release(x1), before, release(x2))
    of(x3, x4)
    of(x5, x3)
  when
    request(e1, upgrades.upgrade, subject: x6, object: x1)
  response [x8: requirement title]
    change(e2, subject: x7, object: x4)
    of(x8, x5)
    keep(e3, subject: x7, object: x5)
    not [x9: requirement group]
      of(x9, x4)
      keep(e4, subject: x7, object: x9)
```

## r72
From: i1542 r72.

```reading
While the release of this repository is before the release of the plugin and a requirement group that serves a job has a requirement of a capability, when the person upgrades this repository, the upgrades service shall keep the requirement that serves the job.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: requirement group, x4: job, x5: requirement, x6: capability]
    cmp(release(x1), before, release(x2))
    serve(subject: x3, object: x4)
    of(x5, x6)
    of(x5, x3)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response
    serve#4(subject: x5, object: x4)
    keep(e2, subject: x8, object: x5)
```

## r73
From: i1542 r73.

```reading
While the release of this repository is before the release of the plugin and a requirement group that has a given block has a requirement of a capability, when the person upgrades this repository, the upgrades service shall keep the requirement that has the given block.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: requirement group, x4: given block, x5: requirement, x6: capability]
    cmp(release(x1), before, release(x2))
    of(x4, x3)
    of(x5, x6)
    of(x5, x3)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response
    of(x4, x5)
    keep(e2, subject: x8, object: x5)
```

## r74
From: i1542 r74.

```reading
While the release of this repository is before the release of the plugin and a requirement group that joins an operation has a requirement of a capability, when the person upgrades this repository, the upgrades service shall keep the requirement that joins the operation.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: requirement group, x4: operation, x5: requirement, x6: capability]
    cmp(release(x1), before, release(x2))
    join#2(subject: x3, object: x4)
    of(x5, x6)
    of(x5, x3)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response
    join#3(subject: x5, object: x4)
    keep(e2, subject: x8, object: x5)
```

## r75
From: i1542 r75.

```reading
While the release of this repository is before the release of the plugin and an item holds a given block of a requirement group and the requirement group has a requirement, when the person upgrades this repository, the upgrades service shall change the item and keep the item that holds the given block of the requirement.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: item, x4: given block, x5: requirement group, x6: requirement]
    cmp(release(x1), before, release(x2))
    of(x4, x5)
    in(x4, x3)
    of(x6, x5)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response [x9: given block]
    change(e2, subject: x8, object: x3)
    of(x9, x6)
    in(x9, x3)
    keep(e3, subject: x8, object: x3)
```

## r76
From: i1542 r76.

```reading
While the release of this repository is before the release of the plugin and an item holds a graph line for a requirement group and the requirement group has a requirement, when the person upgrades this repository, the upgrades service shall change the item and keep the item that holds a graph line for the requirement.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: item, x4: graph line, x5: requirement group, x6: requirement]
    cmp(release(x1), before, release(x2))
    for(x4, x5)
    in(x4, x3)
    of(x6, x5)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response [x9: graph line]
    change(e2, subject: x8, object: x3)
    for(x9, x6)
    in(x9, x3)
    keep(e3, subject: x8, object: x3)
```

## r77
From: i1542 r77.

```reading
While the release of this repository is before the release of the plugin and a capability has a requirement and no requirement group has a requirement of the capability, when the person upgrades this repository, the upgrades service shall not change the capability.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: capability, x4: requirement]
    cmp(release(x1), before, release(x2))
    of(x4, x3)
    not [x5: requirement group, x6: requirement]
      of(x6, x3)
      of(x6, x5)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response
    not
      change(e2, subject: x8, object: x3)
```

## r80
Retires: r78. From: i1773 r80.

```reading
While the release of the plugin is not before `0.85.1` and the release of the plugin is before `0.86.0` and the release of this repository is before the release of the plugin and a requirement group of a capability has a requirement, if the person upgrades this repository, then the upgrades service shall not change the capability.
shall [x1: plugin "the plugin the request is made with" (indexical), x2: repository "the repository the request is made in" (indexical), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: requirement group, x4: capability, x5: requirement]
    not
      cmp(release(x1)) before `0.85.1`
    cmp(release(x1)) before `0.86.0`
    cmp(release(x2), before, release(x1))
    of(x3, x4)
    of(x5, x3)
  if
    request(e1, upgrades.upgrade, subject: x6, object: x2)
  response
    not
      change(e2, subject: x7, object: x4)
```

## r81
Retires: r79. From: i1773 r81.

```reading
While the release of the plugin is not before `0.85.1` and the release of the plugin is before `0.86.0` and this repository has a plugin version file and the release of this repository is not before `0.24.0` and the release of this repository is before the release of the plugin, when the person queries this repository, the upgrades service shall return the release of this repository and no upgrade step whose release is `0.85.0`.
shall [x1: plugin "the plugin the request is made with" (indexical), x2: repository "the repository the request is made in" (indexical), x4: agent the person (constant), x5: service the upgrades service (constant)]
  while [x3: plugin version file]
    not
      cmp(release(x1)) before `0.85.1`
    cmp(release(x1)) before `0.86.0`
    of(x3, x2)
    not
      cmp(release(x2)) before `0.24.0`
    cmp(release(x2), before, release(x1))
  when
    request(e1, upgrades.query, subject: x4, object: x2)
  response [x6: release]
    release(x2) = x6
    return(e2, subject: x5, object: x6)
    not [x7: upgrade step]
      release(x7) = `0.85.0`
      return(e3, subject: x5, object: x7)
```

## r82
From: i1771 r82.

```reading
While the release of this repository is before the release of the plugin and a test module binds the feature of a capability and an upgrade step rewrites the capability and the test module holds the group id of a requirement group of the capability and the requirement group has one requirement, when the person upgrades this repository, the upgrades service shall change the test module and keep the test module that holds the requirement id of the requirement of the requirement group.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x10: agent the person (constant), x11: service the upgrades service (constant)]
  while [x3: test module, x4: capability, x5: feature, x6: upgrade step, x7: requirement group, x8: group id]
    cmp(release(x1), before, release(x2))
    of(x5, x4)
    bind#2(subject: x3, object: x5)
    rewrite#2(subject: x6, object: x4)
    of(x7, x4)
    of(x8, x7)
    in(x8, x3)
    count exactly 1 [x9: requirement]
      scope
        of(x9, x7)
  when
    request(e1, upgrades.upgrade, subject: x10, object: x1)
  response [x12: requirement, x13: requirement id]
    change(e2, subject: x11, object: x3)
    of(x12, x7)
    of(x13, x12)
    in(x13, x3)
    keep(e3, subject: x11, object: x3)
```

## r83
From: i1771 r83.

```reading
While the release of this repository is before the release of the plugin and a test module holds a group id and no requirement group of a capability that has a feature that the test module binds has the group id, when the person upgrades this repository, the upgrades service shall name the test module and the group id and not change the test module.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x8: agent the person (constant), x9: service the upgrades service (constant)]
  while [x3: test module, x4: group id]
    cmp(release(x1), before, release(x2))
    in(x4, x3)
    not [x5: requirement group, x6: capability, x7: feature]
      bind#2(subject: x3, object: x7)
      of(x7, x6)
      of(x5, x6)
      of(x4, x5)
  when
    request(e1, upgrades.upgrade, subject: x8, object: x1)
  response
    name(e2, subject: x9, object: x3)
    name(e3, subject: x9, object: x4)
    not
      change(e4, subject: x9, object: x3)
```

## r85
From: i1771 r85.

```reading
While the release of this repository is before the release of the plugin and a test module binds the feature of a capability and the test module holds the group id of a requirement group of the capability and no upgrade step rewrites the capability, if the person upgrades this repository, then the upgrades service shall not change the group id and not name the group id.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x9: agent the person (constant), x10: service the upgrades service (constant)]
  while [x3: test module, x4: capability, x5: feature, x6: requirement group, x7: group id]
    cmp(release(x1), before, release(x2))
    of(x5, x4)
    bind#2(subject: x3, object: x5)
    of(x6, x4)
    of(x7, x6)
    in(x7, x3)
    not [x8: upgrade step]
      rewrite#2(subject: x8, object: x4)
  if
    request(e1, upgrades.upgrade, subject: x9, object: x1)
  response
    not
      change(e2, subject: x10, object: x7)
    not
      name(e3, subject: x10, object: x7)
```

## r86
From: i1771 r86.

```reading
While the release of this repository is before the release of the plugin and a test module binds the feature of a capability and the test module holds the group id of a requirement group of the capability and the requirement group has at least two requirements, when the person upgrades this repository, the upgrades service shall name the test module and the group id and not change the group id.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x9: agent the person (constant), x10: service the upgrades service (constant)]
  while [x3: test module, x4: capability, x5: feature, x6: requirement group, x7: group id]
    cmp(release(x1), before, release(x2))
    of(x5, x4)
    bind#2(subject: x3, object: x5)
    of(x6, x4)
    of(x7, x6)
    in(x7, x3)
    count at least 2 [x8: requirement]
      scope
        of(x8, x6)
  when
    request(e1, upgrades.upgrade, subject: x9, object: x1)
  response
    name(e2, subject: x10, object: x3)
    name(e3, subject: x10, object: x7)
    not
      change(e4, subject: x10, object: x7)
```

## r87
From: i1774 r87.

```reading
While the release of the plugin is not before `0.86.0` and the release of this repository is not before `0.85.0` and the release of this repository is before `0.86.0` and a requirement group of a capability has a requirement, when the person queries this repository, the upgrades service shall return the release of this repository and an upgrade step whose release is `0.86.0`.
shall [x1: plugin "the plugin the request is made with" (indexical), x2: repository "the repository the request is made in" (indexical), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: requirement group, x4: capability, x5: requirement]
    not
      cmp(release(x1)) before `0.86.0`
    not
      cmp(release(x2)) before `0.85.0`
    cmp(release(x2)) before `0.86.0`
    of(x3, x4)
    of(x5, x3)
  when
    request(e1, upgrades.query, subject: x6, object: x2)
  response [x8: release, x9: upgrade step]
    release(x2) = x8
    return(e2, subject: x7, object: x8)
    release(x9) = `0.86.0`
    return(e3, subject: x7, object: x9)
```

## r88
From: i1863 r88.

```reading
While the release of this repository is before the release of the plugin and a shaping note of an item mentions a quote and the shop directory of this repository holds the quote, when the person upgrades this repository, the upgrades service shall keep the item that refers to the quote and not change the shaping note.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: shaping note, x4: item, x5: quote, x6: shop directory]
    cmp(release(x1), before, release(x2))
    of(x3, x4)
    mention(subject: x3, object: x5)
    of(x6, x1)
    in(x5, x6)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response
    refer#8(subject: x4, to: x5)
    keep(e2, subject: x8, object: x4)
    not
      change(e3, subject: x8, object: x3)
```

## r89
From: i1863 r89.

```reading
While the release of this repository is before the release of the plugin and a shaping note of an item mentions a design-decision and this decisions index holds an index entry of the design-decision, when the person upgrades this repository, the upgrades service shall keep the item that refers to the design-decision and not change the shaping note.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x6: decisions index "the decisions index of this bounded context" (indexical), x8: agent the person (constant), x9: service the upgrades service (constant)]
  while [x3: shaping note, x4: item, x5: design-decision, x7: index entry]
    cmp(release(x1), before, release(x2))
    of(x3, x4)
    mention(subject: x3, object: x5)
    of(x7, x5)
    in(x7, x6)
  when
    request(e1, upgrades.upgrade, subject: x8, object: x1)
  response
    refer#8(subject: x4, to: x5)
    keep(e2, subject: x9, object: x4)
    not
      change(e3, subject: x9, object: x3)
```

## r94
From: i1863 r94.

```reading
While the release of this repository is before the release of the plugin and a shaping note of an item mentions a quote and the shaping note mentions one quote and the item has one shaping note and the item refers to the quote and the item refers to one quote, when the person upgrades this repository, the upgrades service shall keep an item that refers to one quote and not change the shaping note.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x9: agent the person (constant), x10: service the upgrades service (constant)]
  while [x3: shaping note, x4: item, x5: quote]
    cmp(release(x1), before, release(x2))
    of(x3, x4)
    mention(subject: x3, object: x5)
    count exactly 1 [x6: quote]
      scope
        mention(subject: x3, object: x6)
    count exactly 1 [x7: shaping note]
      scope
        of(x7, x4)
    refer#8(subject: x4, to: x5)
    count exactly 1 [x8: quote]
      scope
        refer#8(subject: x4, to: x8)
  when
    request(e1, upgrades.upgrade, subject: x9, object: x1)
  response [x11: item]
    count exactly 1 [x12: quote]
      scope
        refer#8(subject: x11, to: x12)
    keep(e2, subject: x10, object: x11)
    not
      change(e3, subject: x10, object: x3)
```

## r95
From: i1863 r95.

```reading
While the release of this repository is before the release of the plugin and a shaping note of an item mentions a design-decision and the shaping note mentions one design-decision and the item has one shaping note and the item refers to the design-decision and the item refers to one design-decision, when the person upgrades this repository, the upgrades service shall keep an item that refers to one design-decision and not change the shaping note.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x9: agent the person (constant), x10: service the upgrades service (constant)]
  while [x3: shaping note, x4: item, x5: design-decision]
    cmp(release(x1), before, release(x2))
    of(x3, x4)
    mention(subject: x3, object: x5)
    count exactly 1 [x6: design-decision]
      scope
        mention(subject: x3, object: x6)
    count exactly 1 [x7: shaping note]
      scope
        of(x7, x4)
    refer#8(subject: x4, to: x5)
    count exactly 1 [x8: design-decision]
      scope
        refer#8(subject: x4, to: x8)
  when
    request(e1, upgrades.upgrade, subject: x9, object: x1)
  response [x11: item]
    count exactly 1 [x12: design-decision]
      scope
        refer#8(subject: x11, to: x12)
    keep(e2, subject: x10, object: x11)
    not
      change(e3, subject: x10, object: x3)
```

## r96
From: i1863 r96.

```reading
While the release of this repository is before the release of the plugin and a shaping note of an item mentions a quote and the shaping note mentions one quote and the item has one shaping note and the shop directory of this repository holds the quote and the item refers to no quote, when the person upgrades this repository, the upgrades service shall keep an item that refers to one quote.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x10: agent the person (constant), x11: service the upgrades service (constant)]
  while [x3: shaping note, x4: item, x5: quote, x8: shop directory]
    cmp(release(x1), before, release(x2))
    of(x3, x4)
    mention(subject: x3, object: x5)
    count exactly 1 [x6: quote]
      scope
        mention(subject: x3, object: x6)
    count exactly 1 [x7: shaping note]
      scope
        of(x7, x4)
    of(x8, x1)
    in(x5, x8)
    not [x9: quote]
      refer#8(subject: x4, to: x9)
  when
    request(e1, upgrades.upgrade, subject: x10, object: x1)
  response [x12: item]
    count exactly 1 [x13: quote]
      scope
        refer#8(subject: x12, to: x13)
    keep(e2, subject: x11, object: x12)
```

## r97
From: i1863 r97.

```reading
While the release of this repository is before the release of the plugin and a shaping note of an item mentions a design-decision and the shaping note mentions one design-decision and the item has one shaping note and this decisions index holds an index entry of the design-decision and the item refers to no design-decision, when the person upgrades this repository, the upgrades service shall keep an item that refers to one design-decision.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x8: decisions index "the decisions index of this bounded context" (indexical), x11: agent the person (constant), x12: service the upgrades service (constant)]
  while [x3: shaping note, x4: item, x5: design-decision, x9: index entry]
    cmp(release(x1), before, release(x2))
    of(x3, x4)
    mention(subject: x3, object: x5)
    count exactly 1 [x6: design-decision]
      scope
        mention(subject: x3, object: x6)
    count exactly 1 [x7: shaping note]
      scope
        of(x7, x4)
    of(x9, x5)
    in(x9, x8)
    not [x10: design-decision]
      refer#8(subject: x4, to: x10)
  when
    request(e1, upgrades.upgrade, subject: x11, object: x1)
  response [x13: item]
    count exactly 1 [x14: design-decision]
      scope
        refer#8(subject: x13, to: x14)
    keep(e2, subject: x12, object: x13)
```

## r98
From: i1880 r98.

```reading
While the release of this repository is before the release of the plugin and a source item exists and an item derives from the source item and the item has no origin, when the person upgrades this repository, the upgrades service shall keep the item that has an origin that names the source item and keep an item that does not derive from the source item.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: source item, x4: item]
    cmp(release(x1), before, release(x2))
    exists(x3)
    derive#3(subject: x4, from: x3)
    not [x5: origin]
      of(x5, x4)
  when
    request(e1, upgrades.upgrade, subject: x6, object: x1)
  response [x8: origin, x9: item]
    name#3(subject: x8, object: x3)
    of(x8, x4)
    keep(e2, subject: x7, object: x4)
    not
      derive#3(subject: x9, from: x3)
    keep(e3, subject: x7, object: x9)
```

## r99
From: i1880 r99.

```reading
While the release of this repository is before the release of the plugin and a source item exists and an item derives from the source item and the item has an origin, when the person upgrades this repository, the upgrades service shall not change the origin of the item and keep an item that does not derive from the source item.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x6: agent the person (constant), x7: service the upgrades service (constant)]
  while [x3: source item, x4: item, x5: origin]
    cmp(release(x1), before, release(x2))
    exists(x3)
    derive#3(subject: x4, from: x3)
    of(x5, x4)
  when
    request(e1, upgrades.upgrade, subject: x6, object: x1)
  response [x8: origin, x9: item]
    of(x8, x4)
    not
      change(e2, subject: x7, object: x8)
    not
      derive#3(subject: x9, from: x3)
    keep(e3, subject: x7, object: x9)
```

## r100
From: i1880 r100.

```reading
While the release of this repository is before the release of the plugin and an item refers to a context request and the item has no origin and the item derives from no item, when the person upgrades this repository, the upgrades service shall keep the item that has an origin that names the context request.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x7: agent the person (constant), x8: service the upgrades service (constant)]
  while [x3: item, x4: context request]
    cmp(release(x1), before, release(x2))
    refer#8(subject: x3, to: x4)
    not [x5: origin]
      of(x5, x3)
    not [x6: item]
      derive#3(subject: x3, from: x6)
  when
    request(e1, upgrades.upgrade, subject: x7, object: x1)
  response [x9: origin]
    name#3(subject: x9, object: x4)
    of(x9, x3)
    keep(e2, subject: x8, object: x3)
```

## r101
From: i1880 r101.

```reading
While the release of this repository is before the release of the plugin and an item has no origin and the item derives from no item and the item refers to no context request and an opening note of the item mentions a quote and the opening note mentions one quote, when the person upgrades this repository, the upgrades service shall keep the item that has an origin that names the quote.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x10: agent the person (constant), x11: service the upgrades service (constant)]
  while [x3: item, x7: opening note, x8: quote]
    cmp(release(x1), before, release(x2))
    not [x4: origin]
      of(x4, x3)
    not [x5: item]
      derive#3(subject: x3, from: x5)
    not [x6: context request]
      refer#8(subject: x3, to: x6)
    of(x7, x3)
    mention(subject: x7, object: x8)
    count exactly 1 [x9: quote]
      scope
        mention(subject: x7, object: x9)
  when
    request(e1, upgrades.upgrade, subject: x10, object: x1)
  response [x12: origin]
    name#3(subject: x12, object: x8)
    of(x12, x3)
    keep(e2, subject: x11, object: x3)
```

## r102
From: i1880 r102.

```reading
While the release of this repository is before the release of the plugin and an item has no origin and the item derives from no item and the item refers to no context request and an opening note of the item mentions a review finding and the opening note mentions one review finding and the opening note mentions no quote or the opening note mentions at least two quotes, when the person upgrades this repository, the upgrades service shall keep the item that has an origin that names the review finding.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x12: agent the person (constant), x13: service the upgrades service (constant)]
  while [x3: item, x7: opening note, x8: review finding]
    cmp(release(x1), before, release(x2))
    not [x4: origin]
      of(x4, x3)
    not [x5: item]
      derive#3(subject: x3, from: x5)
    not [x6: context request]
      refer#8(subject: x3, to: x6)
    of(x7, x3)
    mention(subject: x7, object: x8)
    count exactly 1 [x9: review finding]
      scope
        mention(subject: x7, object: x9)
    or
      case
        not [x10: quote]
          mention(subject: x7, object: x10)
      case
        count at least 2 [x11: quote]
          scope
            mention(subject: x7, object: x11)
  when
    request(e1, upgrades.upgrade, subject: x12, object: x1)
  response [x14: origin]
    name#3(subject: x14, object: x8)
    of(x14, x3)
    keep(e2, subject: x13, object: x3)
```

## r103
From: i1880 r103.

```reading
While the release of this repository is before the release of the plugin and an item has no origin and the item derives from no item and the item refers to no context request and an opening note of the item mentions a batch and the opening note mentions one batch and the opening note mentions no review finding and the opening note mentions no quote or the opening note mentions at least two quotes, when the person upgrades this repository, the upgrades service shall keep the item that has an origin that names the batch.
shall [x1: repository "the repository the request is made in" (indexical), x2: plugin "the plugin the request is made with" (indexical), x13: agent the person (constant), x14: service the upgrades service (constant)]
  while [x3: item, x7: opening note, x8: batch]
    cmp(release(x1), before, release(x2))
    not [x4: origin]
      of(x4, x3)
    not [x5: item]
      derive#3(subject: x3, from: x5)
    not [x6: context request]
      refer#8(subject: x3, to: x6)
    of(x7, x3)
    mention(subject: x7, object: x8)
    count exactly 1 [x9: batch]
      scope
        mention(subject: x7, object: x9)
    not [x10: review finding]
      mention(subject: x7, object: x10)
    or
      case
        not [x11: quote]
          mention(subject: x7, object: x11)
      case
        count at least 2 [x12: quote]
          scope
            mention(subject: x7, object: x12)
  when
    request(e1, upgrades.upgrade, subject: x13, object: x1)
  response [x15: origin]
    name#3(subject: x15, object: x8)
    of(x15, x3)
    keep(e2, subject: x14, object: x3)
```

## r104
From: i1885 r104.

```reading
While a context folder of this shop holds a repository and the release of the repository is before the release of the plugin and the release of an upgrade step is after the release of the repository, when a session starts, the upgrades service shall notify the person of `an upgrade is needed`, every context name of the context folder, the release of the repository, the release of the plugin and `ask for the upgrade` and change no file.
shall [x2: shop "the shop the request is made in" (indexical), x4: plugin "the plugin the request is made with" (indexical), x7: service the upgrades service (constant), x8: agent the person (constant), x9: text `an upgrade is needed` (constant), x13: text `ask for the upgrade` (constant)]
  while [x1: context folder, x3: repository, x5: upgrade step]
    of(x1, x2)
    in(x3, x1)
    cmp(release(x3), before, release(x4))
    cmp(release(x5), after, release(x3))
  when [x6: session]
    start(e1, subject: x6)
  response [x11: release, x12: release]
    notify(e2, subject: x7, object: x8, of: x9)
    every [x10: context name]
      of(x10, x1)
      scope
        notify(e3, subject: x7, object: x8, of: x10)
    release(x3) = x11
    notify(e4, subject: x7, object: x8, of: x11)
    release(x4) = x12
    notify(e5, subject: x7, object: x8, of: x12)
    notify(e6, subject: x7, object: x8, of: x13)
    not [x14: file]
      change(e7, subject: x7, object: x14)
```

## r105
From: i1885 r105.

```reading
While a context folder of this shop holds a repository and the release of the repository is before the release of the plugin and the release of every upgrade step is not after the release of the repository and the release of every plugin notice for the context folder is not the same as the release of the plugin, when a session starts, the upgrades service shall notify the person of `nothing is to be done`, every context name of the context folder, the release of the repository and the release of the plugin.
shall [x2: shop "the shop the request is made in" (indexical), x4: plugin "the plugin the request is made with" (indexical), x8: service the upgrades service (constant), x9: agent the person (constant), x10: text `nothing is to be done` (constant)]
  while [x1: context folder, x3: repository]
    of(x1, x2)
    in(x3, x1)
    cmp(release(x3), before, release(x4))
    every [x5: upgrade step]
      scope
        not
          cmp(release(x5), after, release(x3))
    every [x6: plugin notice]
      for(x6, x1)
      scope
        not
          cmp(release(x6), same, release(x4))
  when [x7: session]
    start(e1, subject: x7)
  response [x12: release, x13: release]
    notify(e2, subject: x8, object: x9, of: x10)
    every [x11: context name]
      of(x11, x1)
      scope
        notify(e3, subject: x8, object: x9, of: x11)
    release(x3) = x12
    notify(e4, subject: x8, object: x9, of: x12)
    release(x4) = x13
    notify(e5, subject: x8, object: x9, of: x13)
```

## r106
From: i1885 r106.

```reading
While a context folder of this shop holds a repository and the release of the repository is before the release of the plugin and the release of every upgrade step is not after the release of the repository and the release of every plugin notice for the context folder is not the same as the release of the plugin, when a session starts, the upgrades service shall keep a plugin notice for the context folder and the release of the plugin and change no file.
shall [x2: shop "the shop the request is made in" (indexical), x4: plugin "the plugin the request is made with" (indexical), x8: service the upgrades service (constant)]
  while [x1: context folder, x3: repository]
    of(x1, x2)
    in(x3, x1)
    cmp(release(x3), before, release(x4))
    every [x5: upgrade step]
      scope
        not
          cmp(release(x5), after, release(x3))
    every [x6: plugin notice]
      for(x6, x1)
      scope
        not
          cmp(release(x6), same, release(x4))
  when [x7: session]
    start(e1, subject: x7)
  response [x9: plugin notice, x10: release]
    for(x9, x1)
    keep(e2, subject: x8, object: x9)
    release(x4) = x10
    keep(e3, subject: x8, object: x10)
    not [x11: file]
      change(e4, subject: x8, object: x11)
```

# batches: every live line with its intended reading (the domain contract, 0.38.0)

## r52
From: batches#r15, reworded in request words (0.38.0).

```reading
When the person abandons a batch, the batches service shall keep no review folder of the batch.
shall [x1: agent the person (constant), x3: service the batches service (constant)]
  when [x2: batch]
    request(e1, batches.abandon, subject: x1, object: x2)
  response
    not [x4: review folder]
      of(x4, x2)
      keep(e2, subject: x3, object: x4)
```

## r56
From: batches#r25, reworded in request words (0.38.0).

```reading
While a batch is `building`, when a session resumes the batch, the batches service shall return the batch plan of the batch and not ask a question.
shall [x3: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `building`
  when [x2: session]
    request(e1, batches.resume, subject: x2, object: x1)
  response [x4: batch plan]
    of(x4, x1)
    return(e2, subject: x3, object: x4)
    not [x5: question]
      request(e3, context requests.ask, subject: x3, object: x5)
```

## r61
From: batches#r38, reworded in request words (0.38.0).

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the status of an item in the batch is `needs-input` and a scenario of the item breaks in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x8: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: item, x5: scenario, x6: workspace]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    in(x4, x2)
    status(x4) = `needs-input`
    of(x5, x4)
    of(x6, x3)
    break#2(subject: x5, in: x6)
  when [x7: session]
    request(e1, batches.finish, subject: x7, object: x3)
  response
    initiates(e2, subject: x8, status(x3) = `done`)
```

## r62
From: batches#r34, reworded in request words (0.38.0).

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and another item in the batch is `in-batch` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x8: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: item, x5: scenario, x6: workspace]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    distinct(x4, x1)
    in(x4, x2)
    status(x4) = `in-batch`
    of(x5, x4)
    of(x6, x3)
    succeed(subject: x5, in: x6)
  when [x7: session]
    request(e1, batches.finish, subject: x7, object: x3)
  response
    initiates(e2, subject: x8, status(x3) = `done`)
```

## r63
From: batches#r36, reworded in request words (0.38.0).

```reading
While a batch holds an item and the batch has a task, when the person monitors the batch, the batches service shall return the item, the task and the status of the task.
shall [x4: agent the person (constant), x5: service the batches service (constant)]
  while [x1: batch, x2: item, x3: task]
    in(x2, x1)
    of(x3, x1)
  when
    request(e1, batches.monitor, subject: x4, object: x1)
  response [x6: status]
    return(e2, subject: x5, object: x2)
    return(e3, subject: x5, object: x3)
    status(x3) = x6
    return(e4, subject: x5, object: x6)
```

## r70
From: batches#r45, reworded in request words (0.38.0).

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the status of an item in the batch is `needs-input` and the item has a requirement that is not in the workspace of the batch and a scenario of the item breaks in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x10: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: item, x5: requirement, x6: workspace, x7: scenario, x8: workspace]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    in(x4, x2)
    status(x4) = `needs-input`
    of(x6, x2)
    not
      in(x5, x6)
    of(x5, x4)
    of(x7, x4)
    of(x8, x3)
    break#2(subject: x7, in: x8)
  when [x9: session]
    request(e1, batches.finish, subject: x9, object: x3)
  response
    initiates(e2, subject: x10, status(x3) = `done`)
```

## r77
From: b449 r77.

```reading
While a task of an item is `running` and the workspace of the task holds a virtual environment and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x7: service the batches service (constant)]
  while [x1: task, x2: item, x3: workspace, x4: virtual environment, x5: scenario]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x1)
    in(x4, x3)
    of(x5, x2)
    succeed(subject: x5, in: x3)
  when [x6: session]
    request(e1, batches.finish, subject: x6, object: x1)
  response
    initiates(e2, subject: x7, status(x1) = `done`)
```

## r78
From: b456 r78.

```reading
While a task of an item is `running` and a scenario breaks in the workspace of the task and the scenario has a capability and the item holds no requirement id that is in the capability and no kept change in the workspace of the task touches the feature of the capability, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x10: service the batches service (constant)]
  while [x1: task, x2: item, x3: scenario, x4: workspace, x5: capability]
    of(x1, x2)
    status(x1) = `running`
    of(x4, x1)
    break#2(subject: x3, in: x4)
    of(x5, x3)
    not [x6: requirement id]
      in(x6, x5)
      in(x6, x2)
    not [x7: kept change, x8: feature]
      in(x7, x4)
      of(x8, x5)
      touch(subject: x7, object: x8)
  when [x9: session]
    request(e1, batches.finish, subject: x9, object: x1)
  response
    initiates(e2, subject: x10, status(x1) = `done`)
```

## r83
From: b460 r83.

```reading
While an item is not `in-batch`, if the person amends the item, then the batches service shall refuse the request and name the item.
shall [x2: agent the person (constant), x3: service the batches service (constant), x4: request "the request the trigger makes" (indexical)]
  while [x1: item]
    not
      status(x1) = `in-batch`
  if
    request(e1, batches.amend, subject: x2, object: x1)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x1)
```

## r84
From: b462 r84.

```reading
When the person configures a setting with a setting value, the batches service shall keep a settings file that holds the setting, keep the settings file that conforms to the delivery settings form and complete the request.
shall [x1: agent the person (constant), x4: service the batches service (constant), x6: artifact the delivery settings form (constant), x7: request "the request the trigger makes" (indexical)]
  when [x2: setting, x3: setting value]
    request(e1, batches.configure, subject: x1, object: x2)
    param(e1, setting value, x3)
  response [x5: settings file]
    in(x2, x5)
    keep(e2, subject: x4, object: x5)
    conforms(x5, x6)
    keep(e3, subject: x4, object: x5)
    complete(e4, subject: x4, object: x7)
```

## r85
From: b462 r85.

```reading
If the person configures a setting that does not conform to the delivery settings form, then the batches service shall refuse the request and name the setting.
shall [x1: agent the person (constant), x3: artifact the delivery settings form (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x2: setting]
    not
      conforms(x2, x3)
    request(e1, batches.configure, subject: x1, object: x2)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r86
From: b462 r86.

```reading
If the person configures a setting with a setting value that does not conform to the delivery settings form, then the batches service shall refuse the request and name the setting value.
shall [x1: agent the person (constant), x4: artifact the delivery settings form (constant), x5: service the batches service (constant), x6: request "the request the trigger makes" (indexical)]
  if [x2: setting, x3: setting value]
    not
      conforms(x3, x4)
    request(e1, batches.configure, subject: x1, object: x2)
    param(e1, setting value, x3)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r96
From: b486 r96.

```reading
While an item in a batch is `in-batch` and the item does not meet the readiness bar, if the person amends the item, then the batches service shall refuse the request, name the item and change nothing.
shall [x3: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: agent the person (constant), x5: service the batches service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: batch]
    in(x1, x2)
    status(x1) = `in-batch`
    not
      meet(subject: x1, object: x3)
  if
    request(e1, batches.amend, subject: x4, object: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
    not [x7: thing]
      change(e4, subject: x5, object: x7)
```

## r98
From: b75 r98.

```reading
While a settings file holds a batch rule, when the person opens a batch, the batches service shall keep a batch brief that holds the batch rule.
shall [x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: settings file, x2: batch rule]
    in(x2, x1)
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response [x6: batch brief]
    in(x2, x6)
    keep(e2, subject: x5, object: x6)
```

## r99
From: b75 r99.

```reading
While no settings file holds a batch rule, when the person opens a batch, the batches service shall keep a batch brief that holds no batch rule.
shall [x3: agent the person (constant), x5: service the batches service (constant)]
  while
    not [x1: settings file, x2: batch rule]
      in(x2, x1)
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response [x6: batch brief]
    not [x7: batch rule]
      in(x7, x6)
    keep(e2, subject: x5, object: x6)
```

## r100
Retires: r50. From: b578 r100.

```reading
While an item in a batch is `in-batch`, when the person merges the proposed change of the batch, the batches service shall deliver the item and set the status of the batch to `merged`.
shall [x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: item, x2: batch]
    in(x1, x2)
    status(x1) = `in-batch`
  when [x4: proposed change]
    of(x4, x2)
    request(e1, batches.merge, subject: x3, object: x4)
  response
    request(e2, backlog.deliver, subject: x5, object: x1)
    initiates(e3, subject: x5, status(x2) = `merged`)
```

## r102
Retires: r59. From: b580 r102.

```reading
When the person merges the proposed change of a batch, the batches service shall keep no review folder of the batch and return the batch summary of the batch.
shall [x1: agent the person (constant), x4: service the batches service (constant)]
  when [x2: batch, x3: proposed change]
    of(x3, x2)
    request(e1, batches.merge, subject: x1, object: x3)
  response [x6: batch summary]
    not [x5: review folder]
      of(x5, x2)
      keep(e2, subject: x4, object: x5)
    of(x6, x2)
    return(e3, subject: x4, object: x6)
```

## r104
Retires: r103. From: b581 r104.

```reading
When the person opens a batch, the batches service shall keep a batch brief that holds a batch summary form and return the batch brief.
shall [x1: agent the person (constant), x3: service the batches service (constant)]
  when [x2: batch]
    request(e1, batches.open, subject: x1, object: x2)
  response [x4: batch brief, x5: batch summary form]
    in(x5, x4)
    keep(e2, subject: x3, object: x4)
    return(e3, subject: x3, object: x4)
```

## r105
Retires: r65. From: b578 r105.

```reading
While an item in a batch is `in-batch` and the item has a request line of a context request and the context request is `accepted`, when the person merges the proposed change of the batch, the batches service shall resolve the context request.
shall [x5: agent the person (constant), x7: service the batches service (constant)]
  while [x1: item, x2: batch, x3: request line, x4: context request]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x4)
    of(x3, x1)
    status(x4) = `accepted`
  when [x6: proposed change]
    of(x6, x2)
    request(e1, batches.merge, subject: x5, object: x6)
  response
    request(e2, context requests.resolve, subject: x7, object: x4)
```

## r110
Retires: r55. From: b578 r110.

```reading
While an item is not `ready` or `delivered` and a dependency on the item exists and another item whose status is `ready` has the dependency, when the person opens a batch, the batches service shall not allocate the item.
shall [x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: item, x2: dependency, x3: item]
    not
      status(x1) = `ready`
    not
      status(x1) = `delivered`
    on(x2, x1)
    exists(x2)
    distinct(x3, x1)
    status(x3) = `ready`
    of(x2, x3)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response
    not
      request(e2, backlog.allocate, subject: x6, object: x3)
```

## r111
Retires: r57. From: b578 r111.

```reading
While an item in a batch is `in-batch`, when a session parks the item, the batches service shall suspend the item with a question and not set the status of the batch to `abandoned`.
shall [x4: service the batches service (constant)]
  while [x1: item, x2: batch]
    in(x1, x2)
    status(x1) = `in-batch`
  when [x3: session]
    request(e1, batches.park, subject: x3, object: x1)
  response [x5: question]
    request(e2, backlog.suspend, subject: x4, object: x1)
    param(e2, question, x5)
    not
      initiates(e3, subject: x4, status(x2) = `abandoned`)
```

## r112
Retires: r58. From: b578 r112.

```reading
While a batch is `building`, when the person abandons the batch, the batches service shall set the status of the batch to `abandoned` and restore every item in the batch whose status is `in-batch`.
shall [x2: agent the person (constant), x3: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `building`
  when
    request(e1, batches.abandon, subject: x2, object: x1)
  response
    initiates(e2, subject: x3, status(x1) = `abandoned`)
    every [x4: item]
      in(x4, x1)
      status(x4) = `in-batch`
      scope
        request(e3, backlog.restore, subject: x3, object: x4)
```

## r125
From: b600 r125.

```reading
While an item in a batch is `in-batch` and a review of the batch holds a review finding, when the person amends the item with the review finding, the batches service shall keep a kept change for the review finding.
shall [x5: agent the person (constant), x6: service the batches service (constant)]
  while [x1: item, x2: batch, x3: review, x4: review finding]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x2)
    in(x4, x3)
  when
    request(e1, batches.amend, subject: x5, object: x1)
    param(e1, review finding, x4)
  response [x7: kept change]
    for(x7, x4)
    keep(e2, subject: x6, object: x7)
```

## r131
Retires: r107. From: b663 r131.

```reading
While an item is `ready` and the item exceeds the review limit, when the person opens a batch, the batches service shall not allocate the item.
shall [x2: agent the review limit (constant), x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: item]
    status(x1) = `ready`
    exceed#6(subject: x1, object: x2)
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response
    not
      request(e2, backlog.allocate, subject: x5, object: x1)
```

## r171
From: b740 r171.

```reading
While an item in a batch is `in-batch` and a review of the batch holds a review finding, when the person amends the item, the batches service shall keep a kept change for the review finding.
shall [x5: agent the person (constant), x6: service the batches service (constant)]
  while [x1: item, x2: batch, x3: review, x4: review finding]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x2)
    in(x4, x3)
  when
    request(e1, batches.amend, subject: x5, object: x1)
  response [x7: kept change]
    for(x7, x4)
    keep(e2, subject: x6, object: x7)
```

## r173
From: b741 r173.

```reading
While an item is `ready` and the item meets the readiness bar and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision whose status is `accepted`, when the person opens a batch, the batches service shall set the status of the design-decision to `superseded`, keep a design-decision that supersedes the design-decision and name the design-decision.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x7: agent the person (constant), x9: service the batches service (constant)]
  while [x1: item, x3: requirement, x4: requirement, x5: design-decision, x6: requirement id]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    status(x5) = `accepted`
    enforce(subject: x4, object: x5)
    of(x6, x4)
    retire(subject: x3, object: x6)
  when [x8: batch]
    request(e1, batches.open, subject: x7, object: x8)
  response [x10: design-decision]
    initiates(e2, subject: x9, status(x5) = `superseded`)
    supersede(subject: x10, object: x5)
    keep(e3, subject: x9, object: x10)
    name(e4, subject: x9, object: x10)
```

## r177
From: b750 r177.

```reading
While an item is `ready` and the item meets the readiness bar and the item holds a requirement and the requirement retires the requirement id of a requirement that enforces a design-decision whose status is `accepted` and a requirement that enforces the design-decision has a requirement id and another item that meets the readiness bar holds another requirement and the requirement retires the requirement id, when the person opens a batch, the batches service shall keep a design-decision that the requirement enforces.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x11: agent the person (constant), x13: service the batches service (constant)]
  while [x1: item, x3: requirement, x4: requirement, x5: design-decision, x6: requirement id, x7: requirement, x8: requirement id, x9: item, x10: requirement]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    status(x5) = `accepted`
    enforce(subject: x4, object: x5)
    of(x6, x4)
    retire(subject: x3, object: x6)
    enforce(subject: x7, object: x5)
    of(x8, x7)
    distinct(x9, x1)
    meet(subject: x9, object: x2)
    distinct(x10, x7)
    in(x10, x9)
    retire(subject: x10, object: x8)
  when [x12: batch]
    request(e1, batches.open, subject: x11, object: x12)
  response [x14: design-decision]
    enforce(subject: x10, object: x14)
    keep(e2, subject: x13, object: x14)
```

## r187
Retires: r130. From: b758 r187.

```reading
While an item is `ready` and the item does not meet the readiness bar and the item does not exceed the review limit, when the person opens a batch, the batches service shall reopen the item and name every bar check that the item does not meet.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x3: agent the review limit (constant), x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: item]
    status(x1) = `ready`
    not
      meet(subject: x1, object: x2)
    not
      exceed#6(subject: x1, object: x3)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response
    request(e2, backlog.reopen, subject: x6, object: x1)
    every [x7: bar check]
      not
        meet(subject: x1, object: x7)
      scope
        name(e3, subject: x6, object: x7)
```

## r190
From: b764 r190.

```reading
While an item is `ready` and the item meets the readiness bar and the item holds a term of a pack and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep the pack that has the term.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x7: agent the person (constant), x9: service the batches service (constant)]
  while [x1: item, x3: term, x4: pack, x5: capability, x6: requirement id]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    of(x3, x4)
    in(x3, x1)
    in(x6, x1)
    in(x6, x5)
  when [x8: batch]
    request(e1, batches.open, subject: x7, object: x8)
  response
    of(x3, x4)
    keep(e2, subject: x9, object: x4)
```

## r191
From: b764 r191.

```reading
While an item is `ready` and the item meets the readiness bar and the item holds an operation table and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep an adapter contract that holds the operation table.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x6: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item, x3: operation table, x4: capability, x5: requirement id]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    in(x5, x1)
    in(x5, x4)
  when [x7: batch]
    request(e1, batches.open, subject: x6, object: x7)
  response [x9: adapter contract]
    in(x3, x9)
    keep(e2, subject: x8, object: x9)
```

## r195
Retires: r180. From: b874 r195.

```reading
When the specification service completes the request to apply an item to a specification, the batches service shall validate the specification with the item.
shall [x1: service the specification service (constant), x5: service the batches service (constant)]
  when [x2: request, x3: item, x4: specification]
    request(x2, specification.apply, object: x3, to: x4)
    complete(e1, subject: x1, object: x2)
  response
    request(e2, specification.check, subject: x5, object: x4)
    param(e2, item, x3)
```

## r196
Retires: r181. From: b874 r196.

```reading
While the workspace of a task of an item has a specification, when the specification service fails the request to validate the specification, the batches service shall reopen the item and name every rule that a requirement of the item violates.
shall [x5: service the specification service (constant), x7: service the batches service (constant)]
  while [x1: task, x2: item, x3: workspace, x4: specification]
    of(x1, x2)
    of(x3, x1)
    of(x4, x3)
  when [x6: request]
    request(x6, specification.check, object: x4)
    fail(e1, subject: x5, object: x6)
  response
    request(e2, backlog.reopen, subject: x7, object: x2)
    every [x8: rule, x9: requirement]
      of(x9, x2)
      violate(subject: x9, object: x8)
      scope
        name(e3, subject: x7, object: x8)
```

## r197
Retires: r184. From: b874 r197.

```reading
While the workspace of a task of an item has a specification, when the specification service completes the request to validate the specification, the batches service shall keep a kept change that cites the item.
shall [x5: service the specification service (constant), x7: service the batches service (constant)]
  while [x1: task, x2: item, x3: workspace, x4: specification]
    of(x1, x2)
    of(x3, x1)
    of(x4, x3)
  when [x6: request]
    request(x6, specification.check, object: x4)
    complete(e1, subject: x5, object: x6)
  response [x8: kept change]
    cite(subject: x8, object: x2)
    keep(e2, subject: x7, object: x8)
```

## r198
Retires: r185. From: b874 r198.

```reading
While an item in a batch is `in-batch` and a task of the item is `running`, when the person amends the item, the batches service shall apply the item to the specification of the workspace of the task.
shall [x4: agent the person (constant), x5: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
  when
    request(e1, batches.amend, subject: x4, object: x1)
  response [x6: workspace, x7: specification]
    of(x6, x3)
    of(x7, x6)
    request(e2, specification.apply, subject: x5, object: x1, to: x7)
```

## r199
Retires: r170. From: b874 r199.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a requirement and the workspace of the task has a feature generator, when the person amends the item, the batches service shall keep a workspace of the task that holds a feature of the feature generator.
shall [x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: requirement, x5: workspace, x6: feature generator]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    in(x4, x1)
    of(x5, x3)
    of(x6, x5)
  when
    request(e1, batches.amend, subject: x7, object: x1)
  response [x9: workspace, x10: feature]
    of(x9, x3)
    of(x10, x6)
    in(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r200
Retires: r172. From: b874 r200.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a requirement and this corpus holds the requirement, when the person amends the item, the batches service shall keep a corpus that conforms to the corpus form and keep a workspace of the task that holds the corpus.
shall [x5: corpus "the corpus of the bounded context the command runs in" (indexical), x6: agent the person (constant), x7: service the batches service (constant), x9: artifact the corpus form (constant)]
  while [x1: item, x2: batch, x3: task, x4: requirement]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    in(x4, x1)
    in(x4, x5)
  when
    request(e1, batches.amend, subject: x6, object: x1)
  response [x8: corpus, x10: workspace]
    conforms(x8, x9)
    keep(e2, subject: x7, object: x8)
    of(x10, x3)
    in(x8, x10)
    keep(e3, subject: x7, object: x10)
```

## r201
Retires: r175. From: b874 r201.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the workspace of the task has a feature generator and the feature generator is `unresponsive`, if the person amends the item, then the batches service shall refuse the request, name the feature generator and change nothing.
shall [x6: agent the person (constant), x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: batch, x3: task, x4: workspace, x5: feature generator]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x3)
    of(x5, x4)
    responsiveness(x5) = `unresponsive`
  if
    request(e1, batches.amend, subject: x6, object: x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x5)
    not [x9: thing]
      change(e4, subject: x7, object: x9)
```

## r202
From: b874 r202.

```reading
While an item in a batch is `in-batch` and a task of the item has a workspace and the item has a dependency on an item that holds a requirement, when the person opens the batch, the batches service shall keep the workspace that holds the requirement.
shall [x8: agent the person (constant), x9: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: workspace, x5: dependency, x6: item, x7: requirement]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    of(x4, x3)
    in(x7, x6)
    on(x5, x6)
    of(x5, x1)
  when
    request(e1, batches.open, subject: x8, object: x2)
  response
    in(x7, x4)
    keep(e2, subject: x9, object: x4)
```

## r203
From: b889 r203.

```reading
When the batches service reopens an item in a batch, the batches service shall reopen every item in the batch that has a dependency on the item.
shall [x1: service the batches service (constant)]
  when [x2: item, x3: batch]
    in(x2, x3)
    request(e1, backlog.reopen, subject: x1, object: x2)
  response
    every [x4: item, x5: dependency]
      in(x4, x3)
      on(x5, x2)
      of(x5, x4)
      scope
        request(e2, backlog.reopen, subject: x1, object: x4)
```

## r204
From: b889 r204.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the item has a dependency on an item in the batch, when the person amends the item, the batches service shall apply the item to the specification of the workspace of the task.
shall [x6: agent the person (constant), x7: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: dependency, x5: item]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    in(x5, x2)
    on(x4, x5)
    of(x4, x1)
  when
    request(e1, batches.amend, subject: x6, object: x5)
  response [x8: workspace, x9: specification]
    of(x8, x3)
    of(x9, x8)
    request(e2, specification.apply, subject: x7, object: x5, to: x9)
```

## r206
Retires: r192. From: b790 r206.

```reading
While an item is `ready` and the item meets the readiness bar and the item moves a term that means an element and a module holds the element and a capability holds a requirement id that the item holds, when the person opens a batch, the batches service shall keep the module that holds the term.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the person (constant), x10: service the batches service (constant)]
  while [x1: item, x3: term, x4: element, x5: module, x6: capability, x7: requirement id]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    mean(subject: x3, object: x4)
    move(subject: x1, object: x3)
    in(x4, x5)
    in(x7, x1)
    in(x7, x6)
  when [x9: batch]
    request(e1, batches.open, subject: x8, object: x9)
  response
    in(x3, x5)
    keep(e2, subject: x10, object: x5)
```

## r209
From: b940 r209.

```reading
While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds the `venv` virtual environment and the base checkout does not hold the `.venv` virtual environment, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x6: base checkout "the working tree the request is made in" (indexical), x7: virtual environment `venv` (parameter), x8: virtual environment `.venv` (parameter), x10: service the batches service (constant)]
  while [x1: task, x2: item, x3: scenario, x4: workspace]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x2)
    of(x4, x1)
    succeed(subject: x3, in: x4)
    not [x5: virtual environment]
      in(x5, x4)
    in(x7, x6)
    not
      in(x8, x6)
  when [x9: session]
    request(e1, batches.finish, subject: x9, object: x1)
  response
    initiates(e2, subject: x10, status(x1) = `done`)
```

## r223
From: b1043 r223.

```reading
While a context folder holds a layout file that has a shop directory, when the person opens a batch, the batches service shall keep a batch plan in the shop directory of the layout file.
shall [x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: context folder, x2: layout file, x3: shop directory]
    of(x3, x2)
    in(x2, x1)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response [x7: batch plan, x8: shop directory]
    of(x8, x2)
    in(x7, x8)
    keep(e2, subject: x6, object: x7)
```

## r227
From: b1063 r227.

```reading
While a session works in a project folder and a task of an item is `running` and the item holds a chore and the chore holds a file and a kept change in the workspace of the task touches the file and the chore does not break in the workspace of the task, when the session finishes the task, the batches service shall set the status of the task to `done`.
shall [x9: service the batches service (constant)]
  while [x1: session, x2: project folder, x3: task, x4: item, x5: chore, x6: file, x7: kept change, x8: workspace]
    work(subject: x1, in: x2)
    of(x3, x4)
    status(x3) = `running`
    in(x5, x4)
    in(x6, x5)
    of(x8, x3)
    in(x7, x8)
    touch(subject: x7, object: x6)
    not
      break#2(subject: x5, in: x8)
  when
    request(e1, batches.finish, subject: x1, object: x3)
  response
    initiates(e2, subject: x9, status(x3) = `done`)
```

## r229
From: b394 r229.

```reading
While no shared store exists, if the person opens a batch, then the batches service shall refuse the request and name the shared store.
shall [x2: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x6: shared store "the shared store of this repository" (indexical)]
  while
    not [x1: shared store]
      exists(x1)
  if [x3: batch]
    request(e1, batches.open, subject: x2, object: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x6)
```

## r230
From: b394 r230.

```reading
While the access of the issue host is `denied`, if the person opens a batch, then the batches service shall refuse the request and name the issue host and the `issue host denying access` reason.
shall [x1: issue host "the issue host of this repository" (indexical), x2: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x6: reason `issue host denying access` (parameter)]
  while
    access(x1) = `denied`
  if [x3: batch]
    request(e1, batches.open, subject: x2, object: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    name(e4, subject: x4, object: x6)
```

## r231
From: b507 r231.

```reading
While an item is `ready` and the item meets the readiness bar and a scenario of the item refers to the requirement id of a requirement of the item and a workspace of a batch holds the requirement and the scenario does not succeed in the workspace and the scenario does not break in the workspace, when the person opens the batch, the batches service shall name the scenario.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the person (constant), x9: service the batches service (constant)]
  while [x1: item, x3: scenario, x4: requirement, x5: requirement id, x6: workspace, x7: batch]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    of(x3, x1)
    of(x4, x1)
    of(x5, x4)
    refer(subject: x3, to: x5)
    of(x6, x7)
    in(x4, x6)
    not
      succeed(subject: x3, in: x6)
    not
      break#2(subject: x3, in: x6)
  when
    request(e1, batches.open, subject: x8, object: x7)
  response
    name(e2, subject: x9, object: x3)
```

## r235
From: b1177 r235.

```reading
While the shared store is `unreachable`, if the person opens a batch, then the batches service shall refuse the request and name the shared store and the `shared store unreachable` reason.
shall [x1: shared store "the shared store of this repository" (indexical), x2: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x6: reason `shared store unreachable` (parameter)]
  while
    availability(x1) = `unreachable`
  if [x3: batch]
    request(e1, batches.open, subject: x2, object: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    name(e4, subject: x4, object: x6)
```

## r236
From: b1195 r236.

```reading
While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and a test run of the task selects at most ten tests, when a session finishes the task, the batches service shall set the status of the task to `done` and keep a test run of the task whose parallelism is `serial`.
shall [x8: service the batches service (constant)]
  while [x1: task, x2: item, x3: scenario, x4: workspace, x5: test run]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x2)
    of(x4, x1)
    succeed(subject: x3, in: x4)
    of(x5, x1)
    count at most 10 [x6: test]
      scope
        select(subject: x5, object: x6)
  when [x7: session]
    request(e1, batches.finish, subject: x7, object: x1)
  response [x9: test run]
    initiates(e2, subject: x8, status(x1) = `done`)
    of(x9, x1)
    parallelism(x9) = `serial`
    keep(e3, subject: x8, object: x9)
```

## r237
From: b1195 r237.

```reading
While an item is `ready` and the item holds a requirement and the item meets the readiness bar and the item holds at most ten requirements, when the person opens a batch, the batches service shall keep a test run of the batch whose parallelism is `serial`.
shall [x3: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the person (constant), x7: service the batches service (constant)]
  while [x1: item, x2: requirement]
    status(x1) = `ready`
    in(x2, x1)
    meet(subject: x1, object: x3)
    count at most 10 [x4: requirement]
      scope
        in(x4, x1)
  when [x6: batch]
    request(e1, batches.open, subject: x5, object: x6)
  response [x8: test run]
    of(x8, x6)
    parallelism(x8) = `serial`
    keep(e2, subject: x7, object: x8)
```

## r239
From: b1206 r239.

```reading
While a task of an item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a layout path and no settings file holds a layout rule and no scenario breaks in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x11: service the batches service (constant)]
  while [x1: task, x2: item, x3: kept change, x4: workspace, x5: Python file, x6: layout path]
    of(x1, x2)
    status(x1) = `running`
    of(x4, x1)
    in(x3, x4)
    touch(subject: x3, object: x5)
    add(subject: x5, object: x6)
    not [x7: settings file, x8: layout rule]
      in(x8, x7)
    not [x9: scenario]
      break#2(subject: x9, in: x4)
  when [x10: session]
    request(e1, batches.finish, subject: x10, object: x1)
  response
    initiates(e2, subject: x11, status(x1) = `done`)
```

## r240
From: b1206 r240.

```reading
While no settings file holds a review check, the batches service shall not keep a review brief that holds a code rule that no settings file holds.
shall [x3: service the batches service (constant)]
  while
    not [x1: settings file, x2: review check]
      in(x2, x1)
  response
    not [x4: review brief, x5: code rule]
      not [x6: settings file]
        in(x5, x6)
      in(x5, x4)
      keep(e1, subject: x3, object: x4)
```

## r245
From: b1097 r245.

```reading
While an item is `ready` and the item meets the readiness bar and the item id of the item conforms to the item id form, when the person opens a batch, the batches service shall keep a task of the item whose workspace has a workspace name that holds the item id of the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: artifact the item id form (constant), x5: agent the person (constant), x7: service the batches service (constant)]
  while [x1: item, x3: item id]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    of(x3, x1)
    conforms(x3, x4)
  when [x6: batch]
    request(e1, batches.open, subject: x5, object: x6)
  response [x8: task, x9: workspace, x10: workspace name]
    of(x8, x1)
    of(x9, x8)
    in(x3, x10)
    of(x10, x9)
    keep(e2, subject: x7, object: x8)
```

## r246
From: b1212 r246.

```reading
While a batch exists and an epic whose status is `started` holds no item in the batch, when the person merges the proposed change of the batch, the batches service shall not return the epic.
shall [x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: batch, x2: epic]
    exists(x1)
    status(x2) = `started`
    not [x3: item]
      in(x3, x1)
      in(x3, x2)
  when [x5: proposed change]
    of(x5, x1)
    request(e1, batches.merge, subject: x4, object: x5)
  response
    not
      return(e2, subject: x6, object: x2)
```

## r247
From: b1212 r247.

```reading
While an epic whose status is `started` holds an item in a batch, when the person merges the proposed change of the batch, the batches service shall return the epic and every item in the epic whose status is not `delivered`.
shall [x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: epic, x2: item, x3: batch]
    status(x1) = `started`
    in(x2, x3)
    in(x2, x1)
  when [x5: proposed change]
    of(x5, x3)
    request(e1, batches.merge, subject: x4, object: x5)
  response
    return(e2, subject: x6, object: x1)
    every [x7: item]
      in(x7, x1)
      not
        status(x7) = `delivered`
      scope
        return(e3, subject: x6, object: x7)
```

## r261
From: i1243 r261.

```reading
When the implementers service completes the request to repair a task, the driver shall finish the task.
shall [x1: service the implementers service (constant), x4: agent the driver (constant)]
  when [x2: request, x3: task]
    request(x2, implementers.repair, object: x3)
    complete(e1, subject: x1, object: x2)
  response
    request(e2, batches.finish, subject: x4, object: x3)
```

## r264
From: i1243 r264.

```reading
When the implementers service completes the request to build a task, the driver shall finish the task.
shall [x1: service the implementers service (constant), x4: agent the driver (constant)]
  when [x2: request, x3: task]
    request(x2, implementers.build, object: x3)
    complete(e1, subject: x1, object: x2)
  response
    request(e2, batches.finish, subject: x4, object: x3)
```

## r267
From: i1246 r267.

```reading
When the reviews service completes the request to review a proposed change and returns a review, the driver shall conclude the review.
shall [x1: service the reviews service (constant), x5: agent the driver (constant)]
  when [x2: request, x3: proposed change, x4: review]
    request(x2, reviews.review, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response
    request(e2, reviews.conclude, subject: x5, object: x4)
```

## r271
From: i1246 r271.

```reading
While a batch is `building` and the status of every item in the batch is `needs-input`, when the batches service completes the request to park an item in the batch, the driver shall abandon the batch.
shall [x3: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: batch]
    status(x1) = `building`
    every [x2: item]
      in(x2, x1)
      scope
        status(x2) = `needs-input`
  when [x4: request, x5: item]
    in(x5, x1)
    request(x4, batches.park, object: x5)
    complete(e1, subject: x3, object: x4)
  response
    request(e2, batches.abandon, subject: x6, object: x1)
```

## r278
Retires: r238. From: i1270 r278.

```reading
While a task of an item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a layout path and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task, then the batches service shall refuse the request and name the layout path, the Python file and the `Python file adding a layout path` reason.
shall [x10: service the batches service (constant), x11: request "the request the trigger makes" (indexical), x12: reason `Python file adding a layout path` (parameter)]
  while [x1: task, x2: item, x3: kept change, x4: workspace, x5: Python file, x6: layout path, x7: settings file, x8: layout rule]
    of(x1, x2)
    status(x1) = `running`
    of(x4, x1)
    in(x3, x4)
    touch(subject: x3, object: x5)
    add(subject: x5, object: x6)
    in(x8, x7)
    in(x7, x4)
  if [x9: session]
    request(e1, batches.finish, subject: x9, object: x1)
  response
    refuse(e2, subject: x10, object: x11)
    name(e3, subject: x10, object: x6)
    name(e4, subject: x10, object: x5)
    name(e5, subject: x10, object: x12)
```

## r279
Retires: r66. From: i1270 r279.

```reading
While a task of an item is `running` and the item holds a chore and the chore breaks in the workspace of the task, if a session finishes the task, then the batches service shall refuse the request and name the chore and the `chore breaking` reason.
shall [x6: service the batches service (constant), x7: request "the request the trigger makes" (indexical), x8: reason `chore breaking` (parameter)]
  while [x1: task, x2: item, x3: chore, x4: workspace]
    of(x1, x2)
    status(x1) = `running`
    in(x3, x2)
    of(x4, x1)
    break#2(subject: x3, in: x4)
  if [x5: session]
    request(e1, batches.finish, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
    name(e4, subject: x6, object: x8)
```

## r280
Retires: r67. From: i1270 r280.

```reading
While a task of an item is `running` and the item holds a chore and a kept change in the workspace of the task touches a file that is not in the chore, if a session finishes the task, then the batches service shall refuse the request and name the file and the `file outside the chore` reason.
shall [x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical), x10: reason `file outside the chore` (parameter)]
  while [x1: task, x2: item, x3: chore, x4: kept change, x5: workspace, x6: file]
    of(x1, x2)
    status(x1) = `running`
    in(x3, x2)
    of(x5, x1)
    in(x4, x5)
    not
      in(x6, x3)
    touch(subject: x4, object: x6)
  if [x7: session]
    request(e1, batches.finish, subject: x7, object: x1)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x6)
    name(e4, subject: x8, object: x10)
```

## r284
Retires: r266. From: i1288 r284.

```reading
When the batches service completes the request to submit a batch and returns a proposed change, the driver shall brief the batch.
shall [x1: service the batches service (constant), x5: agent the driver (constant)]
  when [x2: request, x3: batch, x4: proposed change]
    request(x2, batches.submit, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response
    request(e2, batches.brief, subject: x5, object: x3)
```

## r285
From: i1288 r285.

```reading
When the batches service completes the request to brief a batch and returns a review brief, the driver shall review the proposed change of the batch.
shall [x1: service the batches service (constant), x5: agent the driver (constant)]
  when [x2: request, x3: batch, x4: review brief]
    request(x2, batches.brief, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x4)
  response [x6: proposed change]
    of(x6, x3)
    request(e2, reviews.review, subject: x5, object: x6)
```

## r287
Retires: r282. From: i1316 r287.

```reading
While a batch has a proposed change and no review finding on the proposed change whose triage is `fix now` is `open`, when the reviews service completes the request to conclude a review of the batch, the batches service shall complete the request to run the batch.
shall [x4: service the reviews service (constant), x7: service the batches service (constant)]
  while [x1: batch, x2: proposed change]
    of(x2, x1)
    not [x3: review finding]
      on(x3, x2)
      triage(x3) = `fix now`
      status(x3) = `open`
  when [x5: request, x6: review]
    of(x6, x1)
    request(x5, reviews.conclude, object: x6)
    complete(e1, subject: x4, object: x5)
  response [x8: request]
    request(x8, batches.run, object: x1)
    complete(e2, subject: x7, object: x8)
```

## r288
From: i1316 r288.

```reading
When the implementers service completes the request to correct a review finding, the batches service shall set the status of the review finding to `corrected`.
shall [x1: service the implementers service (constant), x4: service the batches service (constant)]
  when [x2: request, x3: review finding]
    request(x2, implementers.correct, object: x3)
    complete(e1, subject: x1, object: x2)
  response
    initiates(e2, subject: x4, status(x3) = `corrected`)
```

## r290
From: i1330 r290.

```reading
While a task of an item has at least three refused finishes and a refused finish of the task has a reason, if the batches service refuses the request to finish the task, then the driver shall park the item and name the reason.
shall [x6: service the batches service (constant), x8: agent the driver (constant)]
  while [x1: task, x2: item, x4: refused finish, x5: reason]
    of(x1, x2)
    count at least 3 [x3: refused finish]
      scope
        of(x3, x1)
    of(x4, x1)
    of(x5, x4)
  if [x7: request]
    request(x7, batches.finish, object: x1)
    refuse(e1, subject: x6, object: x7)
  response
    request(e2, batches.park, subject: x8, object: x2)
    name(e3, subject: x8, object: x5)
```

## r291
From: i1340 r291.

```reading
If the batches service refuses the request to finish a task, then the batches service shall keep a refused finish of the task that has a reason.
shall [x1: service the batches service (constant)]
  if [x2: request, x3: task]
    request(x2, batches.finish, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x4: refused finish, x5: reason]
    of(x4, x3)
    of(x5, x4)
    keep(e2, subject: x1, object: x4)
```

## r292
From: i1340 r292.

```reading
While a task has a refused finish, when the batches service completes the request to finish the task, the batches service shall keep no refused finish of the task.
shall [x3: service the batches service (constant)]
  while [x1: task, x2: refused finish]
    of(x2, x1)
  when [x4: request]
    request(x4, batches.finish, object: x1)
    complete(e1, subject: x3, object: x4)
  response
    not [x5: refused finish]
      of(x5, x1)
      keep(e2, subject: x3, object: x5)
```

## r296
From: b1185 r296.

```reading
While a task of an item is `running` and the item holds a chore and a kept change in the workspace of the task touches the changelog entry of the task and the chore does not break in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x8: service the batches service (constant)]
  while [x1: task, x2: item, x3: chore, x4: kept change, x5: workspace, x6: changelog entry]
    of(x1, x2)
    status(x1) = `running`
    in(x3, x2)
    of(x5, x1)
    in(x4, x5)
    of(x6, x1)
    touch(subject: x4, object: x6)
    not
      break#2(subject: x3, in: x5)
  when [x7: session]
    request(e1, batches.finish, subject: x7, object: x1)
  response
    initiates(e2, subject: x8, status(x1) = `done`)
```

## r298
From: i1335 r298.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.
shall [x7: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: scenario, x5: workspace]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x1)
    of(x5, x3)
    succeed(subject: x4, in: x5)
  when [x6: session]
    request(e1, batches.finish, subject: x6, object: x3)
    param(e1, batch, x2)
  response
    initiates(e2, subject: x7, status(x3) = `done`)
```

## r299
From: i1335 r299.

```reading
While an item in a batch is `in-batch`, when a session parks the item with the batch and a question, the batches service shall suspend the item with the question.
shall [x5: service the batches service (constant)]
  while [x1: item, x2: batch]
    in(x1, x2)
    status(x1) = `in-batch`
  when [x3: session, x4: question]
    request(e1, batches.park, subject: x3, object: x1)
    param(e1, batch, x2)
    param(e1, question, x4)
  response
    request(e2, backlog.suspend, subject: x5, object: x1)
    param(e2, question, x4)
```

## r300
From: i1343 r300.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file exceeds the `300` size limit and the workspace of the task holds a settings file that holds a size rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the Python file and the `Python file exceeding the size limit` reason.
shall [x7: size limit `300` (parameter), x11: service the batches service (constant), x12: request "the request the trigger makes" (indexical), x13: reason `Python file exceeding the size limit` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: workspace, x6: Python file, x8: settings file, x9: size rule]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x5, x3)
    in(x4, x5)
    touch(subject: x4, object: x6)
    exceed(subject: x6, object: x7)
    in(x9, x8)
    in(x8, x5)
  if [x10: session]
    request(e1, batches.finish, subject: x10, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x11, object: x12)
    name(e3, subject: x11, object: x6)
    name(e4, subject: x11, object: x13)
```

## r301
From: i1333 r301.

```reading
When the person monitors a batch, the batches service shall return the batch that conforms to the read object form.
shall [x1: agent the person (constant), x3: service the batches service (constant), x4: artifact the read object form (constant)]
  when [x2: batch]
    request(e1, batches.monitor, subject: x1, object: x2)
  response
    conforms(x2, x4)
    return(e2, subject: x3, object: x2)
```

## r302
From: i1333 r302.

```reading
While a batch has a task, when the person monitors the batch, the batches service shall return the task that conforms to the read object form.
shall [x3: agent the person (constant), x4: service the batches service (constant), x5: artifact the read object form (constant)]
  while [x1: batch, x2: task]
    of(x2, x1)
  when
    request(e1, batches.monitor, subject: x3, object: x1)
  response
    conforms(x2, x5)
    return(e2, subject: x4, object: x2)
```

## r303
From: i1333 r303.

```reading
While a batch holds an item, when the person monitors the batch, the batches service shall return the item that conforms to the read object form.
shall [x3: agent the person (constant), x4: service the batches service (constant), x5: artifact the read object form (constant)]
  while [x1: batch, x2: item]
    in(x2, x1)
  when
    request(e1, batches.monitor, subject: x3, object: x1)
  response
    conforms(x2, x5)
    return(e2, subject: x4, object: x2)
```

## r304
From: i1333 r304.

```reading
While a task of a batch has a workspace, when the person monitors the batch, the batches service shall return the workspace that conforms to the read object form.
shall [x4: agent the person (constant), x5: service the batches service (constant), x6: artifact the read object form (constant)]
  while [x1: task, x2: batch, x3: workspace]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, batches.monitor, subject: x4, object: x2)
  response
    conforms(x3, x6)
    return(e2, subject: x5, object: x3)
```

## r305
From: i1333 r305.

```reading
While a workspace of a batch holds a kept change, when the person monitors the batch, the batches service shall return the kept change that conforms to the read object form.
shall [x4: agent the person (constant), x5: service the batches service (constant), x6: artifact the read object form (constant)]
  while [x1: workspace, x2: batch, x3: kept change]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, batches.monitor, subject: x4, object: x2)
  response
    conforms(x3, x6)
    return(e2, subject: x5, object: x3)
```

## r306
From: i1333 r306.

```reading
While a batch has a proposed change, when the person monitors the batch, the batches service shall return the proposed change that conforms to the read object form.
shall [x3: agent the person (constant), x4: service the batches service (constant), x5: artifact the read object form (constant)]
  while [x1: batch, x2: proposed change]
    of(x2, x1)
  when
    request(e1, batches.monitor, subject: x3, object: x1)
  response
    conforms(x2, x5)
    return(e2, subject: x4, object: x2)
```

## r307
From: i1333 r307.

```reading
While a review of a batch holds a review finding, when the person monitors the batch, the batches service shall return the review finding that conforms to the read object form.
shall [x4: agent the person (constant), x5: service the batches service (constant), x6: artifact the read object form (constant)]
  while [x1: review, x2: batch, x3: review finding]
    of(x1, x2)
    in(x3, x1)
  when
    request(e1, batches.monitor, subject: x4, object: x2)
  response
    conforms(x3, x6)
    return(e2, subject: x5, object: x3)
```

## r308
From: i1333 r308.

```reading
While a task of a batch has a refused finish, when the person monitors the batch, the batches service shall return the refused finish that conforms to the read object form.
shall [x4: agent the person (constant), x5: service the batches service (constant), x6: artifact the read object form (constant)]
  while [x1: task, x2: batch, x3: refused finish]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, batches.monitor, subject: x4, object: x2)
  response
    conforms(x3, x6)
    return(e2, subject: x5, object: x3)
```

## r309
From: i1333 r309.

```reading
While a task of a batch has a refused finish and the refused finish has a reason, when the person monitors the batch, the batches service shall return the reason that conforms to the read object form.
shall [x5: agent the person (constant), x6: service the batches service (constant), x7: artifact the read object form (constant)]
  while [x1: task, x2: batch, x3: refused finish, x4: reason]
    of(x1, x2)
    of(x3, x1)
    of(x4, x3)
  when
    request(e1, batches.monitor, subject: x5, object: x2)
  response
    conforms(x4, x7)
    return(e2, subject: x6, object: x4)
```

## r312
Retires: r286. From: i1342 r312.

```reading
While a review finding on the proposed change of a batch is `open` and the triage of the review finding is `fix now`, when the reviews service completes the request to conclude a review of the batch, the driver shall correct every review finding on the proposed change of the batch whose triage is `fix now` and whose status is `open`.
shall [x4: service the reviews service (constant), x7: agent the driver (constant)]
  while [x1: review finding, x2: batch, x3: proposed change]
    of(x3, x2)
    on(x1, x3)
    status(x1) = `open`
    triage(x1) = `fix now`
  when [x5: request, x6: review]
    of(x6, x2)
    request(x5, reviews.conclude, object: x6)
    complete(e1, subject: x4, object: x5)
  response
    every [x8: review finding]
      on(x8, x3)
      triage(x8) = `fix now`
      status(x8) = `open`
      scope
        request(e2, implementers.correct, subject: x7, object: x8)
```

## r313
From: i1376 r313.

```reading
While a session works in a project folder and a kept change in a workspace of a batch touches a file and the kept change conflicts with another kept change that touches the file, when the session monitors the batch, the batches service shall return the kept change that conforms to the read object form.
shall [x8: service the batches service (constant), x9: artifact the read object form (constant)]
  while [x1: session, x2: project folder, x3: kept change, x4: workspace, x5: batch, x6: file, x7: kept change]
    work(subject: x1, in: x2)
    of(x4, x5)
    in(x3, x4)
    touch(subject: x3, object: x6)
    distinct(x7, x3)
    touch(subject: x7, object: x6)
    conflict(subject: x3, with: x7)
  when
    request(e1, batches.monitor, subject: x1, object: x5)
  response
    conforms(x7, x9)
    return(e2, subject: x8, object: x7)
```

## r314
From: i1376 r314.

```reading
While a session works in a project folder and a task of a batch has a workspace, when the session monitors the batch, the batches service shall return the workspace that holds the project folder.
shall [x6: service the batches service (constant)]
  while [x1: session, x2: project folder, x3: task, x4: batch, x5: workspace]
    work(subject: x1, in: x2)
    of(x3, x4)
    of(x5, x3)
  when
    request(e1, batches.monitor, subject: x1, object: x4)
  response
    in(x2, x5)
    return(e2, subject: x6, object: x5)
```

## r315
From: i1378 r315.

```reading
While a batch is `building` and a task of the batch has a test run that has no duration and another task of an item in the batch is `running` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x10: service the batches service (constant)]
  while [x1: batch, x2: task, x3: test run, x5: task, x6: item, x7: scenario, x8: workspace]
    status(x1) = `building`
    of(x2, x1)
    not [x4: duration]
      of(x4, x3)
    of(x3, x2)
    distinct(x5, x2)
    in(x6, x1)
    of(x5, x6)
    status(x5) = `running`
    of(x7, x6)
    of(x8, x5)
    succeed(subject: x7, in: x8)
  when [x9: session]
    request(e1, batches.finish, subject: x9, object: x5)
  response
    initiates(e2, subject: x10, status(x5) = `done`)
```

## r316
From: i1379 r316.

```reading
While a review of a batch confirms a review finding, when the reviews service completes the request to conclude the review, the batches service shall set the status of the review finding to `fixed`.
shall [x4: service the reviews service (constant), x6: service the batches service (constant)]
  while [x1: review, x2: batch, x3: review finding]
    of(x1, x2)
    confirm(subject: x1, object: x3)
  when [x5: request]
    request(x5, reviews.conclude, object: x1)
    complete(e1, subject: x4, object: x5)
  response
    initiates(e2, subject: x6, status(x3) = `fixed`)
```

## r317
From: i1379 r317.

```reading
While a review of a batch confirms a review finding, when the person monitors the batch, the batches service shall return the review finding whose status is `fixed`.
shall [x4: agent the person (constant), x5: service the batches service (constant)]
  while [x1: review, x2: batch, x3: review finding]
    of(x1, x2)
    confirm(subject: x1, object: x3)
  when
    request(e1, batches.monitor, subject: x4, object: x2)
  response
    status(x3) = `fixed`
    return(e2, subject: x5, object: x3)
```

## r318
From: i1380 r318.

```reading
While a node run for a graph node has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition holds no precondition and the graph transition reaches another graph node for an operation and the operation takes a referent, when the driver routes the node run with a batch, the batches service shall return a next request for the operation that holds the referent.
shall [x9: agent the driver (constant), x11: service the batches service (constant)]
  while [x1: node run, x2: graph node, x3: operation outcome, x4: graph transition, x6: graph node, x7: operation, x8: referent]
    for(x1, x2)
    of(x3, x1)
    leave(subject: x4, object: x2)
    in(x3, x4)
    not [x5: precondition]
      in(x5, x4)
    distinct(x6, x2)
    for(x6, x7)
    reach#2(subject: x4, object: x6)
    take#2(subject: x7, object: x8)
  when [x10: batch]
    request(e1, batches.route, subject: x9, object: x1)
    param(e1, batch, x10)
  response [x12: next request]
    for(x12, x7)
    in(x8, x12)
    return(e2, subject: x11, object: x12)
```

## r325
Retires: r274. From: i1368 r325.

```reading
While a batch is `building`, when the person runs the batch, the driver shall resume the batch.
shall [x2: agent the person (constant), x3: agent the driver (constant)]
  while [x1: batch]
    status(x1) = `building`
  when
    request(e1, batches.run, subject: x2, object: x1)
  response
    request(e2, batches.resume, subject: x3, object: x1)
```

## r326
From: i1368 r326.

```reading
While a batch is `in-review`, when the person runs the batch, the driver shall brief the batch.
shall [x2: agent the person (constant), x3: agent the driver (constant)]
  while [x1: batch]
    status(x1) = `in-review`
  when
    request(e1, batches.run, subject: x2, object: x1)
  response
    request(e2, batches.brief, subject: x3, object: x1)
```

## r333
From: i1381 r333.

```reading
While a node run for a graph node has an operation outcome and a graph transition that leaves the graph node holds the operation outcome and the graph transition holds no precondition and the graph transition reaches an exit node, when the driver routes the node run with a batch, the batches service shall return the exit node.
shall [x7: agent the driver (constant), x9: service the batches service (constant)]
  while [x1: node run, x2: graph node, x3: operation outcome, x4: graph transition, x6: exit node]
    for(x1, x2)
    of(x3, x1)
    leave(subject: x4, object: x2)
    in(x3, x4)
    not [x5: precondition]
      in(x5, x4)
    reach#2(subject: x4, object: x6)
  when [x8: batch]
    request(e1, batches.route, subject: x7, object: x1)
    param(e1, batch, x8)
  response
    return(e2, subject: x9, object: x6)
```

## r335
From: i1371 r335.

```reading
While a batch is `building` and an item in the batch is `in-batch` and a task of the item is `done` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.
shall [x7: service the batches service (constant)]
  while [x1: batch, x2: item, x3: task, x4: scenario, x5: workspace]
    status(x1) = `building`
    in(x2, x1)
    status(x2) = `in-batch`
    of(x3, x2)
    status(x3) = `done`
    of(x4, x2)
    of(x5, x3)
    succeed(subject: x4, in: x5)
  when [x6: session]
    request(e1, batches.finish, subject: x6, object: x3)
    param(e1, batch, x1)
  response
    initiates(e2, subject: x7, status(x3) = `done`)
```

## r336
From: i1371 r336.

```reading
While a batch is `building` and an item in the batch is `in-batch` and a task of the item is `done` and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request and name the scenario.
shall [x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: batch, x2: item, x3: task, x4: scenario, x5: workspace]
    status(x1) = `building`
    in(x2, x1)
    status(x2) = `in-batch`
    of(x3, x2)
    status(x3) = `done`
    of(x4, x2)
    of(x5, x3)
    break#2(subject: x4, in: x5)
  if [x6: session]
    request(e1, batches.finish, subject: x6, object: x3)
    param(e1, batch, x1)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
```

## r337
Retires: r276. From: i1369 r337.

```reading
When the batches service completes the request to abandon a batch, the batches service shall refuse the request to run the batch and name the `batch abandoned` reason.
shall [x1: service the batches service (constant), x5: reason `batch abandoned` (parameter)]
  when [x2: request, x3: batch]
    request(x2, batches.abandon, object: x3)
    complete(e1, subject: x1, object: x2)
  response [x4: request]
    request(x4, batches.run, object: x3)
    refuse(e2, subject: x1, object: x4)
    name(e3, subject: x1, object: x5)
```

## r338
Retires: r319. From: i1369 r338.

```reading
While a node run for a graph node has an operation outcome and no graph transition that leaves the graph node holds the operation outcome, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome, the replied reason of the node run and the `graph node outcome no graph transition takes` reason.
shall [x5: agent the driver (constant), x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical), x10: reason `graph node outcome no graph transition takes` (parameter)]
  while [x1: node run, x2: graph node, x3: operation outcome]
    for(x1, x2)
    of(x3, x1)
    not [x4: graph transition]
      leave(subject: x4, object: x2)
      in(x3, x4)
  if [x6: batch]
    request(e1, batches.route, subject: x5, object: x1)
    param(e1, batch, x6)
  response [x9: replied reason]
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x2)
    name(e4, subject: x7, object: x3)
    of(x9, x1)
    name(e5, subject: x7, object: x9)
    name(e6, subject: x7, object: x10)
```

## r339
From: i1361 r339.

```reading
While a batch has at least three refused submits and a refused submit of the batch has a reason and an item in the batch has a task and a kept change of the task cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall park the item and name the reason.
shall [x9: service the batches service (constant), x11: agent the driver (constant)]
  while [x1: batch, x3: refused submit, x4: reason, x5: item, x6: task, x7: kept change]
    count at least 3 [x2: refused submit]
      scope
        of(x2, x1)
    of(x3, x1)
    of(x4, x3)
    in(x5, x1)
    of(x6, x5)
    of(x7, x6)
    not [x8: item]
      in(x8, x1)
      cite(subject: x7, object: x8)
  if [x10: request]
    request(x10, batches.submit, object: x1)
    refuse(e1, subject: x9, object: x10)
    reason(x10, "kept change citing no item")
  response
    request(e2, batches.park, subject: x11, object: x5)
    name(e3, subject: x11, object: x4)
```

## r341
Retires: r311. From: i1361 r341.

```reading
While a batch has at most two refused submits and a kept change that cites an item in the batch touches a file and the kept change conflicts with a kept change in a workspace of the batch, if the batches service refuses the request to submit the batch with the `conflicting kept change` reason, then the driver shall repair every task of the item with the file and the branch of the workspace.
shall [x8: service the batches service (constant), x10: agent the driver (constant)]
  while [x1: batch, x3: kept change, x4: item, x5: file, x6: kept change, x7: workspace]
    count at most 2 [x2: refused submit]
      scope
        of(x2, x1)
    in(x4, x1)
    cite(subject: x3, object: x4)
    touch(subject: x3, object: x5)
    of(x7, x1)
    in(x6, x7)
    conflict(subject: x3, with: x6)
  if [x9: request]
    request(x9, batches.submit, object: x1)
    refuse(e1, subject: x8, object: x9)
    reason(x9, "conflicting kept change")
  response
    every [x11: task]
      of(x11, x4)
      scope [x12: branch]
        of(x12, x7)
        request(e2, implementers.repair, subject: x10, object: x11)
        param(e2, file, x5)
        param(e2, branch, x12)
```

## r342
Retires: r334. From: i1361 r342.

```reading
While a batch has at most two refused submits and a kept change of a task of the batch cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch of the workspace of the task.
shall [x6: service the batches service (constant), x8: agent the driver (constant)]
  while [x1: batch, x3: kept change, x4: task]
    count at most 2 [x2: refused submit]
      scope
        of(x2, x1)
    of(x4, x1)
    of(x3, x4)
    not [x5: item]
      in(x5, x1)
      cite(subject: x3, object: x5)
  if [x7: request]
    request(x7, batches.submit, object: x1)
    refuse(e1, subject: x6, object: x7)
    reason(x7, "kept change citing no item")
  response [x9: workspace, x10: branch]
    of(x9, x4)
    of(x10, x9)
    request(e2, implementers.repair, subject: x8, object: x4)
    param(e2, kept change, x3)
    param(e2, branch, x10)
```

## r343
From: i1361 r343.

```reading
While a batch has at least three refused submits and a refused submit of the batch has a reason and a kept change that cites an item in the batch conflicts with a kept change in a workspace of the batch, if the batches service refuses the request to submit the batch with the `conflicting kept change` reason, then the driver shall park the item and name the reason.
shall [x9: service the batches service (constant), x11: agent the driver (constant)]
  while [x1: batch, x3: refused submit, x4: reason, x5: kept change, x6: item, x7: kept change, x8: workspace]
    count at least 3 [x2: refused submit]
      scope
        of(x2, x1)
    of(x3, x1)
    of(x4, x3)
    in(x6, x1)
    cite(subject: x5, object: x6)
    of(x8, x1)
    in(x7, x8)
    conflict(subject: x5, with: x7)
  if [x10: request]
    request(x10, batches.submit, object: x1)
    refuse(e1, subject: x9, object: x10)
    reason(x10, "conflicting kept change")
  response
    request(e2, batches.park, subject: x11, object: x6)
    name(e3, subject: x11, object: x4)
```

## r344
From: i1367 r344.

```reading
While a scenario of an item in a batch breaks in the workspace of the batch, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall repair every task of the item.
shall [x5: service the batches service (constant), x7: agent the driver (constant)]
  while [x1: scenario, x2: item, x3: batch, x4: workspace]
    in(x2, x3)
    of(x1, x2)
    of(x4, x3)
    break#2(subject: x1, in: x4)
  if [x6: request]
    request(x6, batches.submit, object: x3)
    refuse(e1, subject: x5, object: x6)
    reason(x6, "breaking scenario")
  response
    every [x8: task]
      of(x8, x2)
      scope
        request(e2, implementers.repair, subject: x7, object: x8)
```

## r346
From: i1377 r346.

```reading
While a task of an item in a batch is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds a kept change that the task does not have and the kept change cites no item in the batch, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x9: service the batches service (constant)]
  while [x1: task, x2: item, x3: batch, x4: scenario, x5: workspace, x6: kept change]
    in(x2, x3)
    of(x1, x2)
    status(x1) = `running`
    of(x4, x2)
    of(x5, x1)
    succeed(subject: x4, in: x5)
    not
      of(x6, x1)
    in(x6, x5)
    not [x7: item]
      in(x7, x3)
      cite(subject: x6, object: x7)
  when [x8: session]
    request(e1, batches.finish, subject: x8, object: x1)
  response
    initiates(e2, subject: x9, status(x1) = `done`)
```

## r347
From: i1394 r347.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task cites no item in the batch, if a session finishes the task with the batch, then the batches service shall refuse the request and name the kept change and the `kept change citing no item` reason.
shall [x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical), x9: reason `kept change citing no item` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x3)
    not [x5: item]
      in(x5, x2)
      cite(subject: x4, object: x5)
  if [x6: session]
    request(e1, batches.finish, subject: x6, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    name(e4, subject: x7, object: x9)
```

## r348
From: i1394 r348.

```reading
While a task of an item in a batch has at most two refused finishes and a kept change of the task cites no item in the batch, if the batches service refuses the request to finish the task with the `kept change citing no item` reason, then the driver shall repair the task with the kept change.
shall [x7: service the batches service (constant), x9: agent the driver (constant)]
  while [x1: task, x2: item, x3: batch, x5: kept change]
    in(x2, x3)
    of(x1, x2)
    count at most 2 [x4: refused finish]
      scope
        of(x4, x1)
    of(x5, x1)
    not [x6: item]
      in(x6, x3)
      cite(subject: x5, object: x6)
  if [x8: request]
    request(x8, batches.finish, object: x1)
    refuse(e1, subject: x7, object: x8)
    reason(x8, "kept change citing no item")
  response
    request(e2, implementers.repair, subject: x9, object: x1)
    param(e2, kept change, x5)
```

## r349
From: i1396 r349.

```reading
While a node run for a graph node has a replied reason and the node run has no next request and the node run has no exit node, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome of the node run, the replied reason and the `graph node refused with no next request` reason.
shall [x6: agent the driver (constant), x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical), x11: reason `graph node refused with no next request` (parameter)]
  while [x1: node run, x2: graph node, x3: replied reason]
    for(x1, x2)
    of(x3, x1)
    not [x4: next request]
      of(x4, x1)
    not [x5: exit node]
      of(x5, x1)
  if [x7: batch]
    request(e1, batches.route, subject: x6, object: x1)
    param(e1, batch, x7)
  response [x10: operation outcome]
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x2)
    of(x10, x1)
    name(e4, subject: x8, object: x10)
    name(e5, subject: x8, object: x3)
    name(e6, subject: x8, object: x11)
```

## r351
From: i1397 r351.

```reading
While a batch has at least three refused submits and a refused submit of the batch has a reason and an item in the batch has a task and the workspace of the task holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall park the item and name the reason.
shall [x11: service the batches service (constant), x13: agent the driver (constant)]
  while [x1: batch, x3: refused submit, x4: reason, x5: item, x6: task, x7: workspace, x8: kept change]
    count at least 3 [x2: refused submit]
      scope
        of(x2, x1)
    of(x3, x1)
    of(x4, x3)
    in(x5, x1)
    of(x6, x5)
    of(x7, x6)
    in(x8, x7)
    not [x9: task]
      of(x9, x1)
      of(x8, x9)
    not [x10: item]
      in(x10, x1)
      cite(subject: x8, object: x10)
  if [x12: request]
    request(x12, batches.submit, object: x1)
    refuse(e1, subject: x11, object: x12)
    reason(x12, "kept change citing no item")
  response
    request(e2, batches.park, subject: x13, object: x5)
    name(e3, subject: x13, object: x4)
```

## r354
From: i1399 r354.

```reading
While a batch is `awaiting-merge` and the batch has a proposed change, when the person runs the batch, the batches service shall complete the request to run the batch and name the proposed change.
shall [x3: agent the person (constant), x4: service the batches service (constant)]
  while [x1: batch, x2: proposed change]
    status(x1) = `awaiting-merge`
    of(x2, x1)
  when
    request(e1, batches.run, subject: x3, object: x1)
  response [x5: request]
    request(x5, batches.run, object: x1)
    complete(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
```

## r355
From: i1404 r355.

```reading
While a node run for a graph node has an operation outcome and the node run has a replied reason and no graph transition that leaves the graph node holds the operation outcome, if the driver routes the node run with a batch, then the batches service shall refuse the request and name the graph node, the operation outcome, the replied reason and the `graph node outcome no graph transition takes` reason.
shall [x6: agent the driver (constant), x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical), x10: reason `graph node outcome no graph transition takes` (parameter)]
  while [x1: node run, x2: graph node, x3: operation outcome, x4: replied reason]
    for(x1, x2)
    of(x3, x1)
    of(x4, x1)
    not [x5: graph transition]
      leave(subject: x5, object: x2)
      in(x3, x5)
  if [x7: batch]
    request(e1, batches.route, subject: x6, object: x1)
    param(e1, batch, x7)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x2)
    name(e4, subject: x8, object: x3)
    name(e5, subject: x8, object: x4)
    name(e6, subject: x8, object: x10)
```

## r356
From: i1404 r356.

```reading
If the implementers service fails the request to build a task of a batch, then the batches service shall refuse the request to run the batch and name the task.
shall [x1: service the implementers service (constant), x5: service the batches service (constant)]
  if [x2: request, x3: task, x4: batch]
    of(x3, x4)
    request(x2, implementers.build, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x6: request]
    request(x6, batches.run, object: x4)
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r357
From: i1404 r357.

```reading
If the implementers service fails the request to repair a task of a batch, then the batches service shall refuse the request to run the batch and name the task.
shall [x1: service the implementers service (constant), x5: service the batches service (constant)]
  if [x2: request, x3: task, x4: batch]
    of(x3, x4)
    request(x2, implementers.repair, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x6: request]
    request(x6, batches.run, object: x4)
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x3)
```

## r358
From: i1404 r358.

```reading
If the implementers service fails the request to correct a review finding on the proposed change of a batch, then the batches service shall refuse the request to run the batch and name the review finding.
shall [x1: service the implementers service (constant), x6: service the batches service (constant)]
  if [x2: request, x3: review finding, x4: batch, x5: proposed change]
    of(x5, x4)
    on(x3, x5)
    request(x2, implementers.correct, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x7: request]
    request(x7, batches.run, object: x4)
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
```

## r359
From: i1403 r359.

```reading
While a batch has at most two refused submits and the workspace of a task of the batch has a branch and the workspace of another task of the batch holds a kept change that merges the branch and the workspace of the task holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch.
shall [x12: service the batches service (constant), x14: agent the driver (constant)]
  while [x1: batch, x3: task, x4: workspace, x5: branch, x6: task, x7: workspace, x8: kept change, x9: kept change]
    count at most 2 [x2: refused submit]
      scope
        of(x2, x1)
    of(x3, x1)
    of(x4, x3)
    of(x5, x4)
    distinct(x6, x3)
    of(x6, x1)
    of(x7, x6)
    merge#2(subject: x8, object: x5)
    in(x8, x7)
    in(x9, x7)
    not [x10: task]
      of(x10, x1)
      of(x9, x10)
    not [x11: item]
      in(x11, x1)
      cite(subject: x9, object: x11)
  if [x13: request]
    request(x13, batches.submit, object: x1)
    refuse(e1, subject: x12, object: x13)
    reason(x13, "kept change citing no item")
  response
    request(e2, implementers.repair, subject: x14, object: x6)
    param(e2, kept change, x9)
    param(e2, branch, x5)
```

## r360
Retires: r350. From: i1403 r360.

```reading
While a batch has at most two refused submits and the workspace of a task of the batch holds a kept change and no task of the batch has the kept change and the kept change cites no item in the batch and no kept change in the workspace of the task merges the branch of the workspace of a task of the batch, if the batches service refuses the request to submit the batch with the `kept change citing no item` reason, then the driver shall repair the task with the kept change and the branch of the workspace of the task.
shall [x12: service the batches service (constant), x14: agent the driver (constant)]
  while [x1: batch, x3: task, x4: workspace, x5: kept change]
    count at most 2 [x2: refused submit]
      scope
        of(x2, x1)
    of(x3, x1)
    of(x4, x3)
    in(x5, x4)
    not [x6: task]
      of(x6, x1)
      of(x5, x6)
    not [x7: item]
      in(x7, x1)
      cite(subject: x5, object: x7)
    not [x8: kept change, x9: task, x10: workspace, x11: branch]
      in(x8, x4)
      of(x9, x1)
      of(x10, x9)
      of(x11, x10)
      merge#2(subject: x8, object: x11)
  if [x13: request]
    request(x13, batches.submit, object: x1)
    refuse(e1, subject: x12, object: x13)
    reason(x13, "kept change citing no item")
  response [x15: branch]
    of(x15, x4)
    request(e2, implementers.repair, subject: x14, object: x3)
    param(e2, kept change, x5)
    param(e2, branch, x15)
```

## r361
Retires: r353. From: i1407 r361.

```reading
While a task of an item in a batch has at most two refused finishes and a scenario of the item breaks in the workspace of the task, if the batches service refuses the request to finish the task with the `breaking scenario` reason, then the driver shall repair the task with the scenario and the failure of the scenario and the refused finishes of the task and the batch brief of the batch.
shall [x7: service the batches service (constant), x9: agent the driver (constant)]
  while [x1: task, x2: item, x3: batch, x5: scenario, x6: workspace]
    in(x2, x3)
    of(x1, x2)
    count at most 2 [x4: refused finish]
      scope
        of(x4, x1)
    of(x5, x2)
    of(x6, x1)
    break#2(subject: x5, in: x6)
  if [x8: request]
    request(x8, batches.finish, object: x1)
    refuse(e1, subject: x7, object: x8)
    reason(x8, "breaking scenario")
  response [x10: failure, x11: refused finish, x12: batch brief]
    of(x10, x5)
    of(x11, x1)
    of(x12, x3)
    request(e2, implementers.repair, subject: x9, object: x1)
    param(e2, scenario, x5)
    param(e2, failure, x10)
    param(e2, refused finish, x11)
    param(e2, batch brief, x12)
```

## r362
Retires: r320. From: i1407 r362.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `chore breaking` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "chore breaking")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r363
Retires: r321. From: i1407 r363.

```reading
While a task of an item in a batch has at most two refused finishes and the item holds a chore and a kept change in the workspace of the task touches a file that is not in the chore, if the batches service refuses the request to finish the task with the `file outside the chore` reason, then the driver shall repair the task with the file and the refused finishes of the task and the batch brief of the batch.
shall [x9: service the batches service (constant), x11: agent the driver (constant)]
  while [x1: task, x2: item, x3: batch, x5: chore, x6: kept change, x7: workspace, x8: file]
    in(x2, x3)
    of(x1, x2)
    count at most 2 [x4: refused finish]
      scope
        of(x4, x1)
    in(x5, x2)
    of(x7, x1)
    in(x6, x7)
    not
      in(x8, x5)
    touch(subject: x6, object: x8)
  if [x10: request]
    request(x10, batches.finish, object: x1)
    refuse(e1, subject: x9, object: x10)
    reason(x10, "file outside the chore")
  response [x12: refused finish, x13: batch brief]
    of(x12, x1)
    of(x13, x3)
    request(e2, implementers.repair, subject: x11, object: x1)
    param(e2, file, x8)
    param(e2, refused finish, x12)
    param(e2, batch brief, x13)
```

## r364
Retires: r322. From: i1407 r364.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `kept change touching a feature` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "kept change touching a feature")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r365
Retires: r323. From: i1407 r365.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file adding a layout path` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "Python file adding a layout path")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r366
Retires: r324. From: i1407 r366.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file exceeding the size limit` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "Python file exceeding the size limit")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r367
Retires: r352. From: i1407 r367.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request and name the scenario, the failure of the scenario and the `breaking scenario` reason.
shall [x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical), x10: reason `breaking scenario` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: scenario, x5: workspace]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x1)
    of(x5, x3)
    break#2(subject: x4, in: x5)
  if [x6: session]
    request(e1, batches.finish, subject: x6, object: x3)
    param(e1, batch, x2)
  response [x9: failure]
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    of(x9, x4)
    name(e4, subject: x7, object: x9)
    name(e5, subject: x7, object: x10)
```

## r370
From: i1420 r370.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the item holds no requirement and the item holds no chore, when the batches service completes the request to resume the batch, the driver shall finish the task with the batch.
shall [x6: service the batches service (constant), x8: agent the driver (constant)]
  while [x1: batch, x2: task, x3: item]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    not [x4: requirement]
      in(x4, x3)
    not [x5: chore]
      in(x5, x3)
  when [x7: request]
    request(x7, batches.resume, object: x1)
    complete(e1, subject: x6, object: x7)
  response
    request(e2, batches.finish, subject: x8, object: x2)
    param(e2, batch, x1)
```

## r373
Retires: r345. From: i1417 r373.

```reading
While a batch has at least two refused submits and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the batches service shall refuse the request to run the batch and name the scenario.
shall [x7: service the batches service (constant)]
  while [x1: batch, x3: scenario, x4: workspace]
    count at least 2 [x2: refused submit]
      scope
        of(x2, x1)
    of(x4, x1)
    break#2(subject: x3, in: x4)
    not [x5: scenario, x6: item]
      in(x6, x1)
      of(x5, x6)
      break#2(subject: x5, in: x4)
  if [x8: request]
    request(x8, batches.submit, object: x1)
    refuse(e1, subject: x7, object: x8)
    reason(x8, "breaking scenario")
  response [x9: request]
    request(x9, batches.run, object: x1)
    refuse(e2, subject: x7, object: x9)
    name(e3, subject: x7, object: x3)
```

## r378
From: i1427 r378.

```reading
While a task of an item in a batch is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds a kept change that the task does not have and the kept change touches a feature, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x9: service the batches service (constant)]
  while [x1: task, x2: item, x3: batch, x4: scenario, x5: workspace, x6: kept change, x7: feature]
    in(x2, x3)
    of(x1, x2)
    status(x1) = `running`
    of(x4, x2)
    of(x5, x1)
    succeed(subject: x4, in: x5)
    not
      of(x6, x1)
    in(x6, x5)
    touch(subject: x6, object: x7)
  when [x8: session]
    request(e1, batches.finish, subject: x8, object: x1)
  response
    initiates(e2, subject: x9, status(x1) = `done`)
```

## r379
Retires: r277. From: i1427 r379.

```reading
While a task of an item is `running` and a kept change of the task touches a feature, if a session finishes the task, then the batches service shall refuse the request and name the kept change and the `kept change touching a feature` reason.
shall [x6: service the batches service (constant), x7: request "the request the trigger makes" (indexical), x8: reason `kept change touching a feature` (parameter)]
  while [x1: task, x2: item, x3: kept change, x4: feature]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x1)
    touch(subject: x3, object: x4)
  if [x5: session]
    request(e1, batches.finish, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
    name(e4, subject: x6, object: x8)
```

## r381
From: i1428 r381.

```reading
If the reviews service refuses the request to conclude a review of a batch, then the batches service shall keep a refused conclude of the batch that has a reason.
shall [x1: service the reviews service (constant), x5: service the batches service (constant)]
  if [x2: request, x3: review, x4: batch]
    of(x3, x4)
    request(x2, reviews.conclude, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x6: refused conclude, x7: reason]
    of(x6, x4)
    of(x7, x6)
    keep(e2, subject: x5, object: x6)
```

## r382
From: i1428 r382.

```reading
While a batch has a refused conclude, when the reviews service completes the request to conclude a review of the batch, the batches service shall keep no refused conclude of the batch.
shall [x3: service the reviews service (constant), x6: service the batches service (constant)]
  while [x1: batch, x2: refused conclude]
    of(x2, x1)
  when [x4: request, x5: review]
    of(x5, x1)
    request(x4, reviews.conclude, object: x5)
    complete(e1, subject: x3, object: x4)
  response
    not [x7: refused conclude]
      of(x7, x1)
      keep(e2, subject: x6, object: x7)
```

## r391
From: i1456 r391.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the item holds a chore, when a session resumes the batch, the batches service shall return a chore check that holds the workspace of the task.
shall [x6: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: chore]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    in(x4, x3)
  when [x5: session]
    request(e1, batches.resume, subject: x5, object: x1)
  response [x7: chore check, x8: workspace]
    of(x8, x2)
    in(x8, x7)
    return(e2, subject: x6, object: x7)
```

## r393
Retires: r68. From: i1456 r393.

```reading
While an item is `ready` and the item holds a chore and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds the chore and keep a chore check in the batch brief that holds the workspace of a task of the batch.
shall [x3: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: item, x2: chore]
    status(x1) = `ready`
    in(x2, x1)
    meet(subject: x1, object: x3)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response [x7: batch brief, x8: chore check, x9: task, x10: workspace]
    in(x2, x7)
    keep(e2, subject: x6, object: x7)
    in(x8, x7)
    of(x9, x5)
    of(x10, x9)
    in(x10, x8)
    keep(e3, subject: x6, object: x8)
```

## r396
From: i1484 r396.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds an amendment that cites the item and the workspace of the task holds exactly one kept change that cites the item and the item holds a requirement or the item holds a chore, if the batches service completes the request to resume the batch, then the driver shall build the task with the batch brief of the batch.
shall [x9: service the batches service (constant), x11: agent the driver (constant)]
  while [x1: batch, x2: task, x3: item, x4: workspace, x5: amendment]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    of(x4, x2)
    cite(subject: x5, object: x3)
    in(x5, x4)
    count exactly 1 [x6: kept change]
      cite(subject: x6, object: x3)
      scope
        in(x6, x4)
    or
      case [x7: requirement]
        in(x7, x3)
      case [x8: chore]
        in(x8, x3)
  if [x10: request]
    request(x10, batches.resume, object: x1)
    complete(e1, subject: x9, object: x10)
  response [x12: batch brief]
    of(x12, x1)
    request(e2, implementers.build, subject: x11, object: x2)
    param(e2, batch brief, x12)
```

## r397
From: i1484 r397.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds a kept change that cites the item and the item holds a requirement or the item holds a chore, when the batches service completes the request to resume the batch, the driver shall finish the task with the batch.
shall [x8: service the batches service (constant), x10: agent the driver (constant)]
  while [x1: batch, x2: task, x3: item, x4: workspace, x5: kept change]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    of(x4, x2)
    cite(subject: x5, object: x3)
    in(x5, x4)
    or
      case [x6: requirement]
        in(x6, x3)
      case [x7: chore]
        in(x7, x3)
  when [x9: request]
    request(x9, batches.resume, object: x1)
    complete(e1, subject: x8, object: x9)
  response
    request(e2, batches.finish, subject: x10, object: x2)
    param(e2, batch, x1)
```

## r398
Retires: r369. From: i1484 r398.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds no kept change that cites the item and the item holds a requirement or the item holds a chore, when the batches service completes the request to resume the batch, the driver shall build the task with the batch brief of the batch.
shall [x8: service the batches service (constant), x10: agent the driver (constant)]
  while [x1: batch, x2: task, x3: item, x4: workspace]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    of(x4, x2)
    not [x5: kept change]
      cite(subject: x5, object: x3)
      in(x5, x4)
    or
      case [x6: requirement]
        in(x6, x3)
      case [x7: chore]
        in(x7, x3)
  when [x9: request]
    request(x9, batches.resume, object: x1)
    complete(e1, subject: x8, object: x9)
  response [x11: batch brief]
    of(x11, x1)
    request(e2, implementers.build, subject: x10, object: x2)
    param(e2, batch brief, x11)
```

## r399
From: i1486 r399.

```reading
When the driver resumes a batch, the batches service shall keep no correction for a review finding on the proposed change of the batch.
shall [x1: agent the driver (constant), x3: service the batches service (constant)]
  when [x2: batch]
    request(e1, batches.resume, subject: x1, object: x2)
  response
    not [x4: correction, x5: review finding, x6: proposed change]
      of(x6, x2)
      on(x5, x6)
      for(x4, x5)
      keep(e2, subject: x3, object: x4)
```

## r400
Retires: r327. From: i1486 r400.

```reading
While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to finish a task of the batch, the driver shall submit the batch.
shall [x12: service the batches service (constant), x15: agent the driver (constant)]
  while [x1: batch, x2: item]
    status(x1) = `building`
    in(x2, x1)
    not
      status(x2) = `needs-input`
    not [x3: task, x4: item]
      in(x4, x1)
      status(x4) = `in-batch`
      of(x3, x4)
      status(x3) = `pending`
    not [x5: task, x6: item]
      in(x6, x1)
      status(x6) = `in-batch`
      of(x5, x6)
      status(x5) = `running`
    not [x7: task, x8: item]
      in(x8, x1)
      status(x8) = `in-batch`
      of(x7, x8)
      status(x7) = `failed`
    not [x9: review, x10: review finding, x11: item]
      of(x9, x1)
      triage(x10) = `fix now`
      status(x10) = `open`
      status(x11) = `in-batch`
      cite#2(subject: x10, object: x11)
      in(x10, x9)
  when [x13: request, x14: task]
    of(x14, x1)
    request(x13, batches.finish, object: x14)
    complete(e1, subject: x12, object: x13)
  response
    request(e2, batches.submit, subject: x15, object: x1)
```

## r401
Retires: r328. From: i1486 r401.

```reading
While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to park an item in the batch, the driver shall submit the batch.
shall [x12: service the batches service (constant), x15: agent the driver (constant)]
  while [x1: batch, x2: item]
    status(x1) = `building`
    in(x2, x1)
    not
      status(x2) = `needs-input`
    not [x3: task, x4: item]
      in(x4, x1)
      status(x4) = `in-batch`
      of(x3, x4)
      status(x3) = `pending`
    not [x5: task, x6: item]
      in(x6, x1)
      status(x6) = `in-batch`
      of(x5, x6)
      status(x5) = `running`
    not [x7: task, x8: item]
      in(x8, x1)
      status(x8) = `in-batch`
      of(x7, x8)
      status(x7) = `failed`
    not [x9: review, x10: review finding, x11: item]
      of(x9, x1)
      triage(x10) = `fix now`
      status(x10) = `open`
      status(x11) = `in-batch`
      cite#2(subject: x10, object: x11)
      in(x10, x9)
  when [x13: request, x14: item]
    in(x14, x1)
    request(x13, batches.park, object: x14)
    complete(e1, subject: x12, object: x13)
  response
    request(e2, batches.submit, subject: x15, object: x1)
```

## r402
From: i1486 r402.

```reading
While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input` and no correction for the review finding exists, when the batches service completes the request to finish a task of the batch, the driver shall correct the review finding.
shall [x12: service the batches service (constant), x15: agent the driver (constant)]
  while [x1: batch, x8: review, x9: review finding, x10: item]
    status(x1) = `building`
    not [x2: task, x3: item]
      in(x3, x1)
      status(x3) = `in-batch`
      of(x2, x3)
      status(x2) = `pending`
    not [x4: task, x5: item]
      in(x5, x1)
      status(x5) = `in-batch`
      of(x4, x5)
      status(x4) = `running`
    not [x6: task, x7: item]
      in(x7, x1)
      status(x7) = `in-batch`
      of(x6, x7)
      status(x6) = `failed`
    of(x8, x1)
    in(x9, x8)
    status(x9) = `open`
    triage(x9) = `fix now`
    in(x10, x1)
    cite#2(subject: x9, object: x10)
    not
      status(x10) = `needs-input`
    not [x11: correction]
      for(x11, x9)
      exists(x11)
  when [x13: request, x14: task]
    of(x14, x1)
    request(x13, batches.finish, object: x14)
    complete(e1, subject: x12, object: x13)
  response
    request(e2, implementers.correct, subject: x15, object: x9)
```

## r403
From: i1486 r403.

```reading
While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input` and no correction for the review finding exists, when the batches service completes the request to park an item in the batch, the driver shall correct the review finding.
shall [x12: service the batches service (constant), x15: agent the driver (constant)]
  while [x1: batch, x8: review, x9: review finding, x10: item]
    status(x1) = `building`
    not [x2: task, x3: item]
      in(x3, x1)
      status(x3) = `in-batch`
      of(x2, x3)
      status(x2) = `pending`
    not [x4: task, x5: item]
      in(x5, x1)
      status(x5) = `in-batch`
      of(x4, x5)
      status(x4) = `running`
    not [x6: task, x7: item]
      in(x7, x1)
      status(x7) = `in-batch`
      of(x6, x7)
      status(x6) = `failed`
    of(x8, x1)
    in(x9, x8)
    status(x9) = `open`
    triage(x9) = `fix now`
    in(x10, x1)
    cite#2(subject: x9, object: x10)
    not
      status(x10) = `needs-input`
    not [x11: correction]
      for(x11, x9)
      exists(x11)
  when [x13: request, x14: item]
    in(x14, x1)
    request(x13, batches.park, object: x14)
    complete(e1, subject: x12, object: x13)
  response
    request(e2, implementers.correct, subject: x15, object: x9)
```

## r404
From: i1486 r404.

```reading
When the driver corrects a review finding, the batches service shall keep a correction for the review finding.
shall [x1: agent the driver (constant), x3: service the batches service (constant)]
  when [x2: review finding]
    request(e1, implementers.correct, subject: x1, object: x2)
  response [x4: correction]
    for(x4, x2)
    keep(e2, subject: x3, object: x4)
```

## r411
Retires: r394. From: i1490 r411.

```reading
While a batch is `building` and the status of an item in the batch is not `needs-input` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and no review of the batch holds a review finding whose triage is `fix now` and whose status is `open` that cites an item whose status is `in-batch`, when the batches service completes the request to resume the batch, the driver shall submit the batch.
shall [x12: service the batches service (constant), x14: agent the driver (constant)]
  while [x1: batch, x2: item]
    status(x1) = `building`
    in(x2, x1)
    not
      status(x2) = `needs-input`
    not [x3: task, x4: item]
      in(x4, x1)
      status(x4) = `in-batch`
      of(x3, x4)
      status(x3) = `pending`
    not [x5: task, x6: item]
      in(x6, x1)
      status(x6) = `in-batch`
      of(x5, x6)
      status(x5) = `running`
    not [x7: task, x8: item]
      in(x8, x1)
      status(x8) = `in-batch`
      of(x7, x8)
      status(x7) = `failed`
    not [x9: review, x10: review finding, x11: item]
      of(x9, x1)
      triage(x10) = `fix now`
      status(x10) = `open`
      status(x11) = `in-batch`
      cite#2(subject: x10, object: x11)
      in(x10, x9)
  when [x13: request]
    request(x13, batches.resume, object: x1)
    complete(e1, subject: x12, object: x13)
  response
    request(e2, batches.submit, subject: x14, object: x1)
```

## r412
Retires: r395. From: i1490 r412.

```reading
While a batch is `building` and no task of an item in the batch whose status is `in-batch` is `pending` and no task of an item in the batch whose status is `in-batch` is `running` and no task of an item in the batch whose status is `in-batch` is `failed` and a review of the batch holds a review finding and the review finding is `open` and the triage of the review finding is `fix now` and the review finding cites an item in the batch and the status of the item is not `needs-input`, when the batches service completes the request to resume the batch, the driver shall correct the review finding.
shall [x11: service the batches service (constant), x13: agent the driver (constant)]
  while [x1: batch, x8: review, x9: review finding, x10: item]
    status(x1) = `building`
    not [x2: task, x3: item]
      in(x3, x1)
      status(x3) = `in-batch`
      of(x2, x3)
      status(x2) = `pending`
    not [x4: task, x5: item]
      in(x5, x1)
      status(x5) = `in-batch`
      of(x4, x5)
      status(x4) = `running`
    not [x6: task, x7: item]
      in(x7, x1)
      status(x7) = `in-batch`
      of(x6, x7)
      status(x6) = `failed`
    of(x8, x1)
    in(x9, x8)
    status(x9) = `open`
    triage(x9) = `fix now`
    in(x10, x1)
    cite#2(subject: x9, object: x10)
    not
      status(x10) = `needs-input`
  when [x12: request]
    request(x12, batches.resume, object: x1)
    complete(e1, subject: x11, object: x12)
  response
    request(e2, implementers.correct, subject: x13, object: x9)
```

## r413
From: i1472 r413.

```reading
While a batch is not `awaiting-merge` and a driving run holds the batch and the driving run is `running`, if the person runs the batch, then the batches service shall refuse the request and name the driving run and the `batch held by another run` reason.
shall [x3: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x6: reason `batch held by another run` (parameter)]
  while [x1: batch, x2: driving run]
    not
      status(x1) = `awaiting-merge`
    in(x1, x2)
    status(x2) = `running`
  if
    request(e1, batches.run, subject: x3, object: x1)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
    name(e4, subject: x4, object: x6)
```

## r414
From: i1472 r414.

```reading
While a batch is `building` and no driving run holds the batch, when the person runs the batch, the batches service shall keep a driving run that holds the batch.
shall [x3: agent the person (constant), x4: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `building`
    not [x2: driving run]
      in(x1, x2)
  when
    request(e1, batches.run, subject: x3, object: x1)
  response [x5: driving run]
    in(x1, x5)
    keep(e2, subject: x4, object: x5)
```

## r415
From: i1472 r415.

```reading
While a batch is `in-review` and no driving run holds the batch, when the person runs the batch, the batches service shall keep a driving run that holds the batch.
shall [x3: agent the person (constant), x4: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `in-review`
    not [x2: driving run]
      in(x1, x2)
  when
    request(e1, batches.run, subject: x3, object: x1)
  response [x5: driving run]
    in(x1, x5)
    keep(e2, subject: x4, object: x5)
```

## r416
From: i1472 r416.

```reading
While a driving run holds a batch and the driving run is `running`, when the driver ends the driving run, the batches service shall set the status of the driving run to `ended` and keep a batch that the driving run does not hold.
shall [x3: agent the driver (constant), x4: service the batches service (constant)]
  while [x1: driving run, x2: batch]
    in(x2, x1)
    status(x1) = `running`
  when
    request(e1, batches.end, subject: x3, object: x1)
  response [x5: batch]
    initiates(e2, subject: x4, status(x1) = `ended`)
    not
      in(x5, x1)
    keep(e3, subject: x4, object: x5)
```

## r417
From: i1472 r417.

```reading
While a batch is not `awaiting-merge` and a driving run holds the batch and the driving run is `lost`, when the person runs the batch, the batches service shall set the status of the driving run to `ended` and keep another driving run that holds the batch.
shall [x3: agent the person (constant), x4: service the batches service (constant)]
  while [x1: batch, x2: driving run]
    not
      status(x1) = `awaiting-merge`
    in(x1, x2)
    status(x2) = `lost`
  when
    request(e1, batches.run, subject: x3, object: x1)
  response [x5: driving run]
    initiates(e2, subject: x4, status(x2) = `ended`)
    distinct(x5, x2)
    in(x1, x5)
    keep(e3, subject: x4, object: x5)
```

## r424
From: i1474 r424.

```reading
While a batch has a run log, when the person merges the proposed change of the batch, the batches service shall keep the run log.
shall [x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: batch, x2: run log]
    of(x2, x1)
  when [x4: proposed change]
    of(x4, x1)
    request(e1, batches.merge, subject: x3, object: x4)
  response
    keep(e2, subject: x5, object: x2)
```

## r425
From: i1474 r425.

```reading
While a batch has a run log, when the person abandons the batch, the batches service shall keep the run log.
shall [x3: agent the person (constant), x4: service the batches service (constant)]
  while [x1: batch, x2: run log]
    of(x2, x1)
  when
    request(e1, batches.abandon, subject: x3, object: x1)
  response
    keep(e2, subject: x4, object: x2)
```

## r427
Retires: r208. From: i1510 r427.

```reading
While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds a virtual environment and a settings file holds a test invocation that holds a variable, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x6: base checkout "the working tree the request is made in" (indexical), x12: service the batches service (constant)]
  while [x1: task, x2: item, x3: scenario, x4: workspace, x7: virtual environment, x8: settings file, x9: test invocation, x10: variable]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x2)
    of(x4, x1)
    succeed(subject: x3, in: x4)
    not [x5: virtual environment]
      in(x5, x4)
    in(x7, x6)
    in(x10, x9)
    in(x9, x8)
  when [x11: session]
    request(e1, batches.finish, subject: x11, object: x1)
  response
    initiates(e2, subject: x12, status(x1) = `done`)
```

## r432
Retires: r386. From: i1510 r432.

```reading
While a task of a batch has at most two refused finishes and the changelog entry of the task mentions a retired name, if the batches service refuses the request to finish the task with the `changelog entry mentioning a retired name` reason, then the driver shall repair the task with the changelog entry and the refused finishes of the task and the batch brief of the batch.
shall [x6: service the batches service (constant), x8: agent the driver (constant)]
  while [x1: task, x2: batch, x4: changelog entry, x5: retired name]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
    of(x4, x1)
    mention(subject: x4, object: x5)
  if [x7: request]
    request(x7, batches.finish, object: x1)
    refuse(e1, subject: x6, object: x7)
    reason(x7, "changelog entry mentioning a retired name")
  response [x9: refused finish, x10: batch brief]
    of(x9, x1)
    of(x10, x2)
    request(e2, implementers.repair, subject: x8, object: x1)
    param(e2, file, x4)
    param(e2, refused finish, x9)
    param(e2, batch brief, x10)
```

## r434
Retires: r392. From: i1510 r434.

```reading
While an item is `ready` and the item holds a requirement and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds a test invocation that holds no variable and keep a test invocation in the batch brief that holds the workspace of a task of the batch.
shall [x3: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: item, x2: requirement]
    status(x1) = `ready`
    in(x2, x1)
    meet(subject: x1, object: x3)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response [x7: batch brief, x8: test invocation, x10: test invocation, x11: task, x12: workspace]
    not [x9: variable]
      in(x9, x8)
    in(x8, x7)
    keep(e2, subject: x6, object: x7)
    in(x10, x7)
    of(x11, x5)
    of(x12, x11)
    in(x12, x10)
    keep(e3, subject: x6, object: x10)
```

## r435
Retires: r207. From: i1510 r435.

```reading
While a task of an item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds no virtual environment and the base checkout holds a virtual environment and a settings file holds a test invocation that holds the virtual environment, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x6: base checkout "the working tree the request is made in" (indexical), x11: service the batches service (constant)]
  while [x1: task, x2: item, x3: scenario, x4: workspace, x7: virtual environment, x8: settings file, x9: test invocation]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x2)
    of(x4, x1)
    succeed(subject: x3, in: x4)
    not [x5: virtual environment]
      in(x5, x4)
    in(x7, x6)
    in(x7, x9)
    in(x9, x8)
  when [x10: session]
    request(e1, batches.finish, subject: x10, object: x1)
  response
    initiates(e2, subject: x11, status(x1) = `done`)
```

## r436
Retires: r210. From: i1510 r436.

```reading
While an item is `ready` and the item holds a requirement and the item meets the readiness bar and the base checkout holds a virtual environment, when the person opens a batch, the batches service shall keep a batch brief that holds a test invocation that holds the virtual environment.
shall [x3: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: base checkout "the working tree the request is made in" (indexical), x6: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item, x2: requirement, x5: virtual environment]
    status(x1) = `ready`
    in(x2, x1)
    meet(subject: x1, object: x3)
    in(x5, x4)
  when [x7: batch]
    request(e1, batches.open, subject: x6, object: x7)
  response [x9: batch brief, x10: test invocation]
    in(x5, x10)
    in(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r437
Retires: r387. From: i1510 r437.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the changelog entry of the task mentions a retired name, if a session finishes the task with the batch, then the batches service shall refuse the request and name the retired name, the changelog entry and the `changelog entry mentioning a retired name` reason.
shall [x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical), x9: reason `changelog entry mentioning a retired name` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: changelog entry, x5: retired name]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x3)
    mention(subject: x4, object: x5)
  if [x6: session]
    request(e1, batches.finish, subject: x6, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x5)
    name(e4, subject: x7, object: x4)
    name(e5, subject: x7, object: x9)
```

## r438
From: i1464 r438.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file adds a finding of an analysis tool and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the finding, the Python file and the `Python file adding a finding` reason.
shall [x12: service the batches service (constant), x13: request "the request the trigger makes" (indexical), x14: reason `Python file adding a finding` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: workspace, x6: Python file, x7: finding, x8: analysis tool, x9: settings file, x10: layout rule]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x5, x3)
    in(x4, x5)
    touch(subject: x4, object: x6)
    of(x7, x8)
    add#2(subject: x6, object: x7)
    in(x10, x9)
    in(x9, x5)
  if [x11: session]
    request(e1, batches.finish, subject: x11, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x12, object: x13)
    name(e3, subject: x12, object: x7)
    name(e4, subject: x12, object: x6)
    name(e5, subject: x12, object: x14)
```

## r439
From: i1464 r439.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file holds a finding of an analysis tool and the Python file adds no finding and the workspace of the task holds a settings file that holds a layout rule and no scenario breaks in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done`.
shall [x14: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: workspace, x6: Python file, x7: finding, x8: analysis tool, x10: settings file, x11: layout rule]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x5, x3)
    in(x4, x5)
    touch(subject: x4, object: x6)
    of(x7, x8)
    in(x7, x6)
    not [x9: finding]
      add#2(subject: x6, object: x9)
    in(x11, x10)
    in(x10, x5)
    not [x12: scenario]
      break#2(subject: x12, in: x5)
  when [x13: session]
    request(e1, batches.finish, subject: x13, object: x3)
    param(e1, batch, x2)
  response
    initiates(e2, subject: x14, status(x3) = `done`)
```

## r440
From: i1464 r440.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the item holds a chore and the chore breaks in the workspace of the task and a kept change in the workspace of the task touches a Python file and the Python file adds a finding of an analysis tool and the workspace of the task holds a settings file that holds a layout rule, if a session finishes the task with the batch, then the batches service shall refuse the request and name the finding, the Python file, the `Python file adding a finding` reason, the chore and the `chore breaking` reason.
shall [x13: service the batches service (constant), x14: request "the request the trigger makes" (indexical), x15: reason `Python file adding a finding` (parameter), x16: reason `chore breaking` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: chore, x5: workspace, x6: kept change, x7: Python file, x8: finding, x9: analysis tool, x10: settings file, x11: layout rule]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    in(x4, x1)
    of(x5, x3)
    break#2(subject: x4, in: x5)
    in(x6, x5)
    touch(subject: x6, object: x7)
    of(x8, x9)
    add#2(subject: x7, object: x8)
    in(x11, x10)
    in(x10, x5)
  if [x12: session]
    request(e1, batches.finish, subject: x12, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x13, object: x14)
    name(e3, subject: x13, object: x8)
    name(e4, subject: x13, object: x7)
    name(e5, subject: x13, object: x15)
    name(e6, subject: x13, object: x4)
    name(e7, subject: x13, object: x16)
```

## r441
From: i1464 r441.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `Python file adding a finding` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "Python file adding a finding")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r442
Retires: r383. From: i1464 r442.

```reading
While an item is `ready` and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a batch brief that holds no lint check and keep no audit check in the batch brief.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: item]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response [x6: batch brief]
    not [x7: lint check]
      in(x7, x6)
    keep(e2, subject: x5, object: x6)
    not [x8: audit check]
      in(x8, x6)
      keep(e3, subject: x5, object: x8)
```

## r443
From: i1464 r443.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item has a step that has no handler, if a session finishes the task with the batch, then the batches service shall refuse the request and name the step and the `step with no handler` reason.
shall [x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical), x10: reason `step with no handler` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: scenario, x5: step]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x1)
    not [x6: handler]
      of(x6, x5)
    of(x5, x4)
  if [x7: session]
    request(e1, batches.finish, subject: x7, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x5)
    name(e4, subject: x8, object: x10)
```

## r445
From: i1464 r445.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `step with no handler` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "step with no handler")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r450
Retires: r193. From: i1521 r450.

```reading
While an item is `ready` and the item meets the readiness bar and the item holds no requirement that retires no requirement id and the item holds a requirement of a capability and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch and the requirement retires the requirement id of a requirement of another capability, when the person opens the batch, the batches service shall not reopen the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x14: agent the person (constant), x15: service the batches service (constant)]
  while [x1: item, x5: requirement, x6: capability, x7: scenario, x8: requirement id, x9: workspace, x10: batch, x11: requirement, x12: capability, x13: requirement id]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    not [x3: requirement]
      not [x4: requirement id]
        retire(subject: x3, object: x4)
      in(x3, x1)
    of(x5, x6)
    in(x5, x1)
    of(x7, x1)
    of(x8, x5)
    refer(subject: x7, to: x8)
    of(x9, x10)
    succeed(subject: x7, in: x9)
    distinct(x12, x6)
    of(x11, x12)
    of(x13, x11)
    retire(subject: x5, object: x13)
  when
    request(e1, batches.open, subject: x14, object: x10)
  response
    not
      request(e2, backlog.reopen, subject: x15, object: x1)
```

## r451
From: i1494 r451.

```reading
While a batch has exactly one refused conclude and a review folder of the batch holds a findings file that holds a reply, if the reviews service refuses the request to conclude a review of the batch with the `reply outside the findings form` reason, then the driver shall mend the review with every slip in the reply.
shall [x6: service the reviews service (constant), x9: agent the driver (constant)]
  while [x1: batch, x3: review folder, x4: findings file, x5: reply]
    count exactly 1 [x2: refused conclude]
      scope
        of(x2, x1)
    of(x3, x1)
    in(x5, x4)
    in(x4, x3)
  if [x7: request, x8: review]
    of(x8, x1)
    request(x7, reviews.conclude, object: x8)
    refuse(e1, subject: x6, object: x7)
    reason(x7, "reply outside the findings form")
  response
    every [x10: slip]
      in(x10, x5)
      scope
        request(e2, reviews.mend, subject: x9, object: x8)
        param(e2, slip, x10)
```

## r452
Retires: r380. From: i1494 r452.

```reading
While a batch has exactly two refused concludes, if the reviews service refuses the request to conclude a review of the batch with the `reply outside the findings form` reason, then the driver shall review the proposed change of the batch.
shall [x3: service the reviews service (constant), x6: agent the driver (constant)]
  while [x1: batch]
    count exactly 2 [x2: refused conclude]
      scope
        of(x2, x1)
  if [x4: request, x5: review]
    of(x5, x1)
    request(x4, reviews.conclude, object: x5)
    refuse(e1, subject: x3, object: x4)
    reason(x4, "reply outside the findings form")
  response [x7: proposed change]
    of(x7, x1)
    request(e2, reviews.review, subject: x6, object: x7)
```

## r453
From: i1494 r453.

```reading
When the reviews service completes the request to mend a review of a batch and returns a review, the driver shall conclude the review.
shall [x1: service the reviews service (constant), x6: agent the driver (constant)]
  when [x2: request, x3: review, x4: batch, x5: review]
    of(x3, x4)
    request(x2, reviews.mend, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x5)
  response
    request(e2, reviews.conclude, subject: x6, object: x5)
```

## r454
From: i1494 r454.

```reading
If the reviews service fails the request to mend a review of a batch, then the driver shall review the proposed change of the batch.
shall [x1: service the reviews service (constant), x5: agent the driver (constant)]
  if [x2: request, x3: review, x4: batch]
    of(x3, x4)
    request(x2, reviews.mend, object: x3)
    fail(e1, subject: x1, object: x2)
  response [x6: proposed change]
    of(x6, x4)
    request(e2, reviews.review, subject: x5, object: x6)
```

## r460
Retires: r376. From: i1560 r460.

```reading
While a batch has at most one refused submit and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch and an item in the batch is `in-batch` and the scenario breaks in the workspace of a task of the item, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall repair the task with the scenario and the failure of the scenario and the batch brief of the batch, and the driver shall not repair a task that has a workspace that the scenario does not break in.
shall [x10: service the batches service (constant), x12: agent the driver (constant)]
  while [x1: batch, x3: scenario, x4: workspace, x7: item, x8: task, x9: workspace]
    count at most 1 [x2: refused submit]
      scope
        of(x2, x1)
    of(x4, x1)
    break#2(subject: x3, in: x4)
    not [x5: scenario, x6: item]
      in(x6, x1)
      of(x5, x6)
      break#2(subject: x5, in: x4)
    in(x7, x1)
    status(x7) = `in-batch`
    of(x8, x7)
    of(x9, x8)
    break#2(subject: x3, in: x9)
  if [x11: request]
    request(x11, batches.submit, object: x1)
    refuse(e1, subject: x10, object: x11)
    reason(x11, "breaking scenario")
  response [x13: failure, x14: batch brief]
    of(x13, x3)
    of(x14, x1)
    request(e2, implementers.repair, subject: x12, object: x8)
    param(e2, scenario, x3)
    param(e2, failure, x13)
    param(e2, batch brief, x14)
    not [x15: task, x16: workspace]
      not
        break#2(subject: x3, in: x16)
      of(x16, x15)
      request(e3, implementers.repair, subject: x12, object: x15)
```

## r461
From: i1560 r461.

```reading
While a batch has at most one refused submit and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch and the scenario breaks in no workspace of a task of the batch and an item in the batch is `in-batch` and a task of the item is `done` and no task of the batch follows the task, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the batches service shall keep the workspace of the batch that holds every kept change of the batch, and the driver shall repair the task with the scenario and the failure of the scenario and the branch of the workspace of the batch and the batch brief of the batch.
shall [x12: service the batches service (constant), x15: agent the driver (constant)]
  while [x1: batch, x3: scenario, x4: workspace, x9: item, x10: task]
    count at most 1 [x2: refused submit]
      scope
        of(x2, x1)
    of(x4, x1)
    break#2(subject: x3, in: x4)
    not [x5: scenario, x6: item]
      in(x6, x1)
      of(x5, x6)
      break#2(subject: x5, in: x4)
    not [x7: workspace, x8: task]
      of(x8, x1)
      of(x7, x8)
      break#2(subject: x3, in: x7)
    in(x9, x1)
    status(x9) = `in-batch`
    of(x10, x9)
    status(x10) = `done`
    not [x11: task]
      of(x11, x1)
      follow#2(subject: x11, object: x11)
  if [x13: request]
    request(x13, batches.submit, object: x1)
    refuse(e1, subject: x12, object: x13)
    reason(x13, "breaking scenario")
  response [x16: failure, x17: branch, x18: batch brief]
    of(x4, x1)
    every [x14: kept change]
      of(x14, x1)
      scope
        in(x14, x4)
    keep(e2, subject: x12, object: x4)
    of(x16, x3)
    of(x17, x4)
    of(x18, x1)
    request(e3, implementers.repair, subject: x15, object: x10)
    param(e3, scenario, x3)
    param(e3, failure, x16)
    param(e3, branch, x17)
    param(e3, batch brief, x18)
```

## r462
From: i1622 r462.

```reading
While a batch is `building` and the batch has a task, when the person monitors the batch, the batches service shall return the task, the agent time of the task and the cost of the batch.
shall [x3: agent the person (constant), x4: service the batches service (constant)]
  while [x1: batch, x2: task]
    status(x1) = `building`
    of(x2, x1)
  when
    request(e1, batches.monitor, subject: x3, object: x1)
  response [x5: agent time, x6: cost]
    return(e2, subject: x4, object: x2)
    of(x5, x2)
    return(e3, subject: x4, object: x5)
    of(x6, x1)
    return(e4, subject: x4, object: x6)
```

## r463
From: i1516 r463.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a file and a test reads the file and a scenario of the item succeeds in the workspace of the task, when a session finishes the task with the batch, the batches service shall set the status of the task to `done` and keep a test run of the task that selects the test.
shall [x10: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: workspace, x6: file, x7: test, x8: scenario]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x5, x3)
    in(x4, x5)
    touch(subject: x4, object: x6)
    read#3(subject: x7, object: x6)
    of(x8, x1)
    succeed(subject: x8, in: x5)
  when [x9: session]
    request(e1, batches.finish, subject: x9, object: x3)
    param(e1, batch, x2)
  response [x11: test run]
    initiates(e2, subject: x10, status(x3) = `done`)
    of(x11, x3)
    select(subject: x11, object: x7)
    keep(e3, subject: x10, object: x11)
```

## r464
From: i1516 r464.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a file and a test reads the file and the test breaks, if a session finishes the task with the batch, then the batches service shall refuse the request and name the test and the `breaking scenario` reason.
shall [x9: service the batches service (constant), x10: request "the request the trigger makes" (indexical), x11: reason `breaking scenario` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: workspace, x6: file, x7: test]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x5, x3)
    in(x4, x5)
    touch(subject: x4, object: x6)
    read#3(subject: x7, object: x6)
    break#2(subject: x7)
  if [x8: session]
    request(e1, batches.finish, subject: x8, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x7)
    name(e4, subject: x9, object: x11)
```

## r465
From: i1516 r465.

```reading
While a task of a batch has at most two refused finishes and a kept change in the workspace of the task touches a file and a test reads the file and the test breaks, if the batches service refuses the request to finish the task with the `breaking scenario` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x8: service the batches service (constant), x10: agent the driver (constant)]
  while [x1: task, x2: batch, x4: kept change, x5: workspace, x6: file, x7: test]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
    of(x5, x1)
    in(x4, x5)
    touch(subject: x4, object: x6)
    read#3(subject: x7, object: x6)
    break#2(subject: x7)
  if [x9: request]
    request(x9, batches.finish, object: x1)
    refuse(e1, subject: x8, object: x9)
    reason(x9, "breaking scenario")
  response [x11: refused finish, x12: batch brief]
    of(x11, x1)
    of(x12, x2)
    request(e2, implementers.repair, subject: x10, object: x1)
    param(e2, refused finish, x11)
    param(e2, batch brief, x12)
```

## r467
Retires: r458. From: i1532 r467.

```reading
While `langgraph` is `installed`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `graph runner`.
shall [x1: graph library `langgraph` (constant), x2: agent the person (constant), x4: service the batches service (constant)]
  while
    presence(x1) = `installed`
  when [x3: batch]
    request(e1, batches.open, subject: x2, object: x3)
  response [x5: driving instruction]
    chosen driver(x5) = `graph runner`
    return(e2, subject: x4, object: x5)
```

## r468
Retires: r459. From: i1532 r468.

```reading
While `langgraph` is `missing`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `graph runner` and name `langgraph`, the version of `langgraph` that the plugin pins and the installation of the toolchain.
shall [x1: graph library `langgraph` (constant), x2: agent the person (constant), x4: service the batches service (constant), x7: plugin "the plugin the request is made with" (indexical), x8: toolchain "the toolchain of this repository" (indexical)]
  while
    presence(x1) = `missing`
  when [x3: batch]
    request(e1, batches.open, subject: x2, object: x3)
  response [x5: driving instruction, x6: version, x9: installation]
    chosen driver(x5) = `graph runner`
    return(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    of(x6, x1)
    pin(subject: x7, object: x6)
    name(e4, subject: x4, object: x6)
    of(x9, x8)
    name(e5, subject: x4, object: x9)
```

## r470
Retires: r420. From: i1639 r470.

```reading
While a batch is not `awaiting-merge` and `langgraph` is `installed` and a graph run of the batch has an operation outcome, when the person runs the batch, the batches service shall return the operation outcome.
shall [x2: graph library `langgraph` (constant), x5: agent the person (constant), x6: service the batches service (constant)]
  while [x1: batch, x3: graph run, x4: operation outcome]
    not
      status(x1) = `awaiting-merge`
    presence(x2) = `installed`
    of(x3, x1)
    of(x4, x3)
  when
    request(e1, batches.run, subject: x5, object: x1)
  response
    return(e2, subject: x6, object: x4)
```

## r471
Retires: r421. From: i1639 r471.

```reading
While a batch is not `awaiting-merge` and `langgraph` is `installed` and a graph run of the batch has an operation outcome and the batch has a proposed change, when the person runs the batch, the batches service shall return the operation outcome and name the proposed change.
shall [x2: graph library `langgraph` (constant), x6: agent the person (constant), x7: service the batches service (constant)]
  while [x1: batch, x3: graph run, x4: operation outcome, x5: proposed change]
    not
      status(x1) = `awaiting-merge`
    presence(x2) = `installed`
    of(x3, x1)
    of(x4, x3)
    of(x5, x1)
  when
    request(e1, batches.run, subject: x6, object: x1)
  response
    return(e2, subject: x7, object: x4)
    name(e3, subject: x7, object: x5)
```

## r472
Retires: r422. From: i1639 r472.

```reading
While a batch is not `awaiting-merge` and `langgraph` is `missing`, if the person runs the batch, then the batches service shall refuse the request and name `langgraph` and the version of `langgraph` that the plugin pins.
shall [x2: graph library `langgraph` (constant), x3: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x7: plugin "the plugin the request is made with" (indexical)]
  while [x1: batch]
    not
      status(x1) = `awaiting-merge`
    presence(x2) = `missing`
  if
    request(e1, batches.run, subject: x3, object: x1)
  response [x6: version]
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
    of(x6, x2)
    pin(subject: x7, object: x6)
    name(e4, subject: x4, object: x6)
```

## r473
Retires: r455. From: i1639 r473.

```reading
While the status of a batch is one of `building` or `in-review` and `langgraph` is `installed` and a shipped graph for an operation exists and this specification holds no graph declaration for the operation, when the person runs the batch, the batches service shall keep a graph run of the shipped graph.
shall [x2: graph library `langgraph` (constant), x5: specification "the specification of this bounded context" (indexical), x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: batch, x3: shipped graph, x4: operation]
    or
      case
        status(x1) = `building`
      case
        status(x1) = `in-review`
    presence(x2) = `installed`
    for(x3, x4)
    exists(x3)
    not [x6: graph declaration]
      for(x6, x4)
      in(x6, x5)
  when
    request(e1, batches.run, subject: x7, object: x1)
  response [x9: graph run]
    of(x9, x3)
    keep(e2, subject: x8, object: x9)
```

## r474
Retires: r456. From: i1639 r474.

```reading
While a batch is `building` and `langgraph` is `installed` and this specification holds a graph declaration for an operation and a shipped graph for the operation exists, when the person runs the batch, the batches service shall keep a compiled graph for the base revision of the batch and keep a graph run of the compiled graph.
shall [x2: graph library `langgraph` (constant), x3: specification "the specification of this bounded context" (indexical), x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: batch, x4: graph declaration, x5: operation, x6: shipped graph]
    status(x1) = `building`
    presence(x2) = `installed`
    for(x4, x5)
    in(x4, x3)
    for(x6, x5)
    exists(x6)
  when
    request(e1, batches.run, subject: x7, object: x1)
  response [x9: compiled graph, x10: base revision, x11: graph run]
    of(x10, x1)
    for(x9, x10)
    keep(e2, subject: x8, object: x9)
    of(x11, x9)
    keep(e3, subject: x8, object: x11)
```

## r475
Retires: r457. From: i1639 r475.

```reading
While a batch is `in-review` and `langgraph` is `installed` and this specification holds a graph declaration for an operation and a shipped graph for the operation exists, when the person runs the batch, the batches service shall keep a compiled graph for the base revision of the batch and keep a graph run of the compiled graph.
shall [x2: graph library `langgraph` (constant), x3: specification "the specification of this bounded context" (indexical), x7: agent the person (constant), x8: service the batches service (constant)]
  while [x1: batch, x4: graph declaration, x5: operation, x6: shipped graph]
    status(x1) = `in-review`
    presence(x2) = `installed`
    for(x4, x5)
    in(x4, x3)
    for(x6, x5)
    exists(x6)
  when
    request(e1, batches.run, subject: x7, object: x1)
  response [x9: compiled graph, x10: base revision, x11: graph run]
    of(x10, x1)
    for(x9, x10)
    keep(e2, subject: x8, object: x9)
    of(x11, x9)
    keep(e3, subject: x8, object: x11)
```

## r476
Retires: r466. From: i1639 r476.

```reading
While a batch is not `awaiting-merge` or `abandoned` and `langgraph` is `installed` and the ending of a graph run of the batch is `broken`, when the person runs the batch, the batches service shall keep a driving run whose status is `ended`.
shall [x2: graph library `langgraph` (constant), x4: agent the person (constant), x5: service the batches service (constant)]
  while [x1: batch, x3: graph run]
    not
      status(x1) = `awaiting-merge`
    not
      status(x1) = `abandoned`
    presence(x2) = `installed`
    of(x3, x1)
    ending(x3) = `broken`
  when
    request(e1, batches.run, subject: x4, object: x1)
  response [x6: driving run]
    status(x6) = `ended`
    keep(e2, subject: x5, object: x6)
```

## r477
Retires: r469. From: i1639 r477.

```reading
While a batch is not `awaiting-merge` or `abandoned` and `langgraph` is `installed` and the ending of a graph run of the batch is `refused`, when the person runs the batch, the batches service shall keep a driving run whose status is `ended`.
shall [x2: graph library `langgraph` (constant), x4: agent the person (constant), x5: service the batches service (constant)]
  while [x1: batch, x3: graph run]
    not
      status(x1) = `awaiting-merge`
    not
      status(x1) = `abandoned`
    presence(x2) = `installed`
    of(x3, x1)
    ending(x3) = `refused`
  when
    request(e1, batches.run, subject: x4, object: x1)
  response [x6: driving run]
    status(x6) = `ended`
    keep(e2, subject: x5, object: x6)
```

## r485
From: b1027 r485.

```reading
While a shop file holds at least two context folders and the shop file holds a context folder that holds this repository and the context folder has a context name, when the person opens a batch, the batches service shall keep a workspace of the batch that has a workspace name that holds the context name.
shall [x4: repository "the repository the request is made in" (indexical), x6: agent the person (constant), x8: service the batches service (constant)]
  while [x1: shop file, x3: context folder, x5: context name]
    count at least 2 [x2: context folder]
      scope
        in(x2, x1)
    in(x4, x3)
    in(x3, x1)
    of(x5, x3)
  when [x7: batch]
    request(e1, batches.open, subject: x6, object: x7)
  response [x9: workspace, x10: workspace name]
    of(x9, x7)
    in(x5, x10)
    of(x10, x9)
    keep(e2, subject: x8, object: x9)
```

## r486
From: b1027 r486.

```reading
While a shop file holds at least two context folders and the shop file holds a context folder that holds this repository and the context folder has a context name and an item is `ready` and the item meets the readiness bar, when the person opens a batch, the batches service shall keep a task of the item whose workspace has a workspace name that holds the context name.
shall [x4: repository "the repository the request is made in" (indexical), x7: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the person (constant), x10: service the batches service (constant)]
  while [x1: shop file, x3: context folder, x5: context name, x6: item]
    count at least 2 [x2: context folder]
      scope
        in(x2, x1)
    in(x4, x3)
    in(x3, x1)
    of(x5, x3)
    status(x6) = `ready`
    meet(subject: x6, object: x7)
  when [x9: batch]
    request(e1, batches.open, subject: x8, object: x9)
  response [x11: task, x12: workspace, x13: workspace name]
    of(x11, x6)
    of(x12, x11)
    in(x5, x13)
    of(x13, x12)
    keep(e2, subject: x10, object: x11)
```

## r487
From: b1027 r487.

```reading
While no context folder that holds this repository has a context name, when the person opens a batch, the batches service shall not keep a workspace of the batch that has a workspace name that holds a context name.
shall [x2: repository "the repository the request is made in" (indexical), x4: agent the person (constant), x6: service the batches service (constant)]
  while
    not [x1: context folder, x3: context name]
      in(x2, x1)
      of(x3, x1)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response
    not [x7: workspace, x8: workspace name, x9: context name]
      of(x7, x5)
      in(x9, x8)
      of(x8, x7)
      keep(e2, subject: x6, object: x7)
```

## r488
From: b1027 r488.

```reading
While a shop file holds at least two context folders and the shop file holds a context folder that holds this repository and the context folder has a context name and this repository is in the workspace of a task and the workspace has a workspace name that holds the context name, if the person notes an idea, then the backlog service shall refuse the request and name the task.
shall [x4: repository "the repository the request is made in" (indexical), x9: agent the person (constant), x11: service the backlog service (constant), x12: request "the request the trigger makes" (indexical)]
  while [x1: shop file, x3: context folder, x5: context name, x6: task, x7: workspace, x8: workspace name]
    count at least 2 [x2: context folder]
      scope
        in(x2, x1)
    in(x4, x3)
    in(x3, x1)
    of(x5, x3)
    of(x7, x6)
    in(x4, x7)
    in(x5, x8)
    of(x8, x7)
  if [x10: idea]
    request(e1, backlog.note idea, subject: x9, object: x10)
  response
    refuse(e2, subject: x11, object: x12)
    name(e3, subject: x11, object: x6)
```

## r489
From: i1656 r489.

```reading
While a dependency file holds a context package and the context package is `missing`, when the person opens a batch, the batches service shall name the context package and the installation of the toolchain.
shall [x3: agent the person (constant), x5: service the batches service (constant), x6: toolchain "the toolchain of this repository" (indexical)]
  while [x1: dependency file, x2: context package]
    in(x2, x1)
    presence(x2) = `missing`
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response [x7: installation]
    name(e2, subject: x5, object: x2)
    of(x7, x6)
    name(e3, subject: x5, object: x7)
```

## r490
From: i1656 r490.

```reading
While a dependency file holds a context package and the context package is `installed`, when the person opens a batch, the batches service shall not name the context package.
shall [x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: dependency file, x2: context package]
    in(x2, x1)
    presence(x2) = `installed`
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response
    not
      name(e2, subject: x5, object: x2)
```

## r492
Retires: r479. From: i1687 r492.

```reading
While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the item holds a port line that governs an operation and another port line that governs the operation is not in the item and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome and the go-ahead of the item is `granted`, when the person opens a batch, the batches service shall allocate the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the review limit (constant), x12: agent the person (constant), x14: service the batches service (constant)]
  while [x1: item, x6: port line, x7: operation, x8: port line, x9: operation outcome]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    not [x3: dependency, x4: item]
      not
        status(x4) = `delivered`
      on(x3, x4)
      of(x3, x1)
    not
      exceed#6(subject: x1, object: x5)
    govern(subject: x6, object: x7)
    in(x6, x1)
    distinct(x8, x6)
    govern(subject: x8, object: x7)
    not
      in(x8, x1)
    of(x9, x7)
    not [x10: core line]
      handle(subject: x10, object: x9)
    not [x11: port line]
      exclude(subject: x11, object: x9)
    go-ahead(x1) = `granted`
  when [x13: batch]
    request(e1, batches.open, subject: x12, object: x13)
  response
    request(e2, backlog.allocate, subject: x14, object: x1)
```

## r493
Retires: r480. From: i1687 r493.

```reading
While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the person opens a batch, the batches service shall allocate the item, keep a batch that holds the item, keep a batch plan of the batch and apply the item to the specification of the workspace of a task of the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the review limit (constant), x6: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    not [x3: dependency, x4: item]
      not
        status(x4) = `delivered`
      on(x3, x4)
      of(x3, x1)
    not
      exceed#6(subject: x1, object: x5)
    go-ahead(x1) = `granted`
  when [x7: batch]
    request(e1, batches.open, subject: x6, object: x7)
  response [x9: batch, x10: batch plan, x11: task, x12: workspace, x13: specification]
    request(e2, backlog.allocate, subject: x8, object: x1)
    in(x1, x9)
    keep(e3, subject: x8, object: x9)
    of(x10, x9)
    keep(e4, subject: x8, object: x10)
    of(x11, x1)
    of(x12, x11)
    of(x13, x12)
    request(e5, specification.apply, subject: x8, object: x1, to: x13)
```

## r494
Retires: r481. From: i1687 r494.

```reading
While a session works in a project folder and an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the session opens a batch, the batches service shall allocate the item, keep a workspace of a task of the item that holds the project folder and apply the item to the specification of the workspace.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x7: agent the review limit (constant), x9: service the batches service (constant)]
  while [x1: session, x2: project folder, x3: item]
    work(subject: x1, in: x2)
    status(x3) = `ready`
    meet(subject: x3, object: x4)
    not [x5: dependency, x6: item]
      not
        status(x6) = `delivered`
      on(x5, x6)
      of(x5, x3)
    not
      exceed#6(subject: x3, object: x7)
    go-ahead(x3) = `granted`
  when [x8: batch]
    request(e1, batches.open, subject: x1, object: x8)
  response [x10: workspace, x11: task, x12: specification]
    request(e2, backlog.allocate, subject: x9, object: x3)
    of(x11, x3)
    of(x10, x11)
    in(x2, x10)
    keep(e3, subject: x9, object: x10)
    of(x12, x10)
    request(e4, specification.apply, subject: x9, object: x3, to: x12)
```

## r495
Retires: r482. From: i1687 r495.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the person opens the batch, the batches service shall allocate the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x12: agent the review limit (constant), x13: agent the person (constant), x14: service the batches service (constant)]
  while [x1: item, x3: requirement, x5: scenario, x6: requirement id, x7: workspace, x8: batch, x9: item]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    not [x4: requirement id]
      retire(subject: x3, object: x4)
    of(x5, x1)
    of(x6, x3)
    refer(subject: x5, to: x6)
    of(x7, x8)
    succeed(subject: x5, in: x7)
    distinct(x9, x1)
    displace(subject: x1, object: x9)
    status(x9) = `ready`
    meet(subject: x9, object: x2)
    not [x10: dependency, x11: item]
      not
        status(x11) = `delivered`
      on(x10, x11)
      of(x10, x9)
    not
      exceed#6(subject: x9, object: x12)
    go-ahead(x9) = `granted`
  when
    request(e1, batches.open, subject: x13, object: x8)
  response
    request(e2, backlog.allocate, subject: x14, object: x9)
```

## r496
Retires: r483. From: i1687 r496.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement of the item violates a rule and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the person opens a batch, the batches service shall allocate the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the review limit (constant), x9: agent the person (constant), x11: service the batches service (constant)]
  while [x1: item, x3: requirement, x4: rule, x5: item]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    of(x3, x1)
    violate(subject: x3, object: x4)
    distinct(x5, x1)
    displace(subject: x1, object: x5)
    status(x5) = `ready`
    meet(subject: x5, object: x2)
    not [x6: dependency, x7: item]
      not
        status(x7) = `delivered`
      on(x6, x7)
      of(x6, x5)
    not
      exceed#6(subject: x5, object: x8)
    go-ahead(x5) = `granted`
  when [x10: batch]
    request(e1, batches.open, subject: x9, object: x10)
  response
    request(e2, backlog.allocate, subject: x11, object: x5)
```

## r497
Retires: r484. From: i1687 r497.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement of the item violates a rule and a dependency on the item exists and another item has the dependency and the item is `ready` and the item meets the readiness bar and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted`, when the person opens a batch, the batches service shall allocate the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x10: agent the review limit (constant), x11: agent the person (constant), x13: service the batches service (constant)]
  while [x1: item, x3: requirement, x4: rule, x5: dependency, x6: item, x7: item]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    of(x3, x1)
    violate(subject: x3, object: x4)
    on(x5, x1)
    exists(x5)
    distinct(x6, x1)
    of(x5, x6)
    status(x6) = `ready`
    meet(subject: x6, object: x2)
    distinct(x7, x6)
    displace(subject: x6, object: x7)
    status(x7) = `ready`
    meet(subject: x7, object: x2)
    not [x8: dependency, x9: item]
      not
        status(x9) = `delivered`
      on(x8, x9)
      of(x8, x7)
    not
      exceed#6(subject: x7, object: x10)
    go-ahead(x7) = `granted`
  when [x12: batch]
    request(e1, batches.open, subject: x11, object: x12)
  response
    request(e2, backlog.allocate, subject: x13, object: x7)
```

## r498
Retires: r491. From: i1691 r498.

```reading
While an item is `ready` and the go-ahead of the item is `withheld` and the item serves no transaction whose status is `accepted`, when the person opens a batch, the batches service shall not allocate the item and name the item.
shall [x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: item]
    status(x1) = `ready`
    go-ahead(x1) = `withheld`
    not [x2: transaction]
      status(x2) = `accepted`
      serve#6(subject: x1, object: x2)
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response
    not
      request(e2, backlog.allocate, subject: x5, object: x1)
    name(e3, subject: x5, object: x1)
```

## r499
From: i1691 r499.

```reading
While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the item serves a transaction whose status is `accepted`, when the person opens a batch, the batches service shall allocate the item, keep a batch that holds the item, keep a batch plan of the batch and apply the item to the specification of the workspace of a task of the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the review limit (constant), x7: agent the person (constant), x9: service the batches service (constant)]
  while [x1: item, x6: transaction]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    not [x3: dependency, x4: item]
      not
        status(x4) = `delivered`
      on(x3, x4)
      of(x3, x1)
    not
      exceed#6(subject: x1, object: x5)
    status(x6) = `accepted`
    serve#6(subject: x1, object: x6)
  when [x8: batch]
    request(e1, batches.open, subject: x7, object: x8)
  response [x10: batch, x11: batch plan, x12: task, x13: workspace, x14: specification]
    request(e2, backlog.allocate, subject: x9, object: x1)
    in(x1, x10)
    keep(e3, subject: x9, object: x10)
    of(x11, x10)
    keep(e4, subject: x9, object: x11)
    of(x12, x1)
    of(x13, x12)
    of(x14, x13)
    request(e5, specification.apply, subject: x9, object: x1, to: x14)
```

## r501
Retires: r446. From: i1708 r501.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and no graph declaration holds the requirement and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch, when the person opens the batch, the batches service shall reopen the item and name the scenario.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x10: agent the person (constant), x11: service the batches service (constant)]
  while [x1: item, x3: requirement, x6: scenario, x7: requirement id, x8: workspace, x9: batch]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    not [x4: requirement id]
      retire(subject: x3, object: x4)
    not [x5: graph declaration]
      in(x3, x5)
    of(x6, x1)
    of(x7, x3)
    refer(subject: x6, to: x7)
    of(x8, x9)
    succeed(subject: x6, in: x8)
  when
    request(e1, batches.open, subject: x10, object: x9)
  response
    request(e2, backlog.reopen, subject: x11, object: x1)
    name(e3, subject: x11, object: x6)
```

## r502
From: i1708 r502.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and a graph declaration holds the requirement and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch, when the person opens the batch, the batches service shall set the progress of the requirement to `built` and name the requirement.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x10: agent the person (constant), x11: service the batches service (constant)]
  while [x1: item, x3: requirement, x5: graph declaration, x6: scenario, x7: requirement id, x8: workspace, x9: batch]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
    not [x4: requirement id]
      retire(subject: x3, object: x4)
    in(x3, x5)
    of(x6, x1)
    of(x7, x3)
    refer(subject: x6, to: x7)
    of(x8, x9)
    succeed(subject: x6, in: x8)
  when
    request(e1, batches.open, subject: x10, object: x9)
  response
    initiates(e2, subject: x11, progress(x3) = `built`)
    name(e3, subject: x11, object: x3)
```

## r504
From: i1709 r504.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `specification violating a rule` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "specification violating a rule")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r506
From: i1733 r506.

```reading
While an item is `ready` and the item meets the readiness bar and the item holds a model line, when the person opens a batch, the batches service shall keep a task of the item whose workspace holds a work structure page that does not differ from the work structure.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: agent the person (constant), x6: service the batches service (constant), x10: work structure "the work structure of this bounded context" (indexical)]
  while [x1: item, x3: model line]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    in(x3, x1)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response [x7: task, x8: workspace, x9: work structure page]
    of(x7, x1)
    of(x8, x7)
    not
      differ#3(subject: x9, from: x10)
    in(x9, x8)
    keep(e2, subject: x6, object: x7)
```

## r507
From: i1733 r507.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the batch touches a file and a test reads the file and the test breaks, if a session finishes the task with the batch, then the batches service shall refuse the request and name the test and the `breaking scenario` reason.
shall [x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical), x10: reason `breaking scenario` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: file, x6: test]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x2)
    touch(subject: x4, object: x5)
    read#3(subject: x6, object: x5)
    break#2(subject: x6)
  if [x7: session]
    request(e1, batches.finish, subject: x7, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x6)
    name(e4, subject: x8, object: x10)
```

## r508
From: i1734 r508.

```reading
While a task of an item is `running` and the item holds a chore and a kept change in the workspace of the task touches a file that is not in the chore and a test reads the file and the test breaks, if a session finishes the task, then the batches service shall refuse the request, name the file and the `file outside the chore` reason and keep no test run of the task.
shall [x9: service the batches service (constant), x10: request "the request the trigger makes" (indexical), x11: reason `file outside the chore` (parameter)]
  while [x1: task, x2: item, x3: chore, x4: kept change, x5: workspace, x6: file, x7: test]
    of(x1, x2)
    status(x1) = `running`
    in(x3, x2)
    of(x5, x1)
    in(x4, x5)
    not
      in(x6, x3)
    touch(subject: x4, object: x6)
    read#3(subject: x7, object: x6)
    break#2(subject: x7)
  if [x8: session]
    request(e1, batches.finish, subject: x8, object: x1)
  response
    refuse(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x6)
    name(e4, subject: x9, object: x11)
    not [x12: test run]
      of(x12, x1)
      keep(e5, subject: x9, object: x12)
```

## r509
Retires: r444. From: i1734 r509.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file exceeds the `300` size limit and the workspace of the task holds a settings file that holds a size rule and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request, name the Python file and the `Python file exceeding the size limit` reason and keep no test run of the task.
shall [x7: size limit `300` (parameter), x12: service the batches service (constant), x13: request "the request the trigger makes" (indexical), x14: reason `Python file exceeding the size limit` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: workspace, x6: Python file, x8: settings file, x9: size rule, x10: scenario]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x5, x3)
    in(x4, x5)
    touch(subject: x4, object: x6)
    exceed(subject: x6, object: x7)
    in(x9, x8)
    in(x8, x5)
    of(x10, x1)
    break#2(subject: x10, in: x5)
  if [x11: session]
    request(e1, batches.finish, subject: x11, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x12, object: x13)
    name(e3, subject: x12, object: x6)
    name(e4, subject: x12, object: x14)
    not [x15: test run]
      of(x15, x3)
      keep(e5, subject: x12, object: x15)
```

## r510
From: i1734 r510.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task cites no item in the batch and the kept change touches a Python file and the Python file adds a finding of an analysis tool and the workspace of the task holds a settings file that holds a layout rule and a test reads the Python file and the test breaks, if a session finishes the task with the batch, then the batches service shall refuse the request, name the kept change, the `kept change citing no item` reason, the finding, the Python file and the `Python file adding a finding` reason and keep no test run of the task.
shall [x14: service the batches service (constant), x15: request "the request the trigger makes" (indexical), x16: reason `kept change citing no item` (parameter), x17: reason `Python file adding a finding` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x6: Python file, x7: finding, x8: analysis tool, x9: workspace, x10: settings file, x11: layout rule, x12: test]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x3)
    not [x5: item]
      in(x5, x2)
      cite(subject: x4, object: x5)
    touch(subject: x4, object: x6)
    of(x7, x8)
    add#2(subject: x6, object: x7)
    of(x9, x3)
    in(x11, x10)
    in(x10, x9)
    read#3(subject: x12, object: x6)
    break#2(subject: x12)
  if [x13: session]
    request(e1, batches.finish, subject: x13, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x14, object: x15)
    name(e3, subject: x14, object: x4)
    name(e4, subject: x14, object: x16)
    name(e5, subject: x14, object: x7)
    name(e6, subject: x14, object: x6)
    name(e7, subject: x14, object: x17)
    not [x18: test run]
      of(x18, x3)
      keep(e8, subject: x14, object: x18)
```

## r511
Retires: r340. From: i1736 r511.

```reading
If the batches service refuses the request to submit a batch, then the batches service shall keep a refused submit of the batch that has a reason and keep no review brief for the head of the batch.
shall [x1: service the batches service (constant)]
  if [x2: request, x3: batch]
    request(x2, batches.submit, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x4: refused submit, x5: reason]
    of(x4, x3)
    of(x5, x4)
    keep(e2, subject: x1, object: x4)
    not [x6: review brief, x7: head]
      of(x7, x3)
      for(x6, x7)
      keep(e3, subject: x1, object: x6)
```

## r512
Retires: r283. From: i1736 r512.

```reading
While a batch is `in-review` and the batch has a head, when the driver briefs the batch, the batches service shall keep a review folder of the batch that holds a review brief for the head, keep no lint check in the review brief and return the review brief.
shall [x3: agent the driver (constant), x4: service the batches service (constant)]
  while [x1: batch, x2: head]
    status(x1) = `in-review`
    of(x2, x1)
  when
    request(e1, batches.brief, subject: x3, object: x1)
  response [x5: review folder, x6: review brief]
    of(x5, x1)
    for(x6, x2)
    in(x6, x5)
    keep(e2, subject: x4, object: x5)
    not [x7: lint check]
      in(x7, x6)
      keep(e3, subject: x4, object: x7)
    return(e4, subject: x4, object: x6)
```

## r513
From: i1737 r513.

```reading
While a batch is `awaiting-merge` and no batch is `building` and no batch is `in-review`, when the person opens another batch, the batches service shall set the status of the batch to `building`.
shall [x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `awaiting-merge`
    not [x2: batch]
      status(x2) = `building`
    not [x3: batch]
      status(x3) = `in-review`
  when [x5: batch]
    distinct(x5, x1)
    request(e1, batches.open, subject: x4, object: x5)
  response
    initiates(e2, subject: x6, status(x5) = `building`)
```

## r514
From: i1737 r514.

```reading
While a batch is `building`, if the person opens another batch, then the batches service shall refuse the request and name a batch whose status is `building` and the `batch being built` reason.
shall [x2: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x7: reason `batch being built` (parameter)]
  while [x1: batch]
    status(x1) = `building`
  if [x3: batch]
    distinct(x3, x1)
    request(e1, batches.open, subject: x2, object: x3)
  response [x6: batch]
    refuse(e2, subject: x4, object: x5)
    status(x6) = `building`
    name(e3, subject: x4, object: x6)
    name(e4, subject: x4, object: x7)
```

## r515
From: i1737 r515.

```reading
While a batch is `in-review`, if the person opens another batch, then the batches service shall refuse the request and name a batch whose status is `in-review` and the `batch in review` reason.
shall [x2: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x7: reason `batch in review` (parameter)]
  while [x1: batch]
    status(x1) = `in-review`
  if [x3: batch]
    distinct(x3, x1)
    request(e1, batches.open, subject: x2, object: x3)
  response [x6: batch]
    refuse(e2, subject: x4, object: x5)
    status(x6) = `in-review`
    name(e3, subject: x4, object: x6)
    name(e4, subject: x4, object: x7)
```

## r519
Retires: r516. From: i1761 r519.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a scenario of the item succeeds in the workspace of the task and the workspace of the task holds a capability and a requirement of the capability violates `v_s3` and another item in the batch holds the requirement, when a session finishes the task, the batches service shall set the status of the task to `done`.
shall [x8: rule `v_s3` (parameter), x11: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: scenario, x5: workspace, x6: capability, x7: requirement, x9: item]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x1)
    of(x5, x3)
    succeed(subject: x4, in: x5)
    in(x6, x5)
    of(x7, x6)
    violate(subject: x7, object: x8)
    distinct(x9, x1)
    in(x9, x2)
    in(x7, x9)
  when [x10: session]
    request(e1, batches.finish, subject: x10, object: x3)
  response
    initiates(e2, subject: x11, status(x3) = `done`)
```

## r520
Retires: r517. From: i1761 r520.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and the workspace of the task holds a capability and a requirement of the capability violates `v_s3` and the item holds the requirement, if a session finishes the task, then the batches service shall refuse the request and name the requirement, `v_s3` and the `specification violating a rule` reason.
shall [x7: rule `v_s3` (parameter), x9: service the batches service (constant), x10: request "the request the trigger makes" (indexical), x11: reason `specification violating a rule` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: workspace, x5: capability, x6: requirement]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x3)
    in(x5, x4)
    of(x6, x5)
    violate(subject: x6, object: x7)
    in(x6, x1)
  if [x8: session]
    request(e1, batches.finish, subject: x8, object: x3)
  response
    refuse(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x6)
    name(e4, subject: x9, object: x7)
    name(e5, subject: x9, object: x11)
```

## r521
From: i1768 r521.

```reading
While a task of an item is `running` and an audit check breaks in the workspace of the task, if a session finishes the task, then the batches service shall refuse the request and name the audit check and the `audit check breaking` reason.
shall [x6: service the batches service (constant), x7: request "the request the trigger makes" (indexical), x8: reason `audit check breaking` (parameter)]
  while [x1: task, x2: item, x3: audit check, x4: workspace]
    of(x1, x2)
    status(x1) = `running`
    of(x4, x1)
    break(subject: x3, in: x4)
  if [x5: session]
    request(e1, batches.finish, subject: x5, object: x1)
  response
    refuse(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
    name(e4, subject: x6, object: x8)
```

## r522
From: i1768 r522.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `audit check breaking` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "audit check breaking")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r523
From: i1769 r523.

```reading
While an item is `ready` and a requirement group has a requirement of a capability, if the person opens a batch, then the batches service shall refuse the request and name the capability.
shall [x5: agent the person (constant), x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical)]
  while [x1: item, x2: requirement group, x3: requirement, x4: capability]
    status(x1) = `ready`
    of(x3, x4)
    of(x3, x2)
  if [x6: batch]
    request(e1, batches.open, subject: x5, object: x6)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
```

## r524
Retires: r375. From: i1779 r524.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task joins a requirement, if a session finishes the task with the batch, then the batches service shall refuse the request and name the kept change and the `kept change joining a requirement` reason.
shall [x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical), x9: reason `kept change joining a requirement` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: requirement]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    status(x3) = `running`
    of(x4, x3)
    join(subject: x4, object: x5)
  if [x6: session]
    request(e1, batches.finish, subject: x6, object: x3)
    param(e1, batch, x2)
  response
    refuse(e2, subject: x7, object: x8)
    name(e3, subject: x7, object: x4)
    name(e4, subject: x7, object: x9)
```

## r525
Retires: r377. From: i1779 r525.

```reading
While an item is `ready` and the item does not meet the readiness bar and the item holds a requirement that joins an operation that has no graph declaration, when the person opens a batch, the batches service shall reopen the item and name the requirement and the operation.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x6: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item, x3: requirement, x4: operation]
    status(x1) = `ready`
    not
      meet(subject: x1, object: x2)
    not [x5: graph declaration]
      of(x5, x4)
    join#3(subject: x3, object: x4)
    in(x3, x1)
  when [x7: batch]
    request(e1, batches.open, subject: x6, object: x7)
  response
    request(e2, backlog.reopen, subject: x8, object: x1)
    name(e3, subject: x8, object: x3)
    name(e4, subject: x8, object: x4)
```

## r526
Retires: r518. From: i1779 r526.

```reading
While a task of an item is `running` and the specification of the workspace of the task holds a violation of a rule and the cause of the violation is not `requirement of another item`, if a session finishes the task, then the batches service shall refuse the request and name the rule, the violation detail of the violation and the `specification violating a rule` reason.
shall [x8: service the batches service (constant), x9: request "the request the trigger makes" (indexical), x11: reason `specification violating a rule` (parameter)]
  while [x1: task, x2: item, x3: workspace, x4: specification, x5: violation, x6: rule]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x1)
    of(x4, x3)
    of(x5, x6)
    in(x5, x4)
    not
      cause(x5) = `requirement of another item`
  if [x7: session]
    request(e1, batches.finish, subject: x7, object: x1)
  response [x10: violation detail]
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x6)
    of(x10, x5)
    name(e4, subject: x8, object: x10)
    name(e5, subject: x8, object: x11)
```

## r527
From: i1800 r527.

```reading
While a later item is in no epic and the later item is `ready` and the later item meets the readiness bar and the later item has no dependency on an item whose status is not `delivered` and the later item does not exceed the review limit and the go-ahead of the later item is `granted` and an epic holds an item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted` and the epic holds another item that follows the item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted` and the later item follows the item, when the person opens a batch, the batches service shall keep a task of the item that follows a task of the later item.
shall [x3: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x6: agent the review limit (constant), x14: agent the person (constant), x16: service the batches service (constant)]
  while [x1: later item, x7: epic, x8: item, x11: item]
    not [x2: epic]
      in(x1, x2)
    status(x1) = `ready`
    meet(subject: x1, object: x3)
    not [x4: dependency, x5: item]
      not
        status(x5) = `delivered`
      on(x4, x5)
      of(x4, x1)
    not
      exceed#6(subject: x1, object: x6)
    go-ahead(x1) = `granted`
    in(x8, x7)
    status(x8) = `ready`
    meet(subject: x8, object: x3)
    not [x9: dependency, x10: item]
      not
        status(x10) = `delivered`
      on(x9, x10)
      of(x9, x8)
    not
      exceed#6(subject: x8, object: x6)
    go-ahead(x8) = `granted`
    distinct(x11, x8)
    follow#6(subject: x11, object: x8)
    in(x11, x7)
    status(x11) = `ready`
    meet(subject: x11, object: x3)
    not [x12: dependency, x13: item]
      not
        status(x13) = `delivered`
      on(x12, x13)
      of(x12, x11)
    not
      exceed#6(subject: x11, object: x6)
    go-ahead(x11) = `granted`
    follow#6(subject: x1, object: x11)
  when [x15: batch]
    request(e1, batches.open, subject: x14, object: x15)
  response [x17: task, x18: task]
    of(x17, x11)
    of(x18, x1)
    follow#2(subject: x17, object: x18)
    keep(e2, subject: x16, object: x17)
```

## r528
From: i1800 r528.

```reading
While a later item is in an epic and the later item follows no item in the epic and the later item is `ready` and the later item meets the readiness bar and the later item has no dependency on an item whose status is not `delivered` and the later item does not exceed the review limit and the go-ahead of the later item is `granted` and another epic holds an item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted` and the epic holds another item that follows the item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the go-ahead of the item is `granted` and the later item follows the item, when the person opens a batch, the batches service shall keep a task of the item that follows a task of the later item.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x7: agent the review limit (constant), x15: agent the person (constant), x17: service the batches service (constant)]
  while [x1: later item, x2: epic, x8: epic, x9: item, x12: item]
    in(x1, x2)
    not [x3: item]
      in(x3, x2)
      follow#6(subject: x1, object: x3)
    status(x1) = `ready`
    meet(subject: x1, object: x4)
    not [x5: dependency, x6: item]
      not
        status(x6) = `delivered`
      on(x5, x6)
      of(x5, x1)
    not
      exceed#6(subject: x1, object: x7)
    go-ahead(x1) = `granted`
    distinct(x8, x2)
    in(x9, x8)
    status(x9) = `ready`
    meet(subject: x9, object: x4)
    not [x10: dependency, x11: item]
      not
        status(x11) = `delivered`
      on(x10, x11)
      of(x10, x9)
    not
      exceed#6(subject: x9, object: x7)
    go-ahead(x9) = `granted`
    distinct(x12, x9)
    follow#6(subject: x12, object: x9)
    in(x12, x8)
    status(x12) = `ready`
    meet(subject: x12, object: x4)
    not [x13: dependency, x14: item]
      not
        status(x14) = `delivered`
      on(x13, x14)
      of(x13, x12)
    not
      exceed#6(subject: x12, object: x7)
    go-ahead(x12) = `granted`
    follow#6(subject: x1, object: x12)
  when [x16: batch]
    request(e1, batches.open, subject: x15, object: x16)
  response [x18: task, x19: task]
    of(x18, x12)
    of(x19, x1)
    follow#2(subject: x18, object: x19)
    keep(e2, subject: x17, object: x18)
```

## r529
From: i1800 r529.

```reading
While a later item is in no epic and the later item is `ready` and the later item meets the readiness bar and the later item has no dependency on an item whose status is not `delivered` and the later item does not exceed the review limit and the go-ahead of the later item is `granted` and an epic holds a prerequisite and the prerequisite is `ready` and the prerequisite meets the readiness bar and the prerequisite has no dependency on an item whose status is not `delivered` and the prerequisite does not exceed the review limit and the go-ahead of the prerequisite is `granted` and the epic holds an item that has a dependency on the prerequisite and the item follows the prerequisite and the item is `ready` and the item meets the readiness bar and the item does not exceed the review limit and the go-ahead of the item is `granted` and the later item follows the item, when the person opens a batch, the batches service shall keep a task of the item that follows a task of the later item.
shall [x3: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x6: agent the review limit (constant), x13: agent the person (constant), x15: service the batches service (constant)]
  while [x1: later item, x7: epic, x8: prerequisite, x11: item, x12: dependency]
    not [x2: epic]
      in(x1, x2)
    status(x1) = `ready`
    meet(subject: x1, object: x3)
    not [x4: dependency, x5: item]
      not
        status(x5) = `delivered`
      on(x4, x5)
      of(x4, x1)
    not
      exceed#6(subject: x1, object: x6)
    go-ahead(x1) = `granted`
    in(x8, x7)
    status(x8) = `ready`
    meet(subject: x8, object: x3)
    not [x9: dependency, x10: item]
      not
        status(x10) = `delivered`
      on(x9, x10)
      of(x9, x8)
    not
      exceed#6(subject: x8, object: x6)
    go-ahead(x8) = `granted`
    on(x12, x8)
    of(x12, x11)
    in(x11, x7)
    follow#6(subject: x11, object: x8)
    status(x11) = `ready`
    meet(subject: x11, object: x3)
    not
      exceed#6(subject: x11, object: x6)
    go-ahead(x11) = `granted`
    follow#6(subject: x1, object: x11)
  when [x14: batch]
    request(e1, batches.open, subject: x13, object: x14)
  response [x16: task, x17: task]
    of(x16, x11)
    of(x17, x1)
    follow#2(subject: x16, object: x17)
    keep(e2, subject: x15, object: x16)
```

## r530
From: b893 r530.

```reading
While a task of a batch is `running` and the feature generator of the workspace of the task rewrites a feature, when a session finishes the task, the batches service shall keep a kept change of the batch that touches the feature.
shall [x7: service the batches service (constant)]
  while [x1: task, x2: batch, x3: workspace, x4: feature generator, x5: feature]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x1)
    of(x4, x3)
    rewrite(subject: x4, object: x5)
  when [x6: session]
    request(e1, batches.finish, subject: x6, object: x1)
  response [x8: kept change]
    of(x8, x2)
    touch(subject: x8, object: x5)
    keep(e2, subject: x7, object: x8)
```

## r531
From: b893 r531.

```reading
While a task of a batch is `running` and the feature generator of the workspace of the task rewrites no feature, when a session finishes the task, the batches service shall change no feature that the workspace holds.
shall [x7: service the batches service (constant)]
  while [x1: task, x2: batch, x3: workspace, x4: feature generator]
    of(x1, x2)
    status(x1) = `running`
    of(x3, x1)
    of(x4, x3)
    not [x5: feature]
      rewrite(subject: x4, object: x5)
  when [x6: session]
    request(e1, batches.finish, subject: x6, object: x1)
  response
    not [x8: feature]
      in(x8, x3)
      change(e2, subject: x7, object: x8)
```

## r532
From: b893 r532.

```reading
While the feature generator of a workspace of a batch rewrites a feature, when the driver submits the batch, the batches service shall keep one kept change of the batch that touches the feature.
shall [x5: agent the driver (constant), x6: service the batches service (constant)]
  while [x1: workspace, x2: batch, x3: feature generator, x4: feature]
    of(x1, x2)
    of(x3, x1)
    rewrite(subject: x3, object: x4)
  when
    request(e1, batches.submit, subject: x5, object: x2)
  response
    count exactly 1 [x7: kept change]
      of(x7, x2)
      touch(subject: x7, object: x4)
      scope
        keep(e2, subject: x6, object: x7)
```

## r533
From: b893 r533.

```reading
While the feature generator of a workspace of a batch rewrites no feature, when the driver submits the batch, the batches service shall change no feature that the workspace holds.
shall [x5: agent the driver (constant), x6: service the batches service (constant)]
  while [x1: workspace, x2: batch, x3: feature generator]
    of(x1, x2)
    of(x3, x1)
    not [x4: feature]
      rewrite(subject: x3, object: x4)
  when
    request(e1, batches.submit, subject: x5, object: x2)
  response
    not [x7: feature]
      in(x7, x1)
      change(e2, subject: x6, object: x7)
```

## r534
From: b1196 r534.

```reading
While a test run of a task of a batch selects a test and the test breaks, if the batches service refuses the request to finish the task with the `breaking scenario` reason, then the batches service shall keep a test failure of the batch that has the test, set the batch operation of the test failure to `finish` and keep the error line of the test failure and the kept change of the test failure.
shall [x5: service the batches service (constant)]
  while [x1: test run, x2: task, x3: batch, x4: test]
    of(x2, x3)
    of(x1, x2)
    select(subject: x1, object: x4)
    break#2(subject: x4)
  if [x6: request]
    request(x6, batches.finish, object: x2)
    refuse(e1, subject: x5, object: x6)
    reason(x6, "breaking scenario")
  response [x7: test failure, x8: error line, x9: kept change]
    of(x7, x3)
    of(x4, x7)
    keep(e2, subject: x5, object: x7)
    initiates(e3, subject: x5, batch operation(x7) = `finish`)
    of(x8, x7)
    keep(e4, subject: x5, object: x8)
    of(x9, x7)
    keep(e5, subject: x5, object: x9)
```

## r535
From: b1196 r535.

```reading
While a batch has a test failure, when the batches service completes the request to finish a task of the batch, the batches service shall keep the test failure.
shall [x3: service the batches service (constant)]
  while [x1: batch, x2: test failure]
    of(x2, x1)
  when [x4: request, x5: task]
    of(x5, x1)
    request(x4, batches.finish, object: x5)
    complete(e1, subject: x3, object: x4)
  response
    keep(e2, subject: x3, object: x2)
```

## r536
From: i1815 r536.

```reading
When the settlers service completes the request to settle an open question on a task and returns an answer, the driver shall repair the task with the answer.
shall [x1: service the settlers service (constant), x6: agent the driver (constant)]
  when [x2: request, x3: open question, x4: task, x5: answer]
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x5)
  response
    request(e2, implementers.repair, subject: x6, object: x4)
    param(e2, answer, x5)
```

## r537
From: i1820 r537.

```reading
When the settlers service completes the request to settle an open question on a review finding and returns an answer, the driver shall correct the review finding with the answer.
shall [x1: service the settlers service (constant), x6: agent the driver (constant)]
  when [x2: request, x3: open question, x4: review finding, x5: answer]
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x5)
  response
    request(e2, implementers.correct, subject: x6, object: x4)
    param(e2, answer, x5)
```

## r538
From: i1815 r538.

```reading
If the settlers service refuses the request to settle an open question on a task of an item with a prior change, then the driver shall park the item with the open question and name the prior change.
shall [x1: service the settlers service (constant), x7: agent the driver (constant)]
  if [x2: request, x3: open question, x4: task, x5: item, x6: prior change]
    of(x4, x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    result(x2, x6)
  response
    request(e2, batches.park, subject: x7, object: x5)
    param(e2, question, x3)
    name(e3, subject: x7, object: x6)
```

## r539
From: i1820 r539.

```reading
If the settlers service refuses the request to settle an open question on a review finding that cites an item with a prior change, then the driver shall park the item with the open question and name the prior change.
shall [x1: service the settlers service (constant), x7: agent the driver (constant)]
  if [x2: request, x3: open question, x4: review finding, x5: item, x6: prior change]
    cite#2(subject: x4, object: x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    result(x2, x6)
  response
    request(e2, batches.park, subject: x7, object: x5)
    param(e2, question, x3)
    name(e3, subject: x7, object: x6)
```

## r540
From: i1815 r540.

```reading
If the settlers service refuses the request to settle an open question on a task of an item with the `answer for the person to give` reason, then the driver shall park the item with the open question and name the `answer for the person to give` reason.
shall [x1: service the settlers service (constant), x6: agent the driver (constant), x7: reason `answer for the person to give` (parameter)]
  if [x2: request, x3: open question, x4: task, x5: item]
    of(x4, x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "answer for the person to give")
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
    name(e3, subject: x6, object: x7)
```

## r541
From: i1820 r541.

```reading
If the settlers service refuses the request to settle an open question on a review finding that cites an item with the `answer for the person to give` reason, then the driver shall park the item with the open question and name the `answer for the person to give` reason.
shall [x1: service the settlers service (constant), x6: agent the driver (constant), x7: reason `answer for the person to give` (parameter)]
  if [x2: request, x3: open question, x4: review finding, x5: item]
    cite#2(subject: x4, object: x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "answer for the person to give")
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
    name(e3, subject: x6, object: x7)
```

## r542
From: i1815 r542.

```reading
If the settlers service fails the request to settle an open question on a task of an item, then the driver shall park the item with the open question.
shall [x1: service the settlers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: open question, x4: task, x5: item]
    of(x4, x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    fail(e1, subject: x1, object: x2)
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
```

## r543
From: i1820 r543.

```reading
If the settlers service fails the request to settle an open question on a review finding that cites an item, then the driver shall park the item with the open question.
shall [x1: service the settlers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: open question, x4: review finding, x5: item]
    cite#2(subject: x4, object: x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    fail(e1, subject: x1, object: x2)
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
```

## r544
From: i1815 r544.

```reading
When the settlers service completes the request to settle an open question on a task of an item and returns an answer, the batches service shall keep the open question on the item, keep the answer on the item and keep the task that has the answer.
shall [x1: service the settlers service (constant), x7: service the batches service (constant)]
  when [x2: request, x3: open question, x4: task, x5: item, x6: answer]
    of(x4, x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    complete(e1, subject: x1, object: x2)
    result(x2, x6)
  response
    on(x3, x5)
    keep(e2, subject: x7, object: x3)
    on(x6, x5)
    keep(e3, subject: x7, object: x6)
    of(x6, x4)
    keep(e4, subject: x7, object: x4)
```

## r545
From: i1820 r545.

```reading
While a batch has a task of an item and a review finding on the proposed change of the batch cites the item, when the settlers service completes the request to settle an open question on the review finding and returns an answer, the batches service shall keep the open question on the item, keep the answer on the item and keep the task that has the answer.
shall [x6: service the settlers service (constant), x10: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: review finding, x5: proposed change]
    of(x2, x3)
    of(x2, x1)
    of(x5, x1)
    on(x4, x5)
    cite#2(subject: x4, object: x3)
  when [x7: request, x8: open question, x9: answer]
    on(x8, x4)
    request(x7, settlers.settle, object: x8)
    complete(e1, subject: x6, object: x7)
    result(x7, x9)
  response
    on(x8, x3)
    keep(e2, subject: x10, object: x8)
    on(x9, x3)
    keep(e3, subject: x10, object: x9)
    of(x9, x2)
    keep(e4, subject: x10, object: x2)
```

## r546
From: i1815 r546.

```reading
When the settlers service changes an item in a batch, the settlers service shall amend the item.
shall [x1: service the settlers service (constant)]
  when [x2: item, x3: batch]
    in(x2, x3)
    change(e1, subject: x1, object: x2)
  response
    request(e2, batches.amend, subject: x1, object: x2)
```

## r547
From: i1815 r547.

```reading
When the driver settles an open question on a task of an item, the settlers service shall change no item that does not have the task and change no specification and no file in the workspace of the task.
shall [x1: agent the driver (constant), x5: service the settlers service (constant)]
  when [x2: open question, x3: task, x4: item]
    of(x3, x4)
    on(x2, x3)
    request(e1, settlers.settle, subject: x1, object: x2)
  response
    not [x6: item]
      not
        of(x3, x6)
      change(e2, subject: x5, object: x6)
    not [x7: specification]
      change(e3, subject: x5, object: x7)
    not [x8: file, x9: workspace]
      of(x9, x3)
      in(x8, x9)
      change(e4, subject: x5, object: x8)
```

## r548
Retires: r330. From: i1815 r548.

```reading
While a task of an item has no answer, if the implementers service refuses the request to build the task with an open question, then the driver shall settle the open question.
shall [x4: service the implementers service (constant), x7: agent the driver (constant)]
  while [x1: task, x2: item]
    of(x1, x2)
    not [x3: answer]
      of(x3, x1)
  if [x5: request, x6: open question]
    request(x5, implementers.build, object: x1)
    refuse(e1, subject: x4, object: x5)
    result(x5, x6)
  response
    request(e2, settlers.settle, subject: x7, object: x6)
```

## r549
Retires: r331. From: i1815 r549.

```reading
While a task of an item has no answer, if the implementers service refuses the request to repair the task with an open question, then the driver shall settle the open question.
shall [x4: service the implementers service (constant), x7: agent the driver (constant)]
  while [x1: task, x2: item]
    of(x1, x2)
    not [x3: answer]
      of(x3, x1)
  if [x5: request, x6: open question]
    request(x5, implementers.repair, object: x1)
    refuse(e1, subject: x4, object: x5)
    result(x5, x6)
  response
    request(e2, settlers.settle, subject: x7, object: x6)
```

## r550
From: i1815 r550.

```reading
While a task of an item has an answer, if the implementers service refuses the request to build the task with an open question, then the driver shall park the item with the open question.
shall [x4: service the implementers service (constant), x7: agent the driver (constant)]
  while [x1: task, x2: item, x3: answer]
    of(x1, x2)
    of(x3, x1)
  if [x5: request, x6: open question]
    request(x5, implementers.build, object: x1)
    refuse(e1, subject: x4, object: x5)
    result(x5, x6)
  response
    request(e2, batches.park, subject: x7, object: x2)
    param(e2, question, x6)
```

## r551
From: i1815 r551.

```reading
While a task of an item has an answer, if the implementers service refuses the request to repair the task with an open question, then the driver shall park the item with the open question.
shall [x4: service the implementers service (constant), x7: agent the driver (constant)]
  while [x1: task, x2: item, x3: answer]
    of(x1, x2)
    of(x3, x1)
  if [x5: request, x6: open question]
    request(x5, implementers.repair, object: x1)
    refuse(e1, subject: x4, object: x5)
    result(x5, x6)
  response
    request(e2, batches.park, subject: x7, object: x2)
    param(e2, question, x6)
```

## r552
Retires: r295. From: i1838 r552.

```reading
While an item in a batch is `in-batch` and a task of the item has a changelog entry, when the driver submits the batch, the batches service shall keep a changelog that holds the changelog entry and keep no changelog entry of a task of the batch.
shall [x5: agent the driver (constant), x6: service the batches service (constant)]
  while [x1: item, x2: batch, x3: task, x4: changelog entry]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x1)
    of(x4, x3)
  when
    request(e1, batches.submit, subject: x5, object: x2)
  response [x7: changelog]
    in(x4, x7)
    keep(e2, subject: x6, object: x7)
    not [x8: changelog entry, x9: task]
      of(x9, x2)
      of(x8, x9)
      keep(e3, subject: x6, object: x8)
```

## r553
Retires: r385. From: i1838 r553.

```reading
While an item in a batch is `in-batch` and a workspace of the batch holds a changelog that holds the changelog entry of a task of the item and a kept change of the task that the workspace does not hold touches the changelog entry, when the driver submits the batch, the batches service shall keep the kept change and a changelog that holds the changelog entry and keep no changelog entry of a task of the batch.
shall [x8: agent the driver (constant), x9: service the batches service (constant)]
  while [x1: item, x2: batch, x3: workspace, x4: changelog, x5: task, x6: changelog entry, x7: kept change]
    in(x1, x2)
    status(x1) = `in-batch`
    of(x3, x2)
    of(x5, x1)
    of(x6, x5)
    in(x6, x4)
    in(x4, x3)
    of(x7, x5)
    not
      in(x7, x3)
    touch(subject: x7, object: x6)
  when
    request(e1, batches.submit, subject: x8, object: x2)
  response [x10: changelog]
    keep(e2, subject: x9, object: x7)
    in(x6, x10)
    keep(e3, subject: x9, object: x10)
    not [x11: changelog entry, x12: task]
      of(x12, x2)
      of(x11, x12)
      keep(e4, subject: x9, object: x11)
```

## r554
From: i1820 r554.

```reading
While an item has a task, when the driver settles an open question on a review finding that cites the item, the settlers service shall change no item that does not have the task and change no specification and no file in the workspace of the task.
shall [x3: agent the driver (constant), x6: service the settlers service (constant)]
  while [x1: item, x2: task]
    of(x2, x1)
  when [x4: open question, x5: review finding]
    cite#2(subject: x5, object: x1)
    on(x4, x5)
    request(e1, settlers.settle, subject: x3, object: x4)
  response
    not [x7: item]
      not
        of(x2, x7)
      change(e2, subject: x6, object: x7)
    not [x8: specification]
      change(e3, subject: x6, object: x8)
    not [x9: file, x10: workspace]
      of(x10, x2)
      in(x9, x10)
      change(e4, subject: x6, object: x9)
```

## r555
Retires: r269. From: i1820 r555.

```reading
While a batch has a task of an item and the task is `done` and a review finding on the proposed change of the batch cites the item, when the implementers service completes the request to correct the review finding, the driver shall submit the batch.
shall [x6: service the implementers service (constant), x8: agent the driver (constant)]
  while [x1: batch, x2: task, x3: item, x4: review finding, x5: proposed change]
    of(x2, x3)
    of(x2, x1)
    status(x2) = `done`
    of(x5, x1)
    on(x4, x5)
    cite#2(subject: x4, object: x3)
  when [x7: request]
    request(x7, implementers.correct, object: x4)
    complete(e1, subject: x6, object: x7)
  response
    request(e2, batches.submit, subject: x8, object: x1)
```

## r557
Retires: r332. From: i1820 r557.

```reading
While a batch has a task of an item and the task has no answer and a review finding on the proposed change of the batch cites the item, if the implementers service refuses the request to correct the review finding with an open question, then the driver shall settle the open question.
shall [x7: service the implementers service (constant), x10: agent the driver (constant)]
  while [x1: batch, x2: task, x3: item, x5: review finding, x6: proposed change]
    of(x2, x3)
    of(x2, x1)
    not [x4: answer]
      of(x4, x2)
    of(x6, x1)
    on(x5, x6)
    cite#2(subject: x5, object: x3)
  if [x8: request, x9: open question]
    request(x8, implementers.correct, object: x5)
    refuse(e1, subject: x7, object: x8)
    result(x8, x9)
  response
    request(e2, settlers.settle, subject: x10, object: x9)
```

## r558
From: i1820 r558.

```reading
While a batch has a task of an item and the task has an answer and a review finding on the proposed change of the batch cites the item, if the implementers service refuses the request to correct the review finding with an open question, then the driver shall park the item with the open question.
shall [x7: service the implementers service (constant), x10: agent the driver (constant)]
  while [x1: batch, x2: task, x3: item, x4: answer, x5: review finding, x6: proposed change]
    of(x2, x3)
    of(x2, x1)
    of(x4, x2)
    of(x6, x1)
    on(x5, x6)
    cite#2(subject: x5, object: x3)
  if [x8: request, x9: open question]
    request(x8, implementers.correct, object: x5)
    refuse(e1, subject: x7, object: x8)
    result(x8, x9)
  response
    request(e2, batches.park, subject: x10, object: x3)
    param(e2, question, x9)
```

## r559
From: i1834 r559.

```reading
While a prerequisite in a batch is `in-batch` and an item in the batch has a dependency on the prerequisite and the item is `in-batch` and a task of the item is `done`, when the person amends the prerequisite, the batches service shall set the status of the task to `running` and keep a reopened task of the item that waits for the prerequisite.
shall [x6: agent the person (constant), x7: service the batches service (constant)]
  while [x1: prerequisite, x2: batch, x3: item, x4: dependency, x5: task]
    in(x1, x2)
    status(x1) = `in-batch`
    in(x3, x2)
    on(x4, x1)
    of(x4, x3)
    status(x3) = `in-batch`
    of(x5, x3)
    status(x5) = `done`
  when
    request(e1, batches.amend, subject: x6, object: x1)
  response [x8: reopened task]
    initiates(e2, subject: x7, status(x5) = `running`)
    of(x8, x3)
    wait for(subject: x8, object: x1)
    keep(e3, subject: x7, object: x8)
```

## r560
From: i1834 r560.

```reading
While a reopened task of an item in a batch is `running` and the reopened task waits for a prerequisite, when the batches service completes the request to finish a task of the prerequisite, the driver shall finish the reopened task.
shall [x5: service the batches service (constant), x8: agent the driver (constant)]
  while [x1: reopened task, x2: item, x3: batch, x4: prerequisite]
    in(x2, x3)
    of(x1, x2)
    status(x1) = `running`
    wait for(subject: x1, object: x4)
  when [x6: request, x7: task]
    of(x7, x4)
    request(x6, batches.finish, object: x7)
    complete(e1, subject: x5, object: x6)
  response
    request(e2, batches.finish, subject: x8, object: x1)
```

## r561
From: i1834 r561.

```reading
While a prerequisite in a batch is `in-batch` and an item in the batch has a dependency on the prerequisite and the item is `in-batch` and the workspace of a task of the item holds an uncommitted change, if the person amends the prerequisite, then the batches service shall refuse the request, name the item and change nothing.
shall [x8: agent the person (constant), x9: service the batches service (constant), x10: request "the request the trigger makes" (indexical)]
  while [x1: prerequisite, x2: batch, x3: item, x4: dependency, x5: task, x6: workspace, x7: uncommitted change]
    in(x1, x2)
    status(x1) = `in-batch`
    in(x3, x2)
    on(x4, x1)
    of(x4, x3)
    status(x3) = `in-batch`
    of(x5, x3)
    of(x6, x5)
    in(x7, x6)
  if
    request(e1, batches.amend, subject: x8, object: x1)
  response
    refuse(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x3)
    not [x11: thing]
      change(e4, subject: x9, object: x11)
```

## r562
From: i1834 r562.

```reading
If the batches service refuses the request to amend an item with the `uncommitted change in a dependent workspace` reason, then the settlers service shall refuse the request to settle an open question on a task of the item and name the `uncommitted change in a dependent workspace` reason.
shall [x1: service the batches service (constant), x4: service the settlers service (constant), x8: reason `uncommitted change in a dependent workspace` (parameter)]
  if [x2: request, x3: item]
    request(x2, batches.amend, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "uncommitted change in a dependent workspace")
  response [x5: request, x6: open question, x7: task]
    of(x7, x3)
    on(x6, x7)
    request(x5, settlers.settle, object: x6)
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x8)
```

## r563
From: i1834 r563.

```reading
If the settlers service refuses the request to settle an open question on a task of an item with the `uncommitted change in a dependent workspace` reason, then the driver shall park the item with the open question and name the `uncommitted change in a dependent workspace` reason.
shall [x1: service the settlers service (constant), x6: agent the driver (constant), x7: reason `uncommitted change in a dependent workspace` (parameter)]
  if [x2: request, x3: open question, x4: task, x5: item]
    of(x4, x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "uncommitted change in a dependent workspace")
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
    name(e3, subject: x6, object: x7)
```

## r564
From: i1834 r564.

```reading
If the settlers service refuses the request to settle an open question on a task of an item with the `settler ending with no outcome` reason, then the driver shall park the item with the open question.
shall [x1: service the settlers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: open question, x4: task, x5: item]
    of(x4, x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "settler ending with no outcome")
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
```

## r565
From: i1834 r565.

```reading
If the settlers service refuses the request to settle an open question on a task of an item with the `refusal with no reason` reason, then the driver shall park the item with the open question.
shall [x1: service the settlers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: open question, x4: task, x5: item]
    of(x4, x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "refusal with no reason")
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
```

## r566
From: i1840 r566.

```reading
While a batch has at most two refused submits and no scenario breaks in the workspace of the batch and an item in the batch is `in-batch` and a kept change of a task of the item touches a file and a context check watches the file and a test of the context check breaks, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall repair the task with the file and the test and the batch brief of the batch.
shall [x11: service the batches service (constant), x13: agent the driver (constant)]
  while [x1: batch, x5: item, x6: kept change, x7: task, x8: file, x9: context check, x10: test]
    count at most 2 [x2: refused submit]
      scope
        of(x2, x1)
    not [x3: scenario, x4: workspace]
      of(x4, x1)
      break#2(subject: x3, in: x4)
    in(x5, x1)
    status(x5) = `in-batch`
    of(x7, x5)
    of(x6, x7)
    touch(subject: x6, object: x8)
    watch(subject: x9, object: x8)
    of(x10, x9)
    break#2(subject: x10)
  if [x12: request]
    request(x12, batches.submit, object: x1)
    refuse(e1, subject: x11, object: x12)
    reason(x12, "breaking scenario")
  response [x14: batch brief]
    of(x14, x1)
    request(e2, implementers.repair, subject: x13, object: x7)
    param(e2, file, x8)
    param(e2, test, x10)
    param(e2, batch brief, x14)
```

## r567
From: i1840 r567.

```reading
While a batch has at least three refused submits and a refused submit of the batch has a reason and no scenario breaks in the workspace of the batch and an item in the batch is `in-batch` and a kept change of a task of the item touches a file and a context check watches the file and a test of the context check breaks, if the batches service refuses the request to submit the batch with the `breaking scenario` reason, then the driver shall park the item and name the reason.
shall [x13: service the batches service (constant), x15: agent the driver (constant)]
  while [x1: batch, x3: refused submit, x4: reason, x7: item, x8: kept change, x9: task, x10: file, x11: context check, x12: test]
    count at least 3 [x2: refused submit]
      scope
        of(x2, x1)
    of(x3, x1)
    of(x4, x3)
    not [x5: scenario, x6: workspace]
      of(x6, x1)
      break#2(subject: x5, in: x6)
    in(x7, x1)
    status(x7) = `in-batch`
    of(x9, x7)
    of(x8, x9)
    touch(subject: x8, object: x10)
    watch(subject: x11, object: x10)
    of(x12, x11)
    break#2(subject: x12)
  if [x14: request]
    request(x14, batches.submit, object: x1)
    refuse(e1, subject: x13, object: x14)
    reason(x14, "breaking scenario")
  response
    request(e2, batches.park, subject: x15, object: x7)
    name(e3, subject: x15, object: x4)
```

## r568
From: i1841 r568.

```reading
While a task of a batch has at most two refused finishes, if the batches service refuses the request to finish the task with the `kept change joining a requirement` reason, then the driver shall repair the task with the refused finishes of the task and the batch brief of the batch.
shall [x4: service the batches service (constant), x6: agent the driver (constant)]
  while [x1: task, x2: batch]
    of(x1, x2)
    count at most 2 [x3: refused finish]
      scope
        of(x3, x1)
  if [x5: request]
    request(x5, batches.finish, object: x1)
    refuse(e1, subject: x4, object: x5)
    reason(x5, "kept change joining a requirement")
  response [x7: refused finish, x8: batch brief]
    of(x7, x1)
    of(x8, x2)
    request(e2, implementers.repair, subject: x6, object: x1)
    param(e2, refused finish, x7)
    param(e2, batch brief, x8)
```

## r569
From: i1842 r569.

```reading
While a reopened task of an item in a batch is `running` and the reopened task waits for a prerequisite and the reopened task waits for no prerequisite whose status is `in-batch` that has a task whose status is not `done`, when the batches service completes the request to park the prerequisite, the driver shall finish the reopened task.
shall [x7: service the batches service (constant), x9: agent the driver (constant)]
  while [x1: reopened task, x2: item, x3: batch, x4: prerequisite]
    in(x2, x3)
    of(x1, x2)
    status(x1) = `running`
    wait for(subject: x1, object: x4)
    not [x5: prerequisite, x6: task]
      status(x5) = `in-batch`
      not
        status(x6) = `done`
      of(x6, x5)
      wait for(subject: x1, object: x5)
  when [x8: request]
    request(x8, batches.park, object: x4)
    complete(e1, subject: x7, object: x8)
  response
    request(e2, batches.finish, subject: x9, object: x1)
```

## r570
Retires: r556. From: i1842 r570.

```reading
While a batch has a task of an item and the task is `running` and a review finding on the proposed change of the batch cites the item and the review finding is `corrected` and no correction for a review finding whose status is `open` that cites the item exists, when the implementers service completes the request to correct the review finding, the driver shall finish the task.
shall [x8: service the implementers service (constant), x10: agent the driver (constant)]
  while [x1: batch, x2: task, x3: item, x4: review finding, x5: proposed change]
    of(x2, x3)
    of(x2, x1)
    status(x2) = `running`
    of(x5, x1)
    on(x4, x5)
    cite#2(subject: x4, object: x3)
    status(x4) = `corrected`
    not [x6: correction, x7: review finding]
      status(x7) = `open`
      cite#2(subject: x7, object: x3)
      for(x6, x7)
      exists(x6)
  when [x9: request]
    request(x9, implementers.correct, object: x4)
    complete(e1, subject: x8, object: x9)
  response
    request(e2, batches.finish, subject: x10, object: x2)
```

## r571
From: i1842 r571.

```reading
If the settlers service refuses the request to settle an open question on a review finding that cites an item with the `uncommitted change in a dependent workspace` reason, then the driver shall park the item with the open question and name the `uncommitted change in a dependent workspace` reason.
shall [x1: service the settlers service (constant), x6: agent the driver (constant), x7: reason `uncommitted change in a dependent workspace` (parameter)]
  if [x2: request, x3: open question, x4: review finding, x5: item]
    cite#2(subject: x4, object: x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "uncommitted change in a dependent workspace")
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
    name(e3, subject: x6, object: x7)
```

## r572
From: i1842 r572.

```reading
If the settlers service refuses the request to settle an open question on a review finding that cites an item with the `settler ending with no outcome` reason, then the driver shall park the item with the open question.
shall [x1: service the settlers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: open question, x4: review finding, x5: item]
    cite#2(subject: x4, object: x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "settler ending with no outcome")
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
```

## r573
From: i1842 r573.

```reading
If the settlers service refuses the request to settle an open question on a review finding that cites an item with the `refusal with no reason` reason, then the driver shall park the item with the open question.
shall [x1: service the settlers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: open question, x4: review finding, x5: item]
    cite#2(subject: x4, object: x5)
    on(x3, x4)
    request(x2, settlers.settle, object: x3)
    refuse(e1, subject: x1, object: x2)
    reason(x2, "refusal with no reason")
  response
    request(e2, batches.park, subject: x6, object: x5)
    param(e2, question, x3)
```

## r574
From: i1861 r574.

```reading
While an item is `ready` and the item meets the readiness bar and the item refers to a design-decision, when the person opens a batch, the batches service shall keep a batch brief that holds the design-decision.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: agent the person (constant), x6: service the batches service (constant)]
  while [x1: item, x3: design-decision]
    status(x1) = `ready`
    meet(subject: x1, object: x2)
    refer#8(subject: x1, to: x3)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response [x7: batch brief]
    in(x3, x7)
    keep(e2, subject: x6, object: x7)
```

## r575
From: i1861 r575.

```reading
While a batch is `in-review` and the batch has a head and an item in the batch is `in-batch` and the item refers to a design-decision, when the driver briefs the batch, the batches service shall keep a review brief that holds the design-decision.
shall [x5: agent the driver (constant), x6: service the batches service (constant)]
  while [x1: batch, x2: head, x3: item, x4: design-decision]
    status(x1) = `in-review`
    of(x2, x1)
    in(x3, x1)
    status(x3) = `in-batch`
    refer#8(subject: x3, to: x4)
  when
    request(e1, batches.brief, subject: x5, object: x1)
  response [x7: review brief]
    in(x4, x7)
    keep(e2, subject: x6, object: x7)
```

## r576
From: i1861 r576.

```reading
While a batch is `in-review` and the batch has a head and the tier of a design-decision is `judgement` and the status of the design-decision is `accepted` and the audience of the design-decision is `any code`, when the driver briefs the batch, the batches service shall keep a review brief that holds the summary of the design-decision.
shall [x4: agent the driver (constant), x5: service the batches service (constant)]
  while [x1: batch, x2: head, x3: design-decision]
    status(x1) = `in-review`
    of(x2, x1)
    tier(x3) = `judgement`
    status(x3) = `accepted`
    audience(x3) = `any code`
  when
    request(e1, batches.brief, subject: x4, object: x1)
  response [x6: review brief, x7: summary]
    of(x7, x3)
    in(x7, x6)
    keep(e2, subject: x5, object: x6)
```

## r577
From: i1861 r577.

```reading
While a batch is `in-review` and the batch has a head and the tier of a design-decision is `judgement` and the audience of the design-decision is not `any code` and no item in the batch refers to the design-decision, when the driver briefs the batch, the batches service shall not keep a review brief that holds the summary of the design-decision.
shall [x5: agent the driver (constant), x6: service the batches service (constant)]
  while [x1: batch, x2: head, x3: design-decision]
    status(x1) = `in-review`
    of(x2, x1)
    tier(x3) = `judgement`
    not
      audience(x3) = `any code`
    not [x4: item]
      in(x4, x1)
      refer#8(subject: x4, to: x3)
  when
    request(e1, batches.brief, subject: x5, object: x1)
  response
    not [x7: review brief, x8: summary]
      of(x8, x3)
      in(x8, x7)
      keep(e2, subject: x6, object: x7)
```

## r578
From: i1870 r578.

```reading
While a batch has a test run and the batch has an opening time and the batch shares a number with another batch, when the person merges the proposed change of the batch, the batches service shall return the batch summary of the batch, not return the duration of the test run and not return the opening time.
shall [x5: agent the person (constant), x7: service the batches service (constant)]
  while [x1: batch, x2: test run, x3: opening time, x4: batch]
    of(x2, x1)
    of(x3, x1)
    distinct(x4, x1)
    share a number(subject: x1, with: x4)
  when [x6: proposed change]
    of(x6, x4)
    request(e1, batches.merge, subject: x5, object: x6)
  response [x8: batch summary, x9: duration]
    of(x8, x4)
    return(e2, subject: x7, object: x8)
    of(x9, x2)
    not
      return(e3, subject: x7, object: x9)
    not
      return(e4, subject: x7, object: x3)
```

## r579
From: i1870 r579.

```reading
While a task of a batch has a refused finish and the batch shares a number with another batch, when the person monitors the batch, the batches service shall return the batch and not return the refused finish.
shall [x5: agent the person (constant), x6: service the batches service (constant)]
  while [x1: task, x2: batch, x3: refused finish, x4: batch]
    of(x1, x2)
    of(x3, x1)
    distinct(x4, x2)
    share a number(subject: x2, with: x4)
  when
    request(e1, batches.monitor, subject: x5, object: x4)
  response
    return(e2, subject: x6, object: x4)
    not
      return(e3, subject: x6, object: x3)
```

## r580
From: i1870 r580.

```reading
While a test run of a batch selects a test and the test breaks and the batch shares a number with another batch and a task of an item in the batch is `running` and a scenario of the item succeeds in the workspace of the task, when a session finishes the task, the batches service shall set the status of the task to `done` and not keep a test run of the task that selects the test.
shall [x10: service the batches service (constant)]
  while [x1: test run, x2: batch, x3: test, x4: batch, x5: task, x6: item, x7: scenario, x8: workspace]
    of(x1, x2)
    select(subject: x1, object: x3)
    break#2(subject: x3)
    distinct(x4, x2)
    share a number(subject: x2, with: x4)
    in(x6, x4)
    of(x5, x6)
    status(x5) = `running`
    of(x7, x6)
    of(x8, x5)
    succeed(subject: x7, in: x8)
  when [x9: session]
    request(e1, batches.finish, subject: x9, object: x5)
  response
    initiates(e2, subject: x10, status(x5) = `done`)
    not [x11: test run]
      of(x11, x5)
      select(subject: x11, object: x3)
      keep(e3, subject: x10, object: x11)
```

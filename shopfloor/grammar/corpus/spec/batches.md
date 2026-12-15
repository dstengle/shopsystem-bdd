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
    break(subject: x5, in: x6)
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
    break(subject: x7, in: x8)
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
    break(subject: x3, in: x4)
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
      meet#2(subject: x1, object: x3)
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
    exceed#4(subject: x1, object: x2)
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response
    not
      request(e2, backlog.allocate, subject: x5, object: x1)
```

## r135
From: b683 r135.

```reading
While a batch is `awaiting-merge`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `stop`.
shall [x2: agent the driver (constant), x3: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `awaiting-merge`
  when
    request(e1, batches.poll, subject: x2, object: x1)
  response [x4: batch step]
    instruction(x4) = `stop`
    return(e2, subject: x3, object: x4)
```

## r141
From: b683 r141.

```reading
While a batch is `building` and every task of the batch is `done`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `submit batch`.
shall [x3: agent the driver (constant), x4: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
  when
    request(e1, batches.poll, subject: x3, object: x1)
  response [x5: batch step]
    instruction(x5) = `submit batch`
    return(e2, subject: x4, object: x5)
```

## r143
Retires: r138. From: b692 r143.

```reading
While a batch is `building` and a task of an item in the batch is `failed` and the item is `in-batch`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `park item` and the task.
shall [x4: agent the driver (constant), x5: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `failed`
    status(x3) = `in-batch`
  when
    request(e1, batches.poll, subject: x4, object: x1)
  response [x6: batch step]
    instruction(x6) = `park item`
    return(e2, subject: x5, object: x6)
    return(e3, subject: x5, object: x2)
```

## r144
Retires: r140. From: b692 r144.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the item is `in-batch` and the workspace of the task holds a kept change that cites the item and no task of the batch is `failed`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `finish task` and the task.
shall [x7: agent the driver (constant), x8: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: workspace, x5: kept change]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    status(x3) = `in-batch`
    of(x4, x2)
    cite(subject: x5, object: x3)
    in(x5, x4)
    not [x6: task]
      of(x6, x1)
      status(x6) = `failed`
  when
    request(e1, batches.poll, subject: x7, object: x1)
  response [x9: batch step]
    instruction(x9) = `finish task`
    return(e2, subject: x8, object: x9)
    return(e3, subject: x8, object: x2)
```

## r147
Retires: r136. From: b692 r147.

```reading
While a batch is `in-review`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `review change`, a review folder of the batch and a findings file in the review folder.
shall [x2: agent the driver (constant), x3: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `in-review`
  when
    request(e1, batches.poll, subject: x2, object: x1)
  response [x4: batch step, x5: review folder, x6: findings file]
    instruction(x4) = `review change`
    return(e2, subject: x3, object: x4)
    of(x5, x1)
    return(e3, subject: x3, object: x5)
    in(x6, x5)
    return(e4, subject: x3, object: x6)
```

## r148
Retires: r137. From: b692 r148.

```reading
While a batch is `building` and a review of the batch holds a review finding whose triage is `fix now` and no kept change for the review finding exists, when the driver polls the batch, the batches service shall return a batch step whose instruction is `fix finding` and the review finding.
shall [x5: agent the driver (constant), x6: service the batches service (constant)]
  while [x1: batch, x2: review, x3: review finding]
    status(x1) = `building`
    of(x2, x1)
    triage(x3) = `fix now`
    in(x3, x2)
    not [x4: kept change]
      for(x4, x3)
      exists(x4)
  when
    request(e1, batches.poll, subject: x5, object: x1)
  response [x7: batch step]
    instruction(x7) = `fix finding`
    return(e2, subject: x6, object: x7)
    return(e3, subject: x6, object: x3)
```

## r150
From: b698 r150.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the item is `in-batch` and the workspace of the task holds an amendment that cites the item and the workspace of the task holds exactly one kept change that cites the item and no task of the batch is `failed`, if the driver polls the batch, then the batches service shall return a batch step whose instruction is `build task`, the task and the batch brief of the batch.
shall [x8: agent the driver (constant), x9: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: workspace, x5: amendment]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    status(x3) = `in-batch`
    of(x4, x2)
    cite(subject: x5, object: x3)
    in(x5, x4)
    count exactly 1 [x6: kept change]
      cite(subject: x6, object: x3)
      scope
        in(x6, x4)
    not [x7: task]
      of(x7, x1)
      status(x7) = `failed`
  if
    request(e1, batches.poll, subject: x8, object: x1)
  response [x10: batch step, x11: batch brief]
    instruction(x10) = `build task`
    return(e2, subject: x9, object: x10)
    return(e3, subject: x9, object: x2)
    of(x11, x1)
    return(e4, subject: x9, object: x11)
```

## r153
Retires: r146. From: b702 r153.

```reading
While a batch is `building` and two tasks of items in the batch are `pending` and no task of the batch is `failed` and no task of the batch is `running`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `prepare task` and every task of the batch whose status is `pending`.
shall [x7: agent the driver (constant), x8: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: task]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `pending`
    distinct(x4, x2)
    of(x4, x3)
    status(x4) = `pending`
    not [x5: task]
      of(x5, x1)
      status(x5) = `failed`
    not [x6: task]
      of(x6, x1)
      status(x6) = `running`
  when
    request(e1, batches.poll, subject: x7, object: x1)
  response [x9: batch step]
    instruction(x9) = `prepare task`
    return(e2, subject: x8, object: x9)
    every [x10: task]
      of(x10, x1)
      status(x10) = `pending`
      scope
        return(e3, subject: x8, object: x10)
```

## r158
From: b710 r158.

```reading
While a batch is `building` and every task of the batch is `done` and a kept change that cites an item in the batch touches a file and the kept change conflicts with another kept change, if the driver polls the batch, then the batches service shall return a batch step whose instruction is `fix task`, the task of the item and the file.
shall [x7: agent the driver (constant), x8: service the batches service (constant)]
  while [x1: batch, x3: kept change, x4: item, x5: file, x6: kept change]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    in(x4, x1)
    cite(subject: x3, object: x4)
    touch(subject: x3, object: x5)
    distinct(x6, x3)
    conflict(subject: x3, with: x6)
  if
    request(e1, batches.poll, subject: x7, object: x1)
  response [x9: batch step, x10: task]
    instruction(x9) = `fix task`
    return(e2, subject: x8, object: x9)
    of(x10, x4)
    return(e3, subject: x8, object: x10)
    return(e4, subject: x8, object: x5)
```

## r159
Retires: r152. From: b711 r159.

```reading
While a batch is `building` and two tasks of items in the batch are `running` and no task of the batch is `failed` and no workspace of a task of the batch holds a kept change that cites an item in the batch, when the driver polls the batch, the batches service shall return a batch step whose instruction is `build task`, every task of the batch whose status is `running` and the batch brief of the batch.
shall [x10: agent the driver (constant), x11: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: task]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    distinct(x4, x2)
    of(x4, x3)
    status(x4) = `running`
    not [x5: task]
      of(x5, x1)
      status(x5) = `failed`
    not [x6: workspace, x7: task, x8: kept change, x9: item]
      of(x7, x1)
      of(x6, x7)
      in(x9, x1)
      cite(subject: x8, object: x9)
      in(x8, x6)
  when
    request(e1, batches.poll, subject: x10, object: x1)
  response [x12: batch step, x14: batch brief]
    instruction(x12) = `build task`
    return(e2, subject: x11, object: x12)
    every [x13: task]
      of(x13, x1)
      status(x13) = `running`
      scope
        return(e3, subject: x11, object: x13)
    of(x14, x1)
    return(e4, subject: x11, object: x14)
```

## r161
Retires: r149. From: b713 r161.

```reading
While a batch is `building` and a task of an item in the batch is `done` and every task of the batch is `done` and a scenario of the item breaks in the workspace of the batch and no fix exists, if the driver polls the batch, then the batches service shall return a batch step whose instruction is `fix task` and the task.
shall [x8: agent the driver (constant), x9: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x5: scenario, x6: workspace]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `done`
    every [x4: task]
      of(x4, x1)
      scope
        status(x4) = `done`
    of(x5, x3)
    of(x6, x1)
    break(subject: x5, in: x6)
    not [x7: fix]
      exists(x7)
  if
    request(e1, batches.poll, subject: x8, object: x1)
  response [x10: batch step]
    instruction(x10) = `fix task`
    return(e2, subject: x9, object: x10)
    return(e3, subject: x9, object: x2)
```

## r162
Retires: r154. From: b713 r162.

```reading
While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and no scenario of an item in the batch breaks in the workspace of the batch and no fix exists, if the driver polls the batch, then the batches service shall return a batch step whose instruction is `look at failure` and the scenario.
shall [x8: agent the driver (constant), x9: service the batches service (constant)]
  while [x1: batch, x3: scenario, x4: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x4, x1)
    break(subject: x3, in: x4)
    not [x5: scenario, x6: item]
      in(x6, x1)
      of(x5, x6)
      break(subject: x5, in: x4)
    not [x7: fix]
      exists(x7)
  if
    request(e1, batches.poll, subject: x8, object: x1)
  response [x10: batch step]
    instruction(x10) = `look at failure`
    return(e2, subject: x9, object: x10)
    return(e3, subject: x9, object: x3)
```

## r163
From: b713 r163.

```reading
While a batch is `building` and every task of the batch is `done` and a scenario breaks in the workspace of the batch and a fix exists, when the driver polls the batch, the batches service shall return a batch step whose instruction is `submit batch`.
shall [x6: agent the driver (constant), x7: service the batches service (constant)]
  while [x1: batch, x3: scenario, x4: workspace, x5: fix]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x4, x1)
    break(subject: x3, in: x4)
    exists(x5)
  when
    request(e1, batches.poll, subject: x6, object: x1)
  response [x8: batch step]
    instruction(x8) = `submit batch`
    return(e2, subject: x7, object: x8)
```

## r165
From: b722 r165.

```reading
While a batch is `building` and the status of every item in the batch is `needs-input`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `abandon batch`.
shall [x3: agent the driver (constant), x4: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `building`
    every [x2: item]
      in(x2, x1)
      scope
        status(x2) = `needs-input`
  when
    request(e1, batches.poll, subject: x3, object: x1)
  response [x5: batch step]
    instruction(x5) = `abandon batch`
    return(e2, subject: x4, object: x5)
```

## r168
Retires: r166. From: b730 r168.

```reading
While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit and the item holds a port line that governs an operation and another port line that governs the operation is not in the item and the operation has an operation outcome and no core line handles the operation outcome and no port line excludes the operation outcome, when the person opens a batch, the batches service shall allocate the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the review limit (constant), x12: agent the person (constant), x14: service the batches service (constant)]
  while [x1: item, x6: port line, x7: operation, x8: port line, x9: operation outcome]
    status(x1) = `ready`
    meet#2(subject: x1, object: x2)
    not [x3: dependency, x4: item]
      not
        status(x4) = `delivered`
      on(x3, x4)
      of(x3, x1)
    not
      exceed#4(subject: x1, object: x5)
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
  when [x13: batch]
    request(e1, batches.open, subject: x12, object: x13)
  response
    request(e2, backlog.allocate, subject: x14, object: x1)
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
    meet#2(subject: x1, object: x2)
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
    meet#2(subject: x1, object: x2)
    in(x3, x1)
    status(x5) = `accepted`
    enforce(subject: x4, object: x5)
    of(x6, x4)
    retire(subject: x3, object: x6)
    enforce(subject: x7, object: x5)
    of(x8, x7)
    distinct(x9, x1)
    meet#2(subject: x9, object: x2)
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
      meet#2(subject: x1, object: x2)
    not
      exceed#4(subject: x1, object: x3)
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response
    request(e2, backlog.reopen, subject: x6, object: x1)
    every [x7: bar check]
      not
        meet#2(subject: x1, object: x7)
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
    meet#2(subject: x1, object: x2)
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
    meet#2(subject: x1, object: x2)
    in(x3, x1)
    in(x5, x1)
    in(x5, x4)
  when [x7: batch]
    request(e1, batches.open, subject: x6, object: x7)
  response [x9: adapter contract]
    in(x3, x9)
    keep(e2, subject: x8, object: x9)
```

## r194
Retires: r179. From: b874 r194.

```reading
While an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item, keep a batch that holds the item, keep a batch plan of the batch and apply the item to the specification of the workspace of a task of the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x5: agent the review limit (constant), x6: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item]
    status(x1) = `ready`
    meet#2(subject: x1, object: x2)
    not [x3: dependency, x4: item]
      not
        status(x4) = `delivered`
      on(x3, x4)
      of(x3, x1)
    not
      exceed#4(subject: x1, object: x5)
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
    meet#2(subject: x1, object: x2)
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

## r211
From: b1002 r211.

```reading
While a batch is `building` and two tasks of items in the batch are `pending` and no task of the batch is `failed` and no task of the batch is `running`, when the driver advances the batch, the batches service shall resume the batch and return a batch step whose instruction is `build task`, every task of the batch whose status is `running` and the batch brief of the batch.
shall [x7: agent the driver (constant), x8: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: task]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `pending`
    distinct(x4, x2)
    of(x4, x3)
    status(x4) = `pending`
    not [x5: task]
      of(x5, x1)
      status(x5) = `failed`
    not [x6: task]
      of(x6, x1)
      status(x6) = `running`
  when
    request(e1, batches.advance, subject: x7, object: x1)
  response [x9: batch step, x11: batch brief]
    request(e2, batches.resume, subject: x8, object: x1)
    instruction(x9) = `build task`
    return(e3, subject: x8, object: x9)
    every [x10: task]
      of(x10, x1)
      status(x10) = `running`
      scope
        return(e4, subject: x8, object: x10)
    of(x11, x1)
    return(e5, subject: x8, object: x11)
```

## r212
From: b1002 r212.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds a kept change that cites the item and no scenario of the item breaks in the workspace of the task and one task of the batch is `running` and no task of the batch is `pending` and no task of the batch is `failed` and no scenario breaks in the workspace of the batch, when the driver advances the batch, the batches service shall set the status of the task to `done`, submit the batch and return a batch step whose instruction is `review change`.
shall [x12: agent the driver (constant), x13: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: workspace, x5: kept change]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    of(x4, x2)
    cite(subject: x5, object: x3)
    in(x5, x4)
    not [x6: scenario]
      of(x6, x3)
      break(subject: x6, in: x4)
    count exactly 1 [x7: task]
      of(x7, x1)
      scope
        status(x7) = `running`
    not [x8: task]
      of(x8, x1)
      status(x8) = `pending`
    not [x9: task]
      of(x9, x1)
      status(x9) = `failed`
    not [x10: scenario, x11: workspace]
      of(x11, x1)
      break(subject: x10, in: x11)
  when
    request(e1, batches.advance, subject: x12, object: x1)
  response [x14: batch step]
    initiates(e2, subject: x13, status(x2) = `done`)
    request(e3, batches.submit, subject: x13, object: x1)
    instruction(x14) = `review change`
    return(e4, subject: x13, object: x14)
```

## r213
From: b1002 r213.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the workspace of the task holds a kept change that cites the item and a scenario of the item breaks in the workspace of the task, when the driver advances the batch, the batches service shall return a batch step whose instruction is `finish task`, the task and the scenario.
shall [x7: agent the driver (constant), x8: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: workspace, x5: kept change, x6: scenario]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    of(x4, x2)
    cite(subject: x5, object: x3)
    in(x5, x4)
    of(x6, x3)
    break(subject: x6, in: x4)
  when
    request(e1, batches.advance, subject: x7, object: x1)
  response [x9: batch step]
    instruction(x9) = `finish task`
    return(e2, subject: x8, object: x9)
    return(e3, subject: x8, object: x2)
    return(e4, subject: x8, object: x6)
```

## r214
From: b1002 r214.

```reading
While a batch is `building` and every task of the batch is `done` and no scenario breaks in the workspace of the batch, when the driver advances the batch, the batches service shall submit the batch, keep a review folder of the batch that holds a review brief and return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.
shall [x5: agent the driver (constant), x6: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    not [x3: scenario, x4: workspace]
      of(x4, x1)
      break(subject: x3, in: x4)
  when
    request(e1, batches.advance, subject: x5, object: x1)
  response [x7: review folder, x8: review brief, x9: batch step, x10: findings file]
    request(e2, batches.submit, subject: x6, object: x1)
    of(x7, x1)
    in(x8, x7)
    keep(e3, subject: x6, object: x7)
    instruction(x9) = `review change`
    return(e4, subject: x6, object: x9)
    return(e5, subject: x6, object: x7)
    in(x10, x7)
    return(e6, subject: x6, object: x10)
```

## r215
From: b1002 r215.

```reading
While a batch is `building` and a task of an item in the batch is `done` and every task of the batch is `done` and a scenario of the item breaks in the workspace of the batch and no fix exists, when the driver advances the batch, the batches service shall return a batch step whose instruction is `fix task` and the task.
shall [x8: agent the driver (constant), x9: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x5: scenario, x6: workspace]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `done`
    every [x4: task]
      of(x4, x1)
      scope
        status(x4) = `done`
    of(x5, x3)
    of(x6, x1)
    break(subject: x5, in: x6)
    not [x7: fix]
      exists(x7)
  when
    request(e1, batches.advance, subject: x8, object: x1)
  response [x10: batch step]
    instruction(x10) = `fix task`
    return(e2, subject: x9, object: x10)
    return(e3, subject: x9, object: x2)
```

## r218
From: b1002 r218.

```reading
While a batch is `in-review` and no review folder of the batch holds a findings file that holds a reply, when the driver advances the batch, the batches service shall keep a review folder of the batch that holds a review brief and return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.
shall [x5: agent the driver (constant), x6: service the batches service (constant)]
  while [x1: batch]
    status(x1) = `in-review`
    not [x2: review folder, x3: findings file, x4: reply]
      of(x2, x1)
      in(x4, x3)
      in(x3, x2)
  when
    request(e1, batches.advance, subject: x5, object: x1)
  response [x7: review folder, x8: review brief, x9: batch step, x10: findings file]
    of(x7, x1)
    in(x8, x7)
    keep(e2, subject: x6, object: x7)
    instruction(x9) = `review change`
    return(e3, subject: x6, object: x9)
    return(e4, subject: x6, object: x7)
    in(x10, x7)
    return(e5, subject: x6, object: x10)
```

## r219
Retires: r216. From: b1005 r219.

```reading
While a batch is `in-review` and the triage of a review finding on the proposed change of the batch is `fix now` and a review folder of the batch holds a review brief for the head of the batch and the review folder holds a findings file that holds a reply that follows the review brief, when the driver advances the batch, the batches service shall conclude a review of the batch and return a batch step whose instruction is `fix finding` and the review finding.
shall [x9: agent the driver (constant), x10: service the batches service (constant)]
  while [x1: batch, x2: review finding, x3: proposed change, x4: review folder, x5: review brief, x6: head, x7: findings file, x8: reply]
    status(x1) = `in-review`
    of(x3, x1)
    on(x2, x3)
    triage(x2) = `fix now`
    of(x4, x1)
    of(x6, x1)
    for(x5, x6)
    in(x5, x4)
    follow(subject: x8, object: x5)
    in(x8, x7)
    in(x7, x4)
  when
    request(e1, batches.advance, subject: x9, object: x1)
  response [x11: review, x12: batch step]
    of(x11, x1)
    request(e2, reviews.conclude, subject: x10, object: x11)
    instruction(x12) = `fix finding`
    return(e3, subject: x10, object: x12)
    return(e4, subject: x10, object: x2)
```

## r220
Retires: r217. From: b1005 r220.

```reading
While a batch is `in-review` and the batch has a proposed change and no review finding on the proposed change whose triage is `fix now` exists and a review folder of the batch holds a review brief for the head of the batch and the review folder holds a findings file that holds a reply that follows the review brief, when the driver advances the batch, the batches service shall conclude a review of the batch and return a batch step whose instruction is `stop`.
shall [x9: agent the driver (constant), x10: service the batches service (constant)]
  while [x1: batch, x2: proposed change, x4: review folder, x5: review brief, x6: head, x7: findings file, x8: reply]
    status(x1) = `in-review`
    of(x2, x1)
    not [x3: review finding]
      on(x3, x2)
      triage(x3) = `fix now`
      exists(x3)
    of(x4, x1)
    of(x6, x1)
    for(x5, x6)
    in(x5, x4)
    follow(subject: x8, object: x5)
    in(x8, x7)
    in(x7, x4)
  when
    request(e1, batches.advance, subject: x9, object: x1)
  response [x11: review, x12: batch step]
    of(x11, x1)
    request(e2, reviews.conclude, subject: x10, object: x11)
    instruction(x12) = `stop`
    return(e3, subject: x10, object: x12)
```

## r221
From: b1005 r221.

```reading
While a batch is `in-review` and the batch has a head and no review brief for the head exists, when the driver advances the batch, the batches service shall keep a review folder of the batch that holds a review brief for the head and return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.
shall [x4: agent the driver (constant), x5: service the batches service (constant)]
  while [x1: batch, x2: head]
    status(x1) = `in-review`
    of(x2, x1)
    not [x3: review brief]
      for(x3, x2)
      exists(x3)
  when
    request(e1, batches.advance, subject: x4, object: x1)
  response [x6: review folder, x7: review brief, x8: batch step, x9: findings file]
    of(x6, x1)
    for(x7, x2)
    in(x7, x6)
    keep(e2, subject: x5, object: x6)
    instruction(x8) = `review change`
    return(e3, subject: x5, object: x8)
    return(e4, subject: x5, object: x6)
    in(x9, x6)
    return(e5, subject: x5, object: x9)
```

## r222
From: b1005 r222.

```reading
While a batch is `in-review` and a review folder of the batch holds a review brief for the head of the batch and no findings file in the review folder holds a reply that follows the review brief, when the driver advances the batch, the batches service shall return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.
shall [x7: agent the driver (constant), x8: service the batches service (constant)]
  while [x1: batch, x2: review folder, x3: review brief, x4: head]
    status(x1) = `in-review`
    of(x2, x1)
    of(x4, x1)
    for(x3, x4)
    in(x3, x2)
    not [x5: findings file, x6: reply]
      in(x5, x2)
      follow(subject: x6, object: x3)
      in(x6, x5)
  when
    request(e1, batches.advance, subject: x7, object: x1)
  response [x9: batch step, x10: findings file]
    instruction(x9) = `review change`
    return(e2, subject: x8, object: x9)
    return(e3, subject: x8, object: x2)
    in(x10, x2)
    return(e4, subject: x8, object: x10)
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

## r224
From: b1063 r224.

```reading
While a session works in a project folder and an item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the session opens a batch, the batches service shall allocate the item, keep a workspace of a task of the item that holds the project folder and apply the item to the specification of the workspace.
shall [x4: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x7: agent the review limit (constant), x9: service the batches service (constant)]
  while [x1: session, x2: project folder, x3: item]
    work(subject: x1, in: x2)
    status(x3) = `ready`
    meet#2(subject: x3, object: x4)
    not [x5: dependency, x6: item]
      not
        status(x6) = `delivered`
      on(x5, x6)
      of(x5, x3)
    not
      exceed#4(subject: x3, object: x7)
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

## r226
From: b1063 r226.

```reading
While a session works in a project folder and a batch is `building` and every task of the batch is `done` and no scenario breaks in the workspace of the batch, when the session advances the batch, the batches service shall submit the batch, keep a review folder of the batch that holds a review brief and return a batch step whose instruction is `review change`, the review folder and a findings file in the review folder.
shall [x7: service the batches service (constant)]
  while [x1: session, x2: project folder, x3: batch]
    work(subject: x1, in: x2)
    status(x3) = `building`
    every [x4: task]
      of(x4, x3)
      scope
        status(x4) = `done`
    not [x5: scenario, x6: workspace]
      of(x6, x3)
      break(subject: x5, in: x6)
  when
    request(e1, batches.advance, subject: x1, object: x3)
  response [x8: review folder, x9: review brief, x10: batch step, x11: findings file]
    request(e2, batches.submit, subject: x7, object: x3)
    of(x8, x3)
    in(x9, x8)
    keep(e3, subject: x7, object: x8)
    instruction(x10) = `review change`
    return(e4, subject: x7, object: x10)
    return(e5, subject: x7, object: x8)
    in(x11, x8)
    return(e6, subject: x7, object: x11)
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
      break(subject: x5, in: x8)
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
    meet#2(subject: x1, object: x2)
    of(x3, x1)
    of(x4, x1)
    of(x5, x4)
    refer(subject: x3, to: x5)
    of(x6, x7)
    in(x4, x6)
    not
      succeed(subject: x3, in: x6)
    not
      break(subject: x3, in: x6)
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
    meet#2(subject: x1, object: x3)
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
      break(subject: x9, in: x4)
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

## r241
From: b1210 r241.

```reading
While an item whose status is `ready` is in no epic and an epic whose status is `started` holds another item whose status is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item that precedes every item in no epic.
shall [x5: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the review limit (constant), x9: agent the person (constant), x11: service the batches service (constant)]
  while [x1: item, x3: epic, x4: item]
    status(x1) = `ready`
    not [x2: epic]
      in(x1, x2)
    status(x3) = `started`
    distinct(x4, x1)
    status(x4) = `ready`
    in(x4, x3)
    meet#2(subject: x4, object: x5)
    not [x6: dependency, x7: item]
      not
        status(x7) = `delivered`
      on(x6, x7)
      of(x6, x4)
    not
      exceed#4(subject: x4, object: x8)
  when [x10: batch]
    request(e1, batches.open, subject: x9, object: x10)
  response
    every [x12: item]
      not [x13: epic]
        in(x12, x13)
      scope
        precede#3(subject: x4, object: x12)
    request(e2, backlog.allocate, subject: x11, object: x4)
```

## r242
From: b1210 r242.

```reading
While an epic whose status is `draft` holds an item whose status is `ready` and an epic whose status is `started` holds another item whose status is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item that precedes every item in an epic whose status is `draft`.
shall [x5: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the review limit (constant), x9: agent the person (constant), x11: service the batches service (constant)]
  while [x1: epic, x2: item, x3: epic, x4: item]
    status(x1) = `draft`
    status(x2) = `ready`
    in(x2, x1)
    status(x3) = `started`
    distinct(x4, x2)
    status(x4) = `ready`
    in(x4, x3)
    meet#2(subject: x4, object: x5)
    not [x6: dependency, x7: item]
      not
        status(x7) = `delivered`
      on(x6, x7)
      of(x6, x4)
    not
      exceed#4(subject: x4, object: x8)
  when [x10: batch]
    request(e1, batches.open, subject: x9, object: x10)
  response
    every [x12: item, x13: epic]
      status(x13) = `draft`
      in(x12, x13)
      scope
        precede#3(subject: x4, object: x12)
    request(e2, backlog.allocate, subject: x11, object: x4)
```

## r243
From: b1210 r243.

```reading
While an epic whose status is `started` holds an item whose status is `ready` and the rank of the epic is after the rank of another epic whose status is `started` and the epic holds another item whose status is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item that precedes every item in an epic that the epic outranks.
shall [x5: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the review limit (constant), x9: agent the person (constant), x11: service the batches service (constant)]
  while [x1: epic, x2: item, x3: epic, x4: item]
    status(x1) = `started`
    status(x2) = `ready`
    in(x2, x1)
    distinct(x3, x1)
    status(x3) = `started`
    cmp(rank(x1), after, rank(x3))
    distinct(x4, x2)
    status(x4) = `ready`
    in(x4, x3)
    meet#2(subject: x4, object: x5)
    not [x6: dependency, x7: item]
      not
        status(x7) = `delivered`
      on(x6, x7)
      of(x6, x4)
    not
      exceed#4(subject: x4, object: x8)
  when [x10: batch]
    request(e1, batches.open, subject: x9, object: x10)
  response
    every [x12: item, x13: epic]
      outrank(subject: x3, object: x13)
      in(x12, x13)
      scope
        precede#3(subject: x4, object: x12)
    request(e2, backlog.allocate, subject: x11, object: x4)
```

## r244
From: b1097 r244.

```reading
While a batch is `building` and a task of an item in the batch is `running` and the item is `in-batch` and the item id of the item conforms to the item id form and the workspace of the task holds a kept change that cites the item and no task of the batch is `failed`, when the driver polls the batch, the batches service shall return a batch step whose instruction is `finish task` and the task.
shall [x5: artifact the item id form (constant), x9: agent the driver (constant), x10: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: item id, x6: workspace, x7: kept change]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `running`
    status(x3) = `in-batch`
    of(x4, x3)
    conforms(x4, x5)
    of(x6, x2)
    cite(subject: x7, object: x3)
    in(x7, x6)
    not [x8: task]
      of(x8, x1)
      status(x8) = `failed`
  when
    request(e1, batches.poll, subject: x9, object: x1)
  response [x11: batch step]
    instruction(x11) = `finish task`
    return(e2, subject: x10, object: x11)
    return(e3, subject: x10, object: x2)
```

## r245
From: b1097 r245.

```reading
While an item is `ready` and the item meets the readiness bar and the item id of the item conforms to the item id form, when the person opens a batch, the batches service shall keep a task of the item whose workspace has a workspace name that holds the item id of the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x4: artifact the item id form (constant), x5: agent the person (constant), x7: service the batches service (constant)]
  while [x1: item, x3: item id]
    status(x1) = `ready`
    meet#2(subject: x1, object: x2)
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

## r248
From: i1224 r248.

```reading
While a batch is `building` and two tasks of items in the batch are `pending` and no task of the batch is `failed` and no task of the batch is `running` and a settings file holds an implementer that has an agent model, when the driver advances the batch, the batches service shall resume the batch and return a batch step whose instruction is `build task`, every task of the batch whose status is `running`, the batch brief of the batch and the agent model of the implementer.
shall [x10: agent the driver (constant), x11: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: task, x7: settings file, x8: implementer, x9: agent model]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `pending`
    distinct(x4, x2)
    of(x4, x3)
    status(x4) = `pending`
    not [x5: task]
      of(x5, x1)
      status(x5) = `failed`
    not [x6: task]
      of(x6, x1)
      status(x6) = `running`
    of(x9, x8)
    in(x8, x7)
  when
    request(e1, batches.advance, subject: x10, object: x1)
  response [x12: batch step, x14: batch brief, x15: agent model]
    request(e2, batches.resume, subject: x11, object: x1)
    instruction(x12) = `build task`
    return(e3, subject: x11, object: x12)
    every [x13: task]
      of(x13, x1)
      status(x13) = `running`
      scope
        return(e4, subject: x11, object: x13)
    of(x14, x1)
    return(e5, subject: x11, object: x14)
    of(x15, x8)
    return(e6, subject: x11, object: x15)
```

## r249
From: i1224 r249.

```reading
While a batch is `building` and two tasks of items in the batch are `pending` and no task of the batch is `failed` and no task of the batch is `running` and no settings file holds an implementer, when the driver advances the batch, the batches service shall resume the batch and return a batch step whose instruction is `build task`, every task of the batch whose status is `running`, the batch brief of the batch and an agent model whose variant is `opus`.
shall [x9: agent the driver (constant), x10: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: task]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `pending`
    distinct(x4, x2)
    of(x4, x3)
    status(x4) = `pending`
    not [x5: task]
      of(x5, x1)
      status(x5) = `failed`
    not [x6: task]
      of(x6, x1)
      status(x6) = `running`
    not [x7: settings file, x8: implementer]
      in(x8, x7)
  when
    request(e1, batches.advance, subject: x9, object: x1)
  response [x11: batch step, x13: batch brief, x14: agent model]
    request(e2, batches.resume, subject: x10, object: x1)
    instruction(x11) = `build task`
    return(e3, subject: x10, object: x11)
    every [x12: task]
      of(x12, x1)
      status(x12) = `running`
      scope
        return(e4, subject: x10, object: x12)
    of(x13, x1)
    return(e5, subject: x10, object: x13)
    variant(x14) = `opus`
    return(e6, subject: x10, object: x14)
```

## r250
From: i1224 r250.

```reading
While a batch is `in-review` and the triage of a review finding on the proposed change of the batch is `fix now` and a review folder of the batch holds a review brief for the head of the batch and the review folder holds a findings file that holds a reply that follows the review brief and a settings file holds a fixer that has an agent model, when the driver advances the batch, the batches service shall conclude a review of the batch and return a batch step whose instruction is `fix finding`, the review finding and the agent model of the fixer.
shall [x12: agent the driver (constant), x13: service the batches service (constant)]
  while [x1: batch, x2: review finding, x3: proposed change, x4: review folder, x5: review brief, x6: head, x7: findings file, x8: reply, x9: settings file, x10: fixer, x11: agent model]
    status(x1) = `in-review`
    of(x3, x1)
    on(x2, x3)
    triage(x2) = `fix now`
    of(x4, x1)
    of(x6, x1)
    for(x5, x6)
    in(x5, x4)
    follow(subject: x8, object: x5)
    in(x8, x7)
    in(x7, x4)
    of(x11, x10)
    in(x10, x9)
  when
    request(e1, batches.advance, subject: x12, object: x1)
  response [x14: review, x15: batch step, x16: agent model]
    of(x14, x1)
    request(e2, reviews.conclude, subject: x13, object: x14)
    instruction(x15) = `fix finding`
    return(e3, subject: x13, object: x15)
    return(e4, subject: x13, object: x2)
    of(x16, x10)
    return(e5, subject: x13, object: x16)
```

## r251
From: i1224 r251.

```reading
While a batch is `in-review` and a review folder of the batch holds a review brief for the head of the batch and no findings file in the review folder holds a reply that follows the review brief and a settings file holds a reviewer that has an agent model, when the driver advances the batch, the batches service shall return a batch step whose instruction is `review change`, the review folder, a findings file in the review folder and the agent model of the reviewer.
shall [x10: agent the driver (constant), x11: service the batches service (constant)]
  while [x1: batch, x2: review folder, x3: review brief, x4: head, x7: settings file, x8: reviewer, x9: agent model]
    status(x1) = `in-review`
    of(x2, x1)
    of(x4, x1)
    for(x3, x4)
    in(x3, x2)
    not [x5: findings file, x6: reply]
      in(x5, x2)
      follow(subject: x6, object: x3)
      in(x6, x5)
    of(x9, x8)
    in(x8, x7)
  when
    request(e1, batches.advance, subject: x10, object: x1)
  response [x12: batch step, x13: findings file, x14: agent model]
    instruction(x12) = `review change`
    return(e2, subject: x11, object: x12)
    return(e3, subject: x11, object: x2)
    in(x13, x2)
    return(e4, subject: x11, object: x13)
    of(x14, x8)
    return(e5, subject: x11, object: x14)
```

## r252
From: i1224 r252.

```reading
While a batch is `building` and a task of an item in the batch is `failed` and the item is `in-batch` and a settings file holds a judge that has an agent model, when the driver advances the batch, the batches service shall return a batch step whose instruction is `park item`, the task and the agent model of the judge.
shall [x7: agent the driver (constant), x8: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item, x4: settings file, x5: judge, x6: agent model]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `failed`
    status(x3) = `in-batch`
    of(x6, x5)
    in(x5, x4)
  when
    request(e1, batches.advance, subject: x7, object: x1)
  response [x9: batch step, x10: agent model]
    instruction(x9) = `park item`
    return(e2, subject: x8, object: x9)
    return(e3, subject: x8, object: x2)
    of(x10, x5)
    return(e4, subject: x8, object: x10)
```

## r253
From: i1239 r253.

```reading
While a batch is `building` and every task of the batch is `done` and a settings file holds an implementer that has an agent model and a kept change that cites an item in the batch touches a file and the kept change conflicts with a kept change in a workspace of the batch, when the driver advances the batch, the batches service shall return a batch step whose instruction is `fix task`, the task of the item, the file, the branch of the workspace and the agent model of the implementer.
shall [x11: agent the driver (constant), x12: service the batches service (constant)]
  while [x1: batch, x3: settings file, x4: implementer, x5: agent model, x6: kept change, x7: item, x8: file, x9: kept change, x10: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x5, x4)
    in(x4, x3)
    in(x7, x1)
    cite(subject: x6, object: x7)
    touch(subject: x6, object: x8)
    of(x10, x1)
    in(x9, x10)
    conflict(subject: x6, with: x9)
  when
    request(e1, batches.advance, subject: x11, object: x1)
  response [x13: batch step, x14: task, x15: branch, x16: agent model]
    instruction(x13) = `fix task`
    return(e2, subject: x12, object: x13)
    of(x14, x7)
    return(e3, subject: x12, object: x14)
    return(e4, subject: x12, object: x8)
    of(x15, x10)
    return(e5, subject: x12, object: x15)
    of(x16, x4)
    return(e6, subject: x12, object: x16)
```

## r254
From: i1239 r254.

```reading
While a batch is `building` and every task of the batch is `done` and no settings file holds an implementer and a kept change that cites an item in the batch touches a file and the kept change conflicts with a kept change in a workspace of the batch, when the driver advances the batch, the batches service shall return a batch step whose instruction is `fix task`, the task of the item, the file, the branch of the workspace and an agent model whose variant is `opus`.
shall [x10: agent the driver (constant), x11: service the batches service (constant)]
  while [x1: batch, x5: kept change, x6: item, x7: file, x8: kept change, x9: workspace]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    not [x3: settings file, x4: implementer]
      in(x4, x3)
    in(x6, x1)
    cite(subject: x5, object: x6)
    touch(subject: x5, object: x7)
    of(x9, x1)
    in(x8, x9)
    conflict(subject: x5, with: x8)
  when
    request(e1, batches.advance, subject: x10, object: x1)
  response [x12: batch step, x13: task, x14: branch, x15: agent model]
    instruction(x12) = `fix task`
    return(e2, subject: x11, object: x12)
    of(x13, x6)
    return(e3, subject: x11, object: x13)
    return(e4, subject: x11, object: x7)
    of(x14, x9)
    return(e5, subject: x11, object: x14)
    variant(x15) = `opus`
    return(e6, subject: x11, object: x15)
```

## r255
From: i1239 r255.

```reading
While a batch is `building` and every task of the batch is `done` and a workspace of a task of the batch holds a kept change that cites no item in the batch and a settings file holds an implementer that has an agent model, if the driver advances the batch, then the batches service shall return a batch step whose instruction is `fix task`, the task, the kept change and the agent model of the implementer, and the batches service shall not submit the batch.
shall [x10: agent the driver (constant), x11: service the batches service (constant)]
  while [x1: batch, x3: workspace, x4: task, x5: kept change, x7: settings file, x8: implementer, x9: agent model]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x4, x1)
    of(x3, x4)
    not [x6: item]
      in(x6, x1)
      cite(subject: x5, object: x6)
    in(x5, x3)
    of(x9, x8)
    in(x8, x7)
  if
    request(e1, batches.advance, subject: x10, object: x1)
  response [x12: batch step, x13: agent model]
    instruction(x12) = `fix task`
    return(e2, subject: x11, object: x12)
    return(e3, subject: x11, object: x4)
    return(e4, subject: x11, object: x5)
    of(x13, x8)
    return(e5, subject: x11, object: x13)
    not
      request(e6, batches.submit, subject: x11, object: x1)
```

## r256
From: i1239 r256.

```reading
While a batch is `building` and every task of the batch is `done` and a workspace of a task of the batch holds a kept change that cites no item in the batch and no settings file holds an implementer, if the driver advances the batch, then the batches service shall return a batch step whose instruction is `fix task`, the task, the kept change and an agent model whose variant is `opus`, and the batches service shall not submit the batch.
shall [x9: agent the driver (constant), x10: service the batches service (constant)]
  while [x1: batch, x3: workspace, x4: task, x5: kept change]
    status(x1) = `building`
    every [x2: task]
      of(x2, x1)
      scope
        status(x2) = `done`
    of(x4, x1)
    of(x3, x4)
    not [x6: item]
      in(x6, x1)
      cite(subject: x5, object: x6)
    in(x5, x3)
    not [x7: settings file, x8: implementer]
      in(x8, x7)
  if
    request(e1, batches.advance, subject: x9, object: x1)
  response [x11: batch step, x12: agent model]
    instruction(x11) = `fix task`
    return(e2, subject: x10, object: x11)
    return(e3, subject: x10, object: x4)
    return(e4, subject: x10, object: x5)
    variant(x12) = `opus`
    return(e5, subject: x10, object: x12)
    not
      request(e6, batches.submit, subject: x10, object: x1)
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

## r269
From: i1246 r269.

```reading
When the implementers service completes the request to correct a review finding on the proposed change of a batch, the driver shall submit the batch.
shall [x1: service the implementers service (constant), x6: agent the driver (constant)]
  when [x2: request, x3: review finding, x4: batch, x5: proposed change]
    of(x5, x4)
    on(x3, x5)
    request(x2, implementers.correct, object: x3)
    complete(e1, subject: x1, object: x2)
  response
    request(e2, batches.submit, subject: x6, object: x4)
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
    break(subject: x3, in: x4)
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

## r283
From: i1288 r283.

```reading
While a batch is `in-review` and the batch has a head, when the driver briefs the batch, the batches service shall keep a review folder of the batch that holds a review brief for the head and return the review brief.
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
    return(e3, subject: x4, object: x6)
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

## r295
From: b1185 r295.

```reading
While a task of a batch has a changelog entry, when the driver submits the batch, the batches service shall keep a changelog that holds the changelog entry and keep no changelog entry of a task of the batch.
shall [x4: agent the driver (constant), x5: service the batches service (constant)]
  while [x1: task, x2: batch, x3: changelog entry]
    of(x1, x2)
    of(x3, x1)
  when
    request(e1, batches.submit, subject: x4, object: x2)
  response [x6: changelog]
    in(x3, x6)
    keep(e2, subject: x5, object: x6)
    not [x7: changelog entry, x8: task]
      of(x8, x2)
      of(x7, x8)
      keep(e3, subject: x5, object: x7)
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
      break(subject: x3, in: x5)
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

## r330
Retires: r259. From: i1373 r330.

```reading
If the implementers service refuses the request to build a task of an item with an open question, then the driver shall park the item with the open question.
shall [x1: service the implementers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: task, x4: item, x5: open question]
    of(x3, x4)
    request(x2, implementers.build, object: x3)
    refuse(e1, subject: x1, object: x2)
    result(x2, x5)
  response
    request(e2, batches.park, subject: x6, object: x4)
    param(e2, question, x5)
```

## r331
Retires: r262. From: i1373 r331.

```reading
If the implementers service refuses the request to repair a task of an item with an open question, then the driver shall park the item with the open question.
shall [x1: service the implementers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: task, x4: item, x5: open question]
    of(x3, x4)
    request(x2, implementers.repair, object: x3)
    refuse(e1, subject: x1, object: x2)
    result(x2, x5)
  response
    request(e2, batches.park, subject: x6, object: x4)
    param(e2, question, x5)
```

## r332
Retires: r270. From: i1373 r332.

```reading
If the implementers service refuses the request to correct a review finding that cites an item with an open question, then the driver shall park the item with the open question.
shall [x1: service the implementers service (constant), x6: agent the driver (constant)]
  if [x2: request, x3: review finding, x4: item, x5: open question]
    cite#2(subject: x3, object: x4)
    request(x2, implementers.correct, object: x3)
    refuse(e1, subject: x1, object: x2)
    result(x2, x5)
  response
    request(e2, batches.park, subject: x6, object: x4)
    param(e2, question, x5)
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
    break(subject: x4, in: x5)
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

## r340
From: i1361 r340.

```reading
If the batches service refuses the request to submit a batch, then the batches service shall keep a refused submit of the batch that has a reason.
shall [x1: service the batches service (constant)]
  if [x2: request, x3: batch]
    request(x2, batches.submit, object: x3)
    refuse(e1, subject: x1, object: x2)
  response [x4: refused submit, x5: reason]
    of(x4, x3)
    of(x5, x4)
    keep(e2, subject: x1, object: x4)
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
    break(subject: x1, in: x4)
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
    break(subject: x5, in: x6)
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
    break(subject: x4, in: x5)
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

## r368
From: i1281 r368.

```reading
While a batch is `building` and a task of an item in the batch is `pending` and the item holds no requirement and the item holds no chore, when the driver advances the batch, the batches service shall set the status of the task to `done`.
shall [x6: agent the driver (constant), x7: service the batches service (constant)]
  while [x1: batch, x2: task, x3: item]
    status(x1) = `building`
    in(x3, x1)
    of(x2, x3)
    status(x2) = `pending`
    not [x4: requirement]
      in(x4, x3)
    not [x5: chore]
      in(x5, x3)
  when
    request(e1, batches.advance, subject: x6, object: x1)
  response
    initiates(e2, subject: x7, status(x2) = `done`)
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
    break(subject: x3, in: x4)
    not [x5: scenario, x6: item]
      in(x6, x1)
      of(x5, x6)
      break(subject: x5, in: x4)
  if [x8: request]
    request(x8, batches.submit, object: x1)
    refuse(e1, subject: x7, object: x8)
    reason(x8, "breaking scenario")
  response [x9: request]
    request(x9, batches.run, object: x1)
    refuse(e2, subject: x7, object: x9)
    name(e3, subject: x7, object: x3)
```

## r375
From: i1362 r375.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change of the task joins a requirement group, if a session finishes the task with the batch, then the batches service shall refuse the request and name the kept change and the `kept change joining a requirement group` reason.
shall [x7: service the batches service (constant), x8: request "the request the trigger makes" (indexical), x9: reason `kept change joining a requirement group` (parameter)]
  while [x1: item, x2: batch, x3: task, x4: kept change, x5: requirement group]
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

## r377
From: i1263 r377.

```reading
While an item is `ready` and the item does not meet the readiness bar and the item holds a requirement group that joins an operation that has no graph declaration, when the person opens a batch, the batches service shall reopen the item and name the requirement group and the operation.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x6: agent the person (constant), x8: service the batches service (constant)]
  while [x1: item, x3: requirement group, x4: operation]
    status(x1) = `ready`
    not
      meet#2(subject: x1, object: x2)
    not [x5: graph declaration]
      of(x5, x4)
    join#2(subject: x3, object: x4)
    in(x3, x1)
  when [x7: batch]
    request(e1, batches.open, subject: x6, object: x7)
  response
    request(e2, backlog.reopen, subject: x8, object: x1)
    name(e3, subject: x8, object: x3)
    name(e4, subject: x8, object: x4)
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

## r385
From: i1435 r385.

```reading
While a workspace of a batch holds a changelog that holds the changelog entry of a task of the batch and a kept change of the task that the workspace does not hold touches the changelog entry, when the driver submits the batch, the batches service shall keep the kept change and a changelog that holds the changelog entry and keep no changelog entry of a task of the batch.
shall [x7: agent the driver (constant), x8: service the batches service (constant)]
  while [x1: workspace, x2: batch, x3: changelog, x4: task, x5: changelog entry, x6: kept change]
    of(x1, x2)
    of(x4, x2)
    of(x5, x4)
    in(x5, x3)
    in(x3, x1)
    of(x6, x4)
    not
      in(x6, x1)
    touch(subject: x6, object: x5)
  when
    request(e1, batches.submit, subject: x7, object: x2)
  response [x9: changelog]
    keep(e2, subject: x8, object: x6)
    in(x5, x9)
    keep(e3, subject: x8, object: x9)
    not [x10: changelog entry, x11: task]
      of(x11, x2)
      of(x10, x11)
      keep(e4, subject: x8, object: x10)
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
    meet#2(subject: x1, object: x3)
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

## r420
Retires: r407. From: i1492 r420.

```reading
While a batch is not `awaiting-merge` and `langgraph` is `installed` and a graph run of the batch has an operation outcome, when the person runs the batch with the graph runner, the batches service shall return the operation outcome.
shall [x2: graph library `langgraph` (constant), x5: agent the person (constant), x6: service the batches service (constant)]
  while [x1: batch, x3: graph run, x4: operation outcome]
    not
      status(x1) = `awaiting-merge`
    presence(x2) = `installed`
    of(x3, x1)
    of(x4, x3)
  when
    request(e1, batches.run, subject: x5, object: x1)
    param(e1, graph runner, on)
  response
    return(e2, subject: x6, object: x4)
```

## r421
Retires: r408. From: i1492 r421.

```reading
While a batch is not `awaiting-merge` and `langgraph` is `installed` and a graph run of the batch has an operation outcome and the batch has a proposed change, when the person runs the batch with the graph runner, the batches service shall return the operation outcome and name the proposed change.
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
    param(e1, graph runner, on)
  response
    return(e2, subject: x7, object: x4)
    name(e3, subject: x7, object: x5)
```

## r422
Retires: r409. From: i1492 r422.

```reading
While a batch is not `awaiting-merge` and `langgraph` is `missing`, if the person runs the batch with the graph runner, then the batches service shall refuse the request and name `langgraph` and the version of `langgraph` that the plugin pins.
shall [x2: graph library `langgraph` (constant), x3: agent the person (constant), x4: service the batches service (constant), x5: request "the request the trigger makes" (indexical), x7: plugin "the plugin the request is made with" (indexical)]
  while [x1: batch]
    not
      status(x1) = `awaiting-merge`
    presence(x2) = `missing`
  if
    request(e1, batches.run, subject: x3, object: x1)
    param(e1, graph runner, on)
  response [x6: version]
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x2)
    of(x6, x2)
    pin(subject: x7, object: x6)
    name(e4, subject: x4, object: x6)
```

## r423
Retires: r410. From: i1492 r423.

```reading
When the person runs a batch without the graph runner, the batches service shall not keep a graph run of the batch.
shall [x1: agent the person (constant), x3: service the batches service (constant)]
  when [x2: batch]
    request(e1, batches.run, subject: x1, object: x2)
    noparam(e1, graph runner)
  response
    not [x4: graph run]
      of(x4, x2)
      keep(e2, subject: x3, object: x4)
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

## r428
From: i1475 r428.

```reading
While a batch is not `awaiting-merge` or `abandoned` and `langgraph` is `installed` and the ending of a graph run of the batch is `refused`, when the person runs the batch with the graph runner, the batches service shall return a driving instruction whose chosen driver is `batch workflow` and keep a driving run whose status is `ended`.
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
    param(e1, graph runner, on)
  response [x6: driving instruction, x7: driving run]
    chosen driver(x6) = `batch workflow`
    return(e2, subject: x5, object: x6)
    status(x7) = `ended`
    keep(e3, subject: x5, object: x7)
```

## r429
From: i1475 r429.

```reading
While a batch is not `awaiting-merge` or `abandoned` and `langgraph` is `installed` and the ending of a graph run of the batch is `broken`, when the person runs the batch with the graph runner, the batches service shall return a driving instruction whose chosen driver is `batch workflow` and keep a driving run whose status is `ended`.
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
    param(e1, graph runner, on)
  response [x6: driving instruction, x7: driving run]
    chosen driver(x6) = `batch workflow`
    return(e2, subject: x5, object: x6)
    status(x7) = `ended`
    keep(e3, subject: x5, object: x7)
```

## r430
From: i1475 r430.

```reading
While a settings file holds a driver setting and the chosen driver of the driver setting is `graph runner`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `graph runner`.
shall [x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: settings file, x2: driver setting]
    in(x2, x1)
    chosen driver(x2) = `graph runner`
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response [x6: driving instruction]
    chosen driver(x6) = `graph runner`
    return(e2, subject: x5, object: x6)
```

## r431
From: i1475 r431.

```reading
While a settings file holds a driver setting and the chosen driver of the driver setting is `batch workflow`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `batch workflow`.
shall [x3: agent the person (constant), x5: service the batches service (constant)]
  while [x1: settings file, x2: driver setting]
    in(x2, x1)
    chosen driver(x2) = `batch workflow`
  when [x4: batch]
    request(e1, batches.open, subject: x3, object: x4)
  response [x6: driving instruction]
    chosen driver(x6) = `batch workflow`
    return(e2, subject: x5, object: x6)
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
    meet#2(subject: x1, object: x3)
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
    meet#2(subject: x1, object: x3)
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
      break(subject: x12, in: x5)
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
    break(subject: x4, in: x5)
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
    meet#2(subject: x1, object: x2)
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

## r444
From: i1464 r444.

```reading
While an item in a batch is `in-batch` and a task of the item is `running` and a kept change in the workspace of the task touches a Python file and the Python file exceeds the `300` size limit and the workspace of the task holds a settings file that holds a size rule and a scenario of the item breaks in the workspace of the task, if a session finishes the task with the batch, then the batches service shall refuse the request and name the Python file, the `Python file exceeding the size limit` reason, the scenario, the failure of the scenario and the `breaking scenario` reason.
shall [x7: size limit `300` (parameter), x12: service the batches service (constant), x13: request "the request the trigger makes" (indexical), x14: reason `Python file exceeding the size limit` (parameter), x16: reason `breaking scenario` (parameter)]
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
    break(subject: x10, in: x5)
  if [x11: session]
    request(e1, batches.finish, subject: x11, object: x3)
    param(e1, batch, x2)
  response [x15: failure]
    refuse(e2, subject: x12, object: x13)
    name(e3, subject: x12, object: x6)
    name(e4, subject: x12, object: x14)
    name(e5, subject: x12, object: x10)
    of(x15, x10)
    name(e6, subject: x12, object: x15)
    name(e7, subject: x12, object: x16)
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

## r446
Retires: r109. From: i1521 r446.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch, when the person opens the batch, the batches service shall reopen the item and name the scenario.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x9: agent the person (constant), x10: service the batches service (constant)]
  while [x1: item, x3: requirement, x5: scenario, x6: requirement id, x7: workspace, x8: batch]
    status(x1) = `ready`
    meet#2(subject: x1, object: x2)
    in(x3, x1)
    not [x4: requirement id]
      retire(subject: x3, object: x4)
    of(x5, x1)
    of(x6, x3)
    refer(subject: x5, to: x6)
    of(x7, x8)
    succeed(subject: x5, in: x7)
  when
    request(e1, batches.open, subject: x9, object: x8)
  response
    request(e2, backlog.reopen, subject: x10, object: x1)
    name(e3, subject: x10, object: x5)
```

## r447
Retires: r232. From: i1521 r447.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement in the item retires no requirement id and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens the batch, the batches service shall allocate the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x12: agent the review limit (constant), x13: agent the person (constant), x14: service the batches service (constant)]
  while [x1: item, x3: requirement, x5: scenario, x6: requirement id, x7: workspace, x8: batch, x9: item]
    status(x1) = `ready`
    meet#2(subject: x1, object: x2)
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
    meet#2(subject: x9, object: x2)
    not [x10: dependency, x11: item]
      not
        status(x11) = `delivered`
      on(x10, x11)
      of(x10, x9)
    not
      exceed#4(subject: x9, object: x12)
  when
    request(e1, batches.open, subject: x13, object: x8)
  response
    request(e2, backlog.allocate, subject: x14, object: x9)
```

## r448
Retires: r233. From: i1521 r448.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement of the item violates a rule and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x8: agent the review limit (constant), x9: agent the person (constant), x11: service the batches service (constant)]
  while [x1: item, x3: requirement, x4: rule, x5: item]
    status(x1) = `ready`
    meet#2(subject: x1, object: x2)
    of(x3, x1)
    violate(subject: x3, object: x4)
    distinct(x5, x1)
    displace(subject: x1, object: x5)
    status(x5) = `ready`
    meet#2(subject: x5, object: x2)
    not [x6: dependency, x7: item]
      not
        status(x7) = `delivered`
      on(x6, x7)
      of(x6, x5)
    not
      exceed#4(subject: x5, object: x8)
  when [x10: batch]
    request(e1, batches.open, subject: x9, object: x10)
  response
    request(e2, backlog.allocate, subject: x11, object: x5)
```

## r449
Retires: r234. From: i1521 r449.

```reading
While an item is `ready` and the item meets the readiness bar and a requirement of the item violates a rule and a dependency on the item exists and another item has the dependency and the item is `ready` and the item meets the readiness bar and the item displaces another item and the item is `ready` and the item meets the readiness bar and the item has no dependency on an item whose status is not `delivered` and the item does not exceed the review limit, when the person opens a batch, the batches service shall allocate the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x10: agent the review limit (constant), x11: agent the person (constant), x13: service the batches service (constant)]
  while [x1: item, x3: requirement, x4: rule, x5: dependency, x6: item, x7: item]
    status(x1) = `ready`
    meet#2(subject: x1, object: x2)
    of(x3, x1)
    violate(subject: x3, object: x4)
    on(x5, x1)
    exists(x5)
    distinct(x6, x1)
    of(x5, x6)
    status(x6) = `ready`
    meet#2(subject: x6, object: x2)
    distinct(x7, x6)
    displace(subject: x6, object: x7)
    status(x7) = `ready`
    meet#2(subject: x7, object: x2)
    not [x8: dependency, x9: item]
      not
        status(x9) = `delivered`
      on(x8, x9)
      of(x8, x7)
    not
      exceed#4(subject: x7, object: x10)
  when [x12: batch]
    request(e1, batches.open, subject: x11, object: x12)
  response
    request(e2, backlog.allocate, subject: x13, object: x7)
```

## r450
Retires: r193. From: i1521 r450.

```reading
While an item is `ready` and the item meets the readiness bar and the item holds no requirement that retires no requirement id and the item holds a requirement of a capability and a scenario of the item refers to the requirement id of the requirement and the scenario succeeds in a workspace of a batch and the requirement retires the requirement id of a requirement of another capability, when the person opens the batch, the batches service shall not reopen the item.
shall [x2: readiness bar "the readiness bar of the plugin that runs the command" (indexical), x14: agent the person (constant), x15: service the batches service (constant)]
  while [x1: item, x5: requirement, x6: capability, x7: scenario, x8: requirement id, x9: workspace, x10: batch, x11: requirement, x12: capability, x13: requirement id]
    status(x1) = `ready`
    meet#2(subject: x1, object: x2)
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

## r455
From: i1546 r455.

```reading
While the status of a batch is one of `building` or `in-review` and `langgraph` is `installed` and a shipped graph for an operation exists and this specification holds no graph declaration for the operation, when the person runs the batch with the graph runner, the batches service shall keep a graph run of the shipped graph.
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
    param(e1, graph runner, on)
  response [x9: graph run]
    of(x9, x3)
    keep(e2, subject: x8, object: x9)
```

## r456
Retires: r418. From: i1546 r456.

```reading
While a batch is `building` and `langgraph` is `installed` and this specification holds a graph declaration for an operation and a shipped graph for the operation exists, when the person runs the batch with the graph runner, the batches service shall keep a compiled graph for the base revision of the batch and keep a graph run of the compiled graph.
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
    param(e1, graph runner, on)
  response [x9: compiled graph, x10: base revision, x11: graph run]
    of(x10, x1)
    for(x9, x10)
    keep(e2, subject: x8, object: x9)
    of(x11, x9)
    keep(e3, subject: x8, object: x11)
```

## r457
Retires: r419. From: i1546 r457.

```reading
While a batch is `in-review` and `langgraph` is `installed` and this specification holds a graph declaration for an operation and a shipped graph for the operation exists, when the person runs the batch with the graph runner, the batches service shall keep a compiled graph for the base revision of the batch and keep a graph run of the compiled graph.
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
    param(e1, graph runner, on)
  response [x9: compiled graph, x10: base revision, x11: graph run]
    of(x10, x1)
    for(x9, x10)
    keep(e2, subject: x8, object: x9)
    of(x11, x9)
    keep(e3, subject: x8, object: x11)
```

## r458
Retires: r426. From: i1548 r458.

```reading
While no settings file holds a driver setting and `langgraph` is `installed`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `graph runner`.
shall [x3: graph library `langgraph` (constant), x4: agent the person (constant), x6: service the batches service (constant)]
  while
    not [x1: settings file, x2: driver setting]
      in(x2, x1)
    presence(x3) = `installed`
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response [x7: driving instruction]
    chosen driver(x7) = `graph runner`
    return(e2, subject: x6, object: x7)
```

## r459
From: i1548 r459.

```reading
While no settings file holds a driver setting and `langgraph` is `missing`, when the person opens a batch, the batches service shall return a driving instruction whose chosen driver is `batch workflow` and name `langgraph` and the version of `langgraph` that the plugin pins.
shall [x3: graph library `langgraph` (constant), x4: agent the person (constant), x6: service the batches service (constant), x9: plugin "the plugin the request is made with" (indexical)]
  while
    not [x1: settings file, x2: driver setting]
      in(x2, x1)
    presence(x3) = `missing`
  when [x5: batch]
    request(e1, batches.open, subject: x4, object: x5)
  response [x7: driving instruction, x8: version]
    chosen driver(x7) = `batch workflow`
    return(e2, subject: x6, object: x7)
    name(e3, subject: x6, object: x3)
    of(x8, x3)
    pin(subject: x9, object: x8)
    name(e4, subject: x6, object: x8)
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
    break(subject: x3, in: x4)
    not [x5: scenario, x6: item]
      in(x6, x1)
      of(x5, x6)
      break(subject: x5, in: x4)
    in(x7, x1)
    status(x7) = `in-batch`
    of(x8, x7)
    of(x9, x8)
    break(subject: x3, in: x9)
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
        break(subject: x3, in: x16)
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
    break(subject: x3, in: x4)
    not [x5: scenario, x6: item]
      in(x6, x1)
      of(x5, x6)
      break(subject: x5, in: x4)
    not [x7: workspace, x8: task]
      of(x8, x1)
      of(x7, x8)
      break(subject: x3, in: x7)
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
    read(subject: x7, object: x6)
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
    read(subject: x7, object: x6)
    break(subject: x7)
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
    read(subject: x7, object: x6)
    break(subject: x7)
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

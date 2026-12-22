# review-guarantees: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: pr-review#r1, reworded in request words (0.38.0).

```reading
When the batches service submits a batch, `pr-reviewer` shall review the proposed change of the batch.
shall [x1: service the batches service (constant), x3: dispatch `pr-reviewer` (constant)]
  when [x2: batch]
    request(e1, batches.submit, subject: x1, object: x2)
  response [x4: proposed change]
    of(x4, x2)
    request(e2, reviews.review, subject: x3, object: x4)
```

## r3
From: pr-review#r10, reworded in request words (0.38.0).

```reading
`pr-reviewer` shall change only reviews of a proposed change.
shall [x1: dispatch `pr-reviewer` (constant)]
  response
    only [x2: review, x3: proposed change]
      of(x2, x3)
      scope
        change(e1, subject: x1, object: x2)
```

## r4
From: pr-review#r11, reworded in request words (0.38.0).

```reading
While a proposed change of a batch has no review, when `pr-reviewer` reviews the proposed change, `pr-reviewer` shall review every requirement that an item in the batch proposes and every kept change of the batch.
shall [x4: dispatch `pr-reviewer` (constant)]
  while [x1: proposed change, x2: batch]
    of(x1, x2)
    not [x3: review]
      of(x3, x1)
  when
    request(e1, reviews.review, subject: x4, object: x1)
  response
    every [x5: requirement, x6: item]
      in(x6, x2)
      propose(subject: x6, object: x5)
      scope
        request(e2, reviews.review, subject: x4, object: x5)
    every [x7: kept change]
      of(x7, x2)
      scope
        request(e3, reviews.review, subject: x4, object: x7)
```

## r5
From: pr-review#r12, reworded in request words (0.38.0).

```reading
When `pr-reviewer` reviews a proposed change of a batch, `pr-reviewer` shall review only kept changes of the batch.
shall [x1: dispatch `pr-reviewer` (constant)]
  when [x2: proposed change, x3: batch]
    of(x2, x3)
    request(e1, reviews.review, subject: x1, object: x2)
  response
    only [x4: kept change]
      of(x4, x3)
      scope
        request(e2, reviews.review, subject: x1, object: x4)
```

## r6
From: pr-review#r18, reworded in request words (0.38.0).

```reading
While the triage of a review finding on the proposed change of a batch is `fix now`, when a session concludes a review of the batch, the reviews service shall set the status of the batch to `building`.
shall [x6: service the reviews service (constant)]
  while [x1: review finding, x2: batch, x3: proposed change]
    of(x3, x2)
    on(x1, x3)
    triage(x1) = `fix now`
  when [x4: session, x5: review]
    of(x5, x2)
    request(e1, reviews.conclude, subject: x4, object: x5)
  response
    initiates(e2, subject: x6, status(x2) = `building`)
```

## r7
From: pr-review#r19, reworded in request words (0.38.0).

```reading
While the triage of a review finding on a proposed change is `fix now`, when `pr-reviewer` reviews the proposed change, `pr-reviewer` shall review every kept change for the review finding.
shall [x3: dispatch `pr-reviewer` (constant)]
  while [x1: review finding, x2: proposed change]
    on(x1, x2)
    triage(x1) = `fix now`
  when
    request(e1, reviews.review, subject: x3, object: x2)
  response
    every [x4: kept change]
      for(x4, x1)
      scope
        request(e2, reviews.review, subject: x3, object: x4)
```

## r8
From: pr-review#r20, reworded in request words (0.38.0).

```reading
While a batch has a proposed change and no review finding on the proposed change whose triage is `fix now` exists, when a session concludes a review of the batch, the reviews service shall set the status of the batch to `awaiting-merge`.
shall [x6: service the reviews service (constant)]
  while [x1: batch, x2: proposed change]
    of(x2, x1)
    not [x3: review finding]
      on(x3, x2)
      triage(x3) = `fix now`
      exists(x3)
  when [x4: session, x5: review]
    of(x5, x1)
    request(e1, reviews.conclude, subject: x4, object: x5)
  response
    initiates(e2, subject: x6, status(x1) = `awaiting-merge`)
```

## r9
From: pr-review#r16, reworded in request words (0.38.0).

```reading
When `pr-reviewer` reviews a proposed change, `pr-reviewer` shall name the grade of every review finding on the proposed change and the triage of every review finding on the proposed change.
shall [x1: dispatch `pr-reviewer` (constant)]
  when [x2: proposed change]
    request(e1, reviews.review, subject: x1, object: x2)
  response
    every [x3: review finding]
      on(x3, x2)
      scope [x4: grade]
        grade(x3) = x4
        name(e2, subject: x1, object: x4)
    every [x5: review finding]
      on(x5, x2)
      scope [x6: triage]
        triage(x5) = x6
        name(e3, subject: x1, object: x6)
```

## r10
From: b492 r10.

```reading
While the workspace of a batch holds a base merge and the proposed change of the batch has a review and no review finding on the proposed change whose triage is `fix now` exists, when `pr-reviewer` reviews the proposed change, `pr-reviewer` shall review only the base merge.
shall [x7: dispatch `pr-reviewer` (constant)]
  while [x1: batch, x2: workspace, x3: base merge, x4: proposed change, x5: review]
    of(x2, x1)
    in(x3, x2)
    of(x4, x1)
    of(x5, x4)
    not [x6: review finding]
      on(x6, x4)
      triage(x6) = `fix now`
      exists(x6)
  when
    request(e1, reviews.review, subject: x7, object: x4)
  response
    only
      scope
        request(e2, reviews.review, subject: x7, object: x3)
```

## r12
From: b597 r12.

```reading
While a design-decision is `superseded`, when `pr-reviewer` reviews a proposed change, `pr-reviewer` shall not review the design-decision.
shall [x2: dispatch `pr-reviewer` (constant)]
  while [x1: design-decision]
    status(x1) = `superseded`
  when [x3: proposed change]
    request(e1, reviews.review, subject: x2, object: x3)
  response
    not
      request(e2, reviews.review, subject: x2, object: x1)
```

## r13
From: b697 r13.

```reading
When a session concludes a review of a batch, the reviews service shall keep a review of the batch that holds the reply of `pr-reviewer`.
shall [x4: service the reviews service (constant), x6: dispatch `pr-reviewer` (constant)]
  when [x1: session, x2: review, x3: batch]
    of(x2, x3)
    request(e1, reviews.conclude, subject: x1, object: x2)
  response [x5: review, x7: reply]
    of(x5, x3)
    of(x7, x6)
    in(x7, x5)
    keep(e2, subject: x4, object: x5)
```

## r14
From: i1235 r14.

```reading
While a review folder of a batch holds a findings file and the findings file holds a reply and the reply holds a review finding and the triage of the review finding is not `fix now` and the review finding cites an item that the batch does not hold, when a session concludes a review of the batch, the reviews service shall keep a review of the batch that holds a review finding that cites no item and notify the session of the review finding and the item.
shall [x9: service the reviews service (constant)]
  while [x1: review folder, x2: batch, x3: findings file, x4: reply, x5: review finding, x6: item]
    of(x1, x2)
    in(x3, x1)
    in(x4, x3)
    in(x5, x4)
    not
      triage(x5) = `fix now`
    not
      in(x6, x2)
    cite#2(subject: x5, object: x6)
  when [x7: session, x8: review]
    of(x8, x2)
    request(e1, reviews.conclude, subject: x7, object: x8)
  response [x10: review, x11: review finding]
    of(x10, x2)
    not [x12: item]
      cite#2(subject: x11, object: x12)
    in(x11, x10)
    keep(e2, subject: x9, object: x10)
    notify(e3, subject: x9, object: x7, of: x11)
    notify(e4, subject: x9, object: x7, of: x6)
```

## r15
From: i1288 r15.

```reading
While a review folder of a batch holds a review brief for the head of the batch, when the driver reviews the proposed change of the batch, the reviews service shall keep a findings file in the review folder that holds a reply of `pr-reviewer` that follows the review brief and return a review that holds the reply.
shall [x5: agent the driver (constant), x7: service the reviews service (constant), x10: dispatch `pr-reviewer` (constant)]
  while [x1: review folder, x2: batch, x3: review brief, x4: head]
    of(x1, x2)
    of(x4, x2)
    for(x3, x4)
    in(x3, x1)
  when [x6: proposed change]
    of(x6, x2)
    request(e1, reviews.review, subject: x5, object: x6)
  response [x8: findings file, x9: reply, x11: review]
    in(x8, x1)
    of(x9, x10)
    follow(subject: x9, object: x3)
    in(x9, x8)
    keep(e2, subject: x7, object: x8)
    in(x9, x11)
    return(e3, subject: x7, object: x11)
```

## r16
From: i1387 r16.

```reading
While a review of a batch confirms a review finding and the review holds a status reason for the review finding, when a session concludes the review, the reviews service shall keep the review that holds the status reason and set the status of the review finding to `fixed`.
shall [x6: service the reviews service (constant)]
  while [x1: review, x2: batch, x3: review finding, x4: status reason]
    of(x1, x2)
    confirm(subject: x1, object: x3)
    for(x4, x3)
    in(x4, x1)
  when [x5: session]
    request(e1, reviews.conclude, subject: x5, object: x1)
  response
    in(x4, x1)
    keep(e2, subject: x6, object: x1)
    initiates(e3, subject: x6, status(x3) = `fixed`)
```

## r18
From: i1428 r18.

```reading
While a review folder of a batch holds a findings file and the findings file holds a reply and the reply holds a review finding and the review finding cites an item in the batch and the review finding holds the title of the item, when a session concludes a review of the batch, the reviews service shall keep a review of the batch that holds a review finding that cites the item.
shall [x10: service the reviews service (constant)]
  while [x1: review folder, x2: batch, x3: findings file, x4: reply, x5: review finding, x6: item, x7: title]
    of(x1, x2)
    in(x3, x1)
    in(x4, x3)
    in(x5, x4)
    in(x6, x2)
    cite#2(subject: x5, object: x6)
    of(x7, x6)
    in(x7, x5)
  when [x8: session, x9: review]
    of(x9, x2)
    request(e1, reviews.conclude, subject: x8, object: x9)
  response [x11: review, x12: review finding]
    of(x11, x2)
    cite#2(subject: x12, object: x6)
    in(x12, x11)
    keep(e2, subject: x10, object: x11)
```

## r19
Retires: r17. From: i1494 r19.

```reading
While a review folder of a batch holds a findings file that holds a reply and the reply does not conform to the findings form, if a session concludes a review of the batch, then the reviews service shall refuse the request and name the reply, every slip in the reply and the `reply outside the findings form` reason.
shall [x5: artifact the findings form (constant), x8: service the reviews service (constant), x9: request "the request the trigger makes" (indexical), x11: reason `reply outside the findings form` (parameter)]
  while [x1: review folder, x2: batch, x3: findings file, x4: reply]
    of(x1, x2)
    in(x4, x3)
    in(x3, x1)
    not
      conforms(x4, x5)
  if [x6: session, x7: review]
    of(x7, x2)
    request(e1, reviews.conclude, subject: x6, object: x7)
  response
    refuse(e2, subject: x8, object: x9)
    name(e3, subject: x8, object: x4)
    every [x10: slip]
      in(x10, x4)
      scope
        name(e4, subject: x8, object: x10)
    name(e5, subject: x8, object: x11)
```

## r20
From: i1494 r20.

```reading
While a review folder of a batch holds a findings file that holds a reply and the reply holds a review finding that has a place and the proposed change of the batch does not hold the place, if a session concludes a review of the batch, then the reviews service shall refuse the request and name the review finding, the place and the `reply outside the findings form` reason.
shall [x10: service the reviews service (constant), x11: request "the request the trigger makes" (indexical), x12: reason `reply outside the findings form` (parameter)]
  while [x1: review folder, x2: batch, x3: findings file, x4: reply, x5: review finding, x6: place, x7: proposed change]
    of(x1, x2)
    in(x4, x3)
    in(x3, x1)
    of(x6, x5)
    in(x5, x4)
    of(x7, x2)
    not
      in(x6, x7)
  if [x8: session, x9: review]
    of(x9, x2)
    request(e1, reviews.conclude, subject: x8, object: x9)
  response
    refuse(e2, subject: x10, object: x11)
    name(e3, subject: x10, object: x5)
    name(e4, subject: x10, object: x6)
    name(e5, subject: x10, object: x12)
```

## r21
From: i1494 r21.

```reading
While a review folder of a batch holds a findings file that holds a reply and the reply holds a review finding and the triage of the review finding is `fix now` and the review finding cites no item in the batch, if a session concludes a review of the batch, then the reviews service shall refuse the request and name the review finding and the `reply outside the findings form` reason.
shall [x9: service the reviews service (constant), x10: request "the request the trigger makes" (indexical), x11: reason `reply outside the findings form` (parameter)]
  while [x1: review folder, x2: batch, x3: findings file, x4: reply, x5: review finding]
    of(x1, x2)
    in(x4, x3)
    in(x3, x1)
    in(x5, x4)
    triage(x5) = `fix now`
    not [x6: item]
      in(x6, x2)
      cite#2(subject: x5, object: x6)
  if [x7: session, x8: review]
    of(x8, x2)
    request(e1, reviews.conclude, subject: x7, object: x8)
  response
    refuse(e2, subject: x9, object: x10)
    name(e3, subject: x9, object: x5)
    name(e4, subject: x9, object: x11)
```

## r22
From: i1494 r22.

```reading
While a review folder of a batch holds a review brief for the head of the batch and the review folder holds a findings file that holds a reply of a dispatch, when the driver mends a review of the batch with a slip in the reply, the reviews service shall keep a findings file in the review folder that holds a reply of the dispatch that follows the review brief and return a review that holds the reply.
shall [x8: agent the driver (constant), x11: service the reviews service (constant)]
  while [x1: review folder, x2: batch, x3: review brief, x4: head, x5: findings file, x6: reply, x7: dispatch]
    of(x1, x2)
    of(x4, x2)
    for(x3, x4)
    in(x3, x1)
    of(x6, x7)
    in(x6, x5)
    in(x5, x1)
  when [x9: review, x10: slip]
    of(x9, x2)
    in(x10, x6)
    request(e1, reviews.mend, subject: x8, object: x9)
    param(e1, slip, x10)
  response [x12: findings file, x13: reply, x14: review]
    in(x12, x1)
    of(x13, x7)
    follow(subject: x13, object: x3)
    in(x13, x12)
    keep(e2, subject: x11, object: x12)
    in(x13, x14)
    return(e3, subject: x11, object: x14)
```

## r23
From: i1658 r23.

```reading
While a reply conforms to the findings form, when a session reads the reply, the reviews service shall return the triage of every review finding in the reply and the place of every review finding in the reply.
shall [x2: artifact the findings form (constant), x4: service the reviews service (constant)]
  while [x1: reply]
    conforms(x1, x2)
  when [x3: session]
    request(e1, reviews.read, subject: x3, object: x1)
  response
    every [x5: review finding]
      in(x5, x1)
      scope [x6: triage]
        triage(x5) = x6
        return(e2, subject: x4, object: x6)
    every [x7: review finding]
      in(x7, x1)
      scope [x8: place]
        of(x8, x7)
        return(e3, subject: x4, object: x8)
```

## r24
From: i1658 r24.

```reading
While a reply does not conform to the findings form, if a session reads the reply, then the reviews service shall refuse the request and name the reply, every slip in the reply and the `reply outside the findings form` reason.
shall [x2: artifact the findings form (constant), x4: service the reviews service (constant), x5: request "the request the trigger makes" (indexical), x7: reason `reply outside the findings form` (parameter)]
  while [x1: reply]
    not
      conforms(x1, x2)
  if [x3: session]
    request(e1, reviews.read, subject: x3, object: x1)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    every [x6: slip]
      in(x6, x1)
      scope
        name(e4, subject: x4, object: x6)
    name(e5, subject: x4, object: x7)
```

## r25
From: i1792 r25.

```reading
While a review of a batch holds a review finding and the review finding is `open`, when a session reads the findings of the batch, the reviews service shall return the review finding that conforms to the read object form and the finding text of the review finding.
shall [x5: service the reviews service (constant), x6: artifact the read object form (constant)]
  while [x1: review, x2: batch, x3: review finding]
    of(x1, x2)
    in(x3, x1)
    status(x3) = `open`
  when [x4: session]
    request(e1, reviews.read findings, subject: x4, the findings of: x2)
  response [x7: finding text]
    conforms(x3, x6)
    return(e2, subject: x5, object: x3)
    of(x7, x3)
    return(e3, subject: x5, object: x7)
```

## r26
From: i1792 r26.

```reading
While a review of a batch holds a review finding and the review finding is `open` and the review finding has a place and the place has an excerpt, when a session reads the findings of the batch, the reviews service shall return the excerpt of the place.
shall [x7: service the reviews service (constant)]
  while [x1: review, x2: batch, x3: review finding, x4: place, x5: excerpt]
    of(x1, x2)
    in(x3, x1)
    status(x3) = `open`
    of(x4, x3)
    of(x5, x4)
  when [x6: session]
    request(e1, reviews.read findings, subject: x6, the findings of: x2)
  response [x8: excerpt]
    of(x8, x4)
    return(e2, subject: x7, object: x8)
```

## r27
From: i1792 r27.

```reading
While a review of a batch holds a review finding and the review finding is not `open`, when a session reads the findings of the batch, the reviews service shall not return the review finding.
shall [x5: service the reviews service (constant)]
  while [x1: review, x2: batch, x3: review finding]
    of(x1, x2)
    in(x3, x1)
    not
      status(x3) = `open`
  when [x4: session]
    request(e1, reviews.read findings, subject: x4, the findings of: x2)
  response
    not
      return(e2, subject: x5, object: x3)
```

## r28
From: i1792 r28.

```reading
While a batch exists and no review of the batch holds a review finding whose status is `open`, when a session reads the findings of the batch, the reviews service shall return no review finding.
shall [x5: service the reviews service (constant)]
  while [x1: batch]
    exists(x1)
    not [x2: review, x3: review finding]
      of(x2, x1)
      status(x3) = `open`
      in(x3, x2)
  when [x4: session]
    request(e1, reviews.read findings, subject: x4, the findings of: x1)
  response
    not [x6: review finding]
      return(e2, subject: x5, object: x6)
```

## r29
From: i1792 r29.

```reading
While a review of a batch holds a review finding, when a session reads the review finding from the batch, the reviews service shall return the review finding that conforms to the read object form and the finding text of the review finding.
shall [x5: service the reviews service (constant), x6: artifact the read object form (constant)]
  while [x1: review, x2: batch, x3: review finding]
    of(x1, x2)
    in(x3, x1)
  when [x4: session]
    request(e1, reviews.read findings, subject: x4, object: x3, from: x2)
  response [x7: finding text]
    conforms(x3, x6)
    return(e2, subject: x5, object: x3)
    of(x7, x3)
    return(e3, subject: x5, object: x7)
```

## r30
From: i1792 r30.

```reading
While a review of a batch holds a review finding and the review finding has a place and the place has an excerpt, when a session reads the review finding from the batch, the reviews service shall return the excerpt of the place.
shall [x7: service the reviews service (constant)]
  while [x1: review, x2: batch, x3: review finding, x4: place, x5: excerpt]
    of(x1, x2)
    in(x3, x1)
    of(x4, x3)
    of(x5, x4)
  when [x6: session]
    request(e1, reviews.read findings, subject: x6, object: x3, from: x2)
  response [x8: excerpt]
    of(x8, x4)
    return(e2, subject: x7, object: x8)
```

## r31
From: i1792 r31.

```reading
While a batch exists and a review finding exists and no review of the batch holds the review finding, if a session reads the review finding from the batch, then the reviews service shall refuse the request and name the review finding and the `review finding outside the batch` reason.
shall [x5: service the reviews service (constant), x6: request "the request the trigger makes" (indexical), x7: reason `review finding outside the batch` (parameter)]
  while [x1: batch, x2: review finding]
    exists(x1)
    exists(x2)
    not [x3: review]
      of(x3, x1)
      in(x2, x3)
  if [x4: session]
    request(e1, reviews.read findings, subject: x4, object: x2, from: x1)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x2)
    name(e4, subject: x5, object: x7)
```

## r32
Retires: r11. From: i1861 r32.

```reading
While a review brief holds a design-decision and the design-decision is `accepted`, when `pr-reviewer` reviews a proposed change, `pr-reviewer` shall review the design-decision.
shall [x3: dispatch `pr-reviewer` (constant)]
  while [x1: review brief, x2: design-decision]
    in(x2, x1)
    status(x2) = `accepted`
  when [x4: proposed change]
    request(e1, reviews.review, subject: x3, object: x4)
  response
    request(e2, reviews.review, subject: x3, object: x2)
```

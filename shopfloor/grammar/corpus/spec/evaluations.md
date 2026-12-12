# evaluations: every live line with its intended reading

## r1
From: i1480 r1.

```reading
When the person compares the variation of an evaluation with the baseline of the evaluation, the measurement service shall return the verdict of the quality of the evaluation, the verdict of the cost of the evaluation and the verdict of the duration of the evaluation.
shall [x1: agent the person (constant), x5: service the measurement service (constant)]
  when [x2: evaluation, x3: variation, x4: baseline]
    of(x3, x2)
    of(x4, x2)
    request(e1, measurement.compare arms, subject: x1, object: x3, with: x4)
  response [x6: quality, x7: verdict, x8: cost, x9: verdict, x10: duration, x11: verdict]
    of(x6, x2)
    of(x7, x6)
    return(e2, subject: x5, object: x7)
    of(x8, x2)
    of(x9, x8)
    return(e3, subject: x5, object: x9)
    of(x10, x2)
    of(x11, x10)
    return(e4, subject: x5, object: x11)
```

## r2
From: i1480 r2.

```reading
While an evaluation has a standard task and an arm in the evaluation has fewer than five attempts of the standard task, when the person compares the variation of the evaluation with the baseline of the evaluation, the measurement service shall set the standing of every verdict of the evaluation to `inconclusive`.
shall [x5: agent the person (constant), x8: service the measurement service (constant)]
  while [x1: evaluation, x2: standard task, x3: arm]
    of(x2, x1)
    in(x3, x1)
    count fewer than 5 [x4: attempt]
      of(x4, x2)
      scope
        of(x4, x3)
  when [x6: variation, x7: baseline]
    of(x6, x1)
    of(x7, x1)
    request(e1, measurement.compare arms, subject: x5, object: x6, with: x7)
  response
    every [x9: verdict]
      of(x9, x1)
      scope
        initiates(e2, subject: x8, standing(x9) = `inconclusive`)
```

## r3
From: i1480 r3.

```reading
While an attempt of an evaluation is `broken`, when the person compares the variation of the evaluation with the baseline of the evaluation, the measurement service shall set the result of the attempt to `not passed` and name the attempt.
shall [x3: agent the person (constant), x6: service the measurement service (constant)]
  while [x1: attempt, x2: evaluation]
    of(x1, x2)
    state(x1) = `broken`
  when [x4: variation, x5: baseline]
    of(x4, x2)
    of(x5, x2)
    request(e1, measurement.compare arms, subject: x3, object: x4, with: x5)
  response
    initiates(e2, subject: x6, result(x1) = `not passed`)
    name(e3, subject: x6, object: x1)
```

## r4
From: i1480 r4.

```reading
While an attempt of an evaluation is `not run`, when the person compares the variation of the evaluation with the baseline of the evaluation, the measurement service shall name the attempt.
shall [x3: agent the person (constant), x6: service the measurement service (constant)]
  while [x1: attempt, x2: evaluation]
    of(x1, x2)
    state(x1) = `not run`
  when [x4: variation, x5: baseline]
    of(x4, x2)
    of(x5, x2)
    request(e1, measurement.compare arms, subject: x3, object: x4, with: x5)
  response
    name(e2, subject: x6, object: x1)
```

## r6
From: i1480 r6.

```reading
While a standard task of an evaluation calls for no question and an attempt of the standard task is `finished` and the attempt has a question, when the person compares the variation of the evaluation with the baseline of the evaluation, the measurement service shall set the result of the attempt to `not passed`.
shall [x6: agent the person (constant), x9: service the measurement service (constant)]
  while [x1: standard task, x2: evaluation, x4: attempt, x5: question]
    of(x1, x2)
    not [x3: question]
      call(subject: x1, for: x3)
    of(x4, x1)
    state(x4) = `finished`
    of(x5, x4)
  when [x7: variation, x8: baseline]
    of(x7, x2)
    of(x8, x2)
    request(e1, measurement.compare arms, subject: x6, object: x7, with: x8)
  response
    initiates(e2, subject: x9, result(x4) = `not passed`)
```

## r7
Retires: r5. From: i1498 r7.

```reading
While a standard task of an evaluation calls for a question and an attempt of the standard task is `finished` and the attempt has a question and the attempt meets the hidden check of the standard task, when the person compares the variation of the evaluation with the baseline of the evaluation, the measurement service shall set the result of the attempt to `passed`.
shall [x7: agent the person (constant), x10: service the measurement service (constant)]
  while [x1: standard task, x2: evaluation, x3: question, x4: attempt, x5: question, x6: hidden check]
    of(x1, x2)
    call(subject: x1, for: x3)
    of(x4, x1)
    state(x4) = `finished`
    of(x5, x4)
    of(x6, x1)
    meet(subject: x4, object: x6)
  when [x8: variation, x9: baseline]
    of(x8, x2)
    of(x9, x2)
    request(e1, measurement.compare arms, subject: x7, object: x8, with: x9)
  response
    initiates(e2, subject: x10, result(x4) = `passed`)
```

## r8
From: i1498 r8.

```reading
While a standard task of an evaluation calls for a question and an attempt of the standard task is `finished` and the attempt has a question and the attempt meets no hidden check, when the person compares the variation of the evaluation with the baseline of the evaluation, the measurement service shall set the result of the attempt to `not passed`.
shall [x7: agent the person (constant), x10: service the measurement service (constant)]
  while [x1: standard task, x2: evaluation, x3: question, x4: attempt, x5: question]
    of(x1, x2)
    call(subject: x1, for: x3)
    of(x4, x1)
    state(x4) = `finished`
    of(x5, x4)
    not [x6: hidden check]
      meet(subject: x4, object: x6)
  when [x8: variation, x9: baseline]
    of(x8, x2)
    of(x9, x2)
    request(e1, measurement.compare arms, subject: x7, object: x8, with: x9)
  response
    initiates(e2, subject: x10, result(x4) = `not passed`)
```

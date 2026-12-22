# universal: every live condition with its intended reading (b240)

## U17
Retires: U12. Reworded in request words (0.38.0).

```reading
If a service refuses a request, then the service shall name a reason and change nothing.
shall []
  if [x1: service, x2: request]
    refuse(e1, subject: x1, object: x2)
  response [x3: reason]
    name(e2, subject: x1, object: x3)
    not [x4: thing]
      change(e3, subject: x1, object: x4)
```

## U18
Retires: U14. Reworded in request words (0.38.0).

```reading
A session shall not change an item.
shall []
  response [x1: session]
    not [x2: item]
      change(e1, subject: x1, object: x2)
```

## U19
Retires: U15. Reworded in request words (0.38.0).

```reading
While a session has a workspace, the session shall change only files in the workspace.
shall []
  while [x1: session, x2: workspace]
    of(x2, x1)
  response
    only [x3: file]
      in(x3, x2)
      scope
        change(e1, subject: x1, object: x3)
```

## U20
From: b60 U20.

```reading
While this repository is in the workspace of a task, if a service keeps a kept change, then the service shall refuse the request and name the task.
shall [x1: repository "the repository the request is made in" (indexical), x6: request "the request the trigger makes" (indexical)]
  while [x2: task, x3: workspace]
    of(x3, x2)
    in(x1, x3)
  if [x4: service, x5: kept change]
    keep(e1, subject: x4, object: x5)
  response
    refuse(e2, subject: x4, object: x6)
    name(e3, subject: x4, object: x2)
```

## U21
From: i1590 U21.

```reading
A page always has a search box.
always []
  holds [x1: page, x2: search box]
    of(x2, x1)
```

## U22
From: i1590 U22.

```reading
A page always has a link for the front page.
always [x3: front page "the front page of the shop the request is made in" (indexical)]
  holds [x1: page, x2: link]
    for(x2, x3)
    of(x2, x1)
```

## U23
From: i1545 U23.

```reading
A job never depends on the job.
never []
  holds [x1: job]
    depend on(subject: x1, object: x1)
```

## U24
From: i1893 U24.

```reading
While a concurrent change touches a file, when a service keeps a kept change, the service shall keep the concurrent change.
shall []
  while [x1: concurrent change, x2: file]
    touch(subject: x1, object: x2)
  when [x3: service, x4: kept change]
    keep(e1, subject: x3, object: x4)
  response
    keep(e2, subject: x3, object: x1)
```

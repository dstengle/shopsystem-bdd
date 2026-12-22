# specification-reading: every live line with its intended reading

## r3
From: i1866 r3.

```reading
While a search phrase matches a requirement of a capability, when a session reads the capability with the search phrase, the specification service shall return the requirement.
shall [x5: service the specification service (constant)]
  while [x1: search phrase, x2: requirement, x3: capability]
    of(x2, x3)
    match#4(subject: x1, object: x2)
  when [x4: session]
    request(e1, specification.read capability, subject: x4, object: x3)
    param(e1, search phrase, x1)
  response
    return(e2, subject: x5, object: x2)
```

## r4
From: i1866 r4.

```reading
While a capability has a requirement that a search phrase does not match, when a session reads the capability with the search phrase, the specification service shall not return the requirement.
shall [x5: service the specification service (constant)]
  while [x1: capability, x2: requirement, x3: search phrase]
    not
      match#4(subject: x3, object: x2)
    of(x2, x1)
  when [x4: session]
    request(e1, specification.read capability, subject: x4, object: x1)
    param(e1, search phrase, x3)
  response
    not
      return(e2, subject: x5, object: x2)
```

# specification-reading: every live line with its intended reading

## r1
From: i1866 r1.

```reading
When a session reads a capability without a section and a search phrase, the specification service shall return the capability.
shall [x3: service the specification service (constant)]
  when [x1: session, x2: capability]
    request(e1, specification.read capability, subject: x1, object: x2)
    noparam(e1, section)
    noparam(e1, search phrase)
  response
    return(e2, subject: x3, object: x2)
```

## r2
From: i1866 r2.

```reading
When a session reads a capability with a section of the capability, the specification service shall return the section.
shall [x4: service the specification service (constant)]
  when [x1: session, x2: capability, x3: section]
    of(x3, x2)
    request(e1, specification.read capability, subject: x1, object: x2)
    param(e1, section, x3)
  response
    return(e2, subject: x4, object: x3)
```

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

## r5
From: i1866 r5.

```reading
If a session reads a capability that does not exist, then the specification service shall refuse the request and name the capability.
shall [x3: service the specification service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: capability]
    not
      exists(x2)
    request(e1, specification.read capability, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r6
From: i1866 r6.

```reading
If a session reads a capability with a section that the capability does not have, then the specification service shall refuse the request and name the section.
shall [x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: capability, x3: section]
    not
      of(x3, x2)
    request(e1, specification.read capability, subject: x1, object: x2)
    param(e1, section, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r7
From: i1866 r7.

```reading
When a session reads a module without a section and an element, the specification service shall return the module.
shall [x3: service the specification service (constant)]
  when [x1: session, x2: module]
    request(e1, specification.read module, subject: x1, object: x2)
    noparam(e1, section)
    noparam(e1, element)
  response
    return(e2, subject: x3, object: x2)
```

## r8
From: i1866 r8.

```reading
When a session reads a module with a section of the module, the specification service shall return the section.
shall [x4: service the specification service (constant)]
  when [x1: session, x2: module, x3: section]
    of(x3, x2)
    request(e1, specification.read module, subject: x1, object: x2)
    param(e1, section, x3)
  response
    return(e2, subject: x4, object: x3)
```

## r9
From: i1866 r9.

```reading
When a session reads a module with an element in the module, the specification service shall return the element.
shall [x4: service the specification service (constant)]
  when [x1: session, x2: module, x3: element]
    in(x3, x2)
    request(e1, specification.read module, subject: x1, object: x2)
    param(e1, element, x3)
  response
    return(e2, subject: x4, object: x3)
```

## r10
From: i1866 r10.

```reading
If a session reads a module that does not exist, then the specification service shall refuse the request and name the module.
shall [x3: service the specification service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: module]
    not
      exists(x2)
    request(e1, specification.read module, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r11
From: i1866 r11.

```reading
If a session reads a module with a section that the module does not have, then the specification service shall refuse the request and name the section.
shall [x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: module, x3: section]
    not
      of(x3, x2)
    request(e1, specification.read module, subject: x1, object: x2)
    param(e1, section, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r12
From: i1866 r12.

```reading
If a session reads a module with an element that the module does not hold, then the specification service shall refuse the request and name the element.
shall [x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: module, x3: element]
    not
      in(x3, x2)
    request(e1, specification.read module, subject: x1, object: x2)
    param(e1, element, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r13
From: i1866 r13.

```reading
When a session reads the terms of a module, the specification service shall return every term in the module.
shall [x3: service the specification service (constant)]
  when [x1: session, x2: module]
    request(e1, specification.read terms, subject: x1, the terms of: x2)
  response
    every [x4: term]
      in(x4, x2)
      scope
        return(e2, subject: x3, object: x4)
```

## r14
From: i1866 r14.

```reading
If a session reads the terms of a module that does not exist, then the specification service shall refuse the request and name the module.
shall [x3: service the specification service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: module]
    not
      exists(x2)
    request(e1, specification.read terms, subject: x1, the terms of: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r15
From: i1866 r15.

```reading
When a session reads an adapter contract without a contract table, the specification service shall return the adapter contract.
shall [x3: service the specification service (constant)]
  when [x1: session, x2: adapter contract]
    request(e1, specification.read adapter contract, subject: x1, object: x2)
    noparam(e1, contract table)
  response
    return(e2, subject: x3, object: x2)
```

## r16
From: i1866 r16.

```reading
When a session reads an adapter contract with a contract table in the adapter contract, the specification service shall return the contract table.
shall [x4: service the specification service (constant)]
  when [x1: session, x2: adapter contract, x3: contract table]
    in(x3, x2)
    request(e1, specification.read adapter contract, subject: x1, object: x2)
    param(e1, contract table, x3)
  response
    return(e2, subject: x4, object: x3)
```

## r17
From: i1866 r17.

```reading
If a session reads an adapter contract that does not exist, then the specification service shall refuse the request and name the adapter contract.
shall [x3: service the specification service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: adapter contract]
    not
      exists(x2)
    request(e1, specification.read adapter contract, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r18
From: i1866 r18.

```reading
If a session reads an adapter contract with a contract table that the adapter contract does not hold, then the specification service shall refuse the request and name the contract table.
shall [x4: service the specification service (constant), x5: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: adapter contract, x3: contract table]
    not
      in(x3, x2)
    request(e1, specification.read adapter contract, subject: x1, object: x2)
    param(e1, contract table, x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x3)
```

## r19
From: i1866 r19.

```reading
When a session reads a product, the specification service shall return the product.
shall [x3: service the specification service (constant)]
  when [x1: session, x2: product]
    request(e1, specification.read product, subject: x1, object: x2)
  response
    return(e2, subject: x3, object: x2)
```

## r20
From: i1866 r20.

```reading
If a session reads a product that does not exist, then the specification service shall refuse the request and name the product.
shall [x3: service the specification service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: product]
    not
      exists(x2)
    request(e1, specification.read product, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r21
From: i1866 r21.

```reading
When a session reads a settings file, the specification service shall return the settings file.
shall [x3: service the specification service (constant)]
  when [x1: session, x2: settings file]
    request(e1, specification.read settings file, subject: x1, object: x2)
  response
    return(e2, subject: x3, object: x2)
```

## r22
From: i1866 r22.

```reading
If a session reads a settings file that does not exist, then the specification service shall refuse the request and name the settings file.
shall [x3: service the specification service (constant), x4: request "the request the trigger makes" (indexical)]
  if [x1: session, x2: settings file]
    not
      exists(x2)
    request(e1, specification.read settings file, subject: x1, object: x2)
  response
    refuse(e2, subject: x3, object: x4)
    name(e3, subject: x3, object: x2)
```

## r23
From: i1866 r23.

```reading
When a session reads an index file, the specification service shall return the index file.
shall [x3: service the specification service (constant)]
  when [x1: session, x2: index file]
    request(e1, specification.read index file, subject: x1, object: x2)
  response
    return(e2, subject: x3, object: x2)
```

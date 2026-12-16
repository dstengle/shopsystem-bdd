# toolchain: every live line with its intended reading (the domain contract, 0.38.0)

## r1
From: analysis-tools#r36, reworded in request words (0.38.0).

```reading
When the person probes the toolchain with a Python interpreter, the toolchain service shall return the Python interpreter.
shall [x1: agent the person (constant), x2: toolchain "the toolchain of this repository" (indexical), x4: service the toolchain service (constant)]
  when [x3: Python interpreter]
    request(e1, toolchain.probe, subject: x1, object: x2)
    param(e1, Python interpreter, x3)
  response
    return(e2, subject: x4, object: x3)
```

## r2
From: analysis-tools#r37, reworded in request words (0.38.0).

```reading
While the `.venv/bin/python` Python interpreter exists, when the person probes the toolchain without a Python interpreter, the toolchain service shall return the `.venv/bin/python` Python interpreter.
shall [x1: Python interpreter `.venv/bin/python` (parameter), x2: agent the person (constant), x3: toolchain "the toolchain of this repository" (indexical), x4: service the toolchain service (constant)]
  while
    exists(x1)
  when
    request(e1, toolchain.probe, subject: x2, object: x3)
    noparam(e1, Python interpreter)
  response
    return(e2, subject: x4, object: x1)
```

## r3
From: analysis-tools#r38, reworded in request words (0.38.0).

```reading
While the `venv/bin/python` Python interpreter exists and the `.venv/bin/python` Python interpreter does not exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return the `venv/bin/python` Python interpreter.
shall [x1: Python interpreter `venv/bin/python` (parameter), x2: Python interpreter `.venv/bin/python` (parameter), x3: agent the person (constant), x4: toolchain "the toolchain of this repository" (indexical), x5: service the toolchain service (constant)]
  while
    exists(x1)
    not
      exists(x2)
  when
    request(e1, toolchain.probe, subject: x3, object: x4)
    noparam(e1, Python interpreter)
  response
    return(e2, subject: x5, object: x1)
```

## r4
From: analysis-tools#r39, reworded in request words (0.38.0).

```reading
While the `$VIRTUAL_ENV/bin/python` Python interpreter exists and the `.venv/bin/python` Python interpreter does not exist and the `venv/bin/python` Python interpreter does not exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return the `$VIRTUAL_ENV/bin/python` Python interpreter.
shall [x1: Python interpreter `$VIRTUAL_ENV/bin/python` (parameter), x2: Python interpreter `.venv/bin/python` (parameter), x3: Python interpreter `venv/bin/python` (parameter), x4: agent the person (constant), x5: toolchain "the toolchain of this repository" (indexical), x6: service the toolchain service (constant)]
  while
    exists(x1)
    not
      exists(x2)
    not
      exists(x3)
  when
    request(e1, toolchain.probe, subject: x4, object: x5)
    noparam(e1, Python interpreter)
  response
    return(e2, subject: x6, object: x1)
```

## r6
From: analysis-tools#r41, reworded in request words (0.38.0).

```reading
While the `.venv/bin/python` Python interpreter exists and the `venv/bin/python` Python interpreter exists, when the person probes the toolchain without a Python interpreter, the toolchain service shall not return the `venv/bin/python` Python interpreter.
shall [x1: Python interpreter `.venv/bin/python` (parameter), x2: Python interpreter `venv/bin/python` (parameter), x3: agent the person (constant), x4: toolchain "the toolchain of this repository" (indexical), x5: service the toolchain service (constant)]
  while
    exists(x1)
    exists(x2)
  when
    request(e1, toolchain.probe, subject: x3, object: x4)
    noparam(e1, Python interpreter)
  response
    not
      return(e2, subject: x5, object: x2)
```

## r8
From: analysis-tools#r8, reworded in request words (0.38.0).

```reading
While an analysis tool is `missing`, when the person probes the toolchain, the toolchain service shall fail the check and name the analysis tool.
shall [x2: agent the person (constant), x3: toolchain "the toolchain of this repository" (indexical), x4: service the toolchain service (constant), x5: check "the check the trigger makes" (indexical)]
  while [x1: analysis tool]
    presence(x1) = `missing`
  when
    request(e1, toolchain.probe, subject: x2, object: x3)
  response
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r9
From: analysis-tools#r42, reworded in request words (0.38.0).

```reading
When the person probes the toolchain with the log, the toolchain service shall return one log line and every analysis tool.
shall [x1: agent the person (constant), x2: toolchain "the toolchain of this repository" (indexical), x3: service the toolchain service (constant)]
  when
    request(e1, toolchain.probe, subject: x1, object: x2)
    param(e1, log, on)
  response
    count exactly 1 [x4: log line]
      scope
        return(e2, subject: x3, object: x4)
    every [x5: analysis tool]
      scope
        return(e3, subject: x3, object: x5)
```

## r10
From: analysis-tools#r43, reworded in request words (0.38.0).

```reading
While the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install every analysis tool whose presence is `missing` and change no dependency file.
shall [x1: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x2: agent the person (constant), x3: toolchain "the toolchain of this repository" (indexical), x4: service the toolchain service (constant)]
  while
    environment(x1) = `virtualenv`
  when
    request(e1, toolchain.install, subject: x2, object: x3)
  response
    every [x5: analysis tool]
      presence(x5) = `missing`
      scope
        request(e2, toolchain.install, subject: x4, object: x5)
    not [x6: dependency file]
      change(e3, subject: x4, object: x6)
```

## r11
From: analysis-tools#r44, reworded in request words (0.38.0).

```reading
While `ruff` is `missing` and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install the version of `ruff` that the plugin pins.
shall [x1: analysis tool `ruff` (constant), x2: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x3: agent the person (constant), x4: toolchain "the toolchain of this repository" (indexical), x5: service the toolchain service (constant), x7: plugin "the plugin the request is made with" (indexical)]
  while
    presence(x1) = `missing`
    environment(x2) = `virtualenv`
  when
    request(e1, toolchain.install, subject: x3, object: x4)
  response [x6: version]
    of(x6, x1)
    pin(subject: x7, object: x6)
    request(e2, toolchain.install, subject: x5, object: x6)
```

## r12
From: analysis-tools#r45, reworded in request words (0.38.0).

```reading
While an analysis tool is `missing` and the environment of the Python interpreter is `system`, if the person installs the toolchain, then the toolchain service shall refuse the request and name the analysis tool.
shall [x2: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x3: agent the person (constant), x4: toolchain "the toolchain of this repository" (indexical), x5: service the toolchain service (constant), x6: request "the request the trigger makes" (indexical)]
  while [x1: analysis tool]
    presence(x1) = `missing`
    environment(x2) = `system`
  if
    request(e1, toolchain.install, subject: x3, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r14
From: analysis-tools#r62, reworded in request words (0.38.0).

```reading
While `coverage` is `missing`, if the person traces a function, then the code analysis service shall refuse the request and name `coverage`.
shall [x1: analysis tool `coverage` (constant), x2: agent the person (constant), x4: service the code analysis service (constant), x5: request "the request the trigger makes" (indexical)]
  while
    presence(x1) = `missing`
  if [x3: function]
    request(e1, code analysis.trace, subject: x2, object: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r15
From: analysis-tools#r63, reworded in request words (0.38.0).

```reading
While `jedi` is `missing`, if the person locates an identifier, then the code analysis service shall refuse the request and name `jedi`.
shall [x1: analysis tool `jedi` (constant), x2: agent the person (constant), x4: service the code analysis service (constant), x5: request "the request the trigger makes" (indexical)]
  while
    presence(x1) = `missing`
  if [x3: identifier]
    request(e1, code analysis.locate, subject: x2, object: x3)
  response
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r16
From: analysis-tools#r66, reworded in request words (0.38.0).

```reading
While `gf-rgl` is `missing` and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install `gf-rgl`.
shall [x1: analysis tool `gf-rgl` (constant), x2: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x3: agent the person (constant), x4: toolchain "the toolchain of this repository" (indexical), x5: service the toolchain service (constant)]
  while
    presence(x1) = `missing`
    environment(x2) = `virtualenv`
  when
    request(e1, toolchain.install, subject: x3, object: x4)
  response
    request(e2, toolchain.install, subject: x5, object: x1)
```

## r17
From: analysis-tools#r67, reworded in request words (0.38.0).

```reading
When the person probes the toolchain, the toolchain service shall return `gf-rgl`.
shall [x1: agent the person (constant), x2: toolchain "the toolchain of this repository" (indexical), x3: service the toolchain service (constant), x4: analysis tool `gf-rgl` (constant)]
  when
    request(e1, toolchain.probe, subject: x1, object: x2)
  response
    return(e2, subject: x3, object: x4)
```

## r18
From: b388 r18.

```reading
While no Python file exists and `gf-rgl` is `missing` and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install `gf-rgl` and complete the request.
shall [x2: analysis tool `gf-rgl` (constant), x3: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x4: agent the person (constant), x5: toolchain "the toolchain of this repository" (indexical), x6: service the toolchain service (constant), x7: request "the request the trigger makes" (indexical)]
  while
    not [x1: Python file]
      exists(x1)
    presence(x2) = `missing`
    environment(x3) = `virtualenv`
  when
    request(e1, toolchain.install, subject: x4, object: x5)
  response
    request(e2, toolchain.install, subject: x6, object: x2)
    complete(e3, subject: x6, object: x7)
```

## r19
From: b388 r19.

```reading
While no Python file exists, when the person probes the toolchain, the toolchain service shall return `gf-rgl` and complete the request.
shall [x2: agent the person (constant), x3: toolchain "the toolchain of this repository" (indexical), x4: service the toolchain service (constant), x5: analysis tool `gf-rgl` (constant), x6: request "the request the trigger makes" (indexical)]
  while
    not [x1: Python file]
      exists(x1)
  when
    request(e1, toolchain.probe, subject: x2, object: x3)
  response
    return(e2, subject: x4, object: x5)
    complete(e3, subject: x4, object: x6)
```

## r20
From: b941 r20.

```reading
While the `<main-checkout>/.venv/bin/python` Python interpreter exists and the `.venv/bin/python` Python interpreter does not exist and the `venv/bin/python` Python interpreter does not exist and the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return the `<main-checkout>/.venv/bin/python` Python interpreter.
shall [x1: Python interpreter `<main-checkout>/.venv/bin/python` (parameter), x2: Python interpreter `.venv/bin/python` (parameter), x3: Python interpreter `venv/bin/python` (parameter), x4: Python interpreter `$VIRTUAL_ENV/bin/python` (parameter), x5: agent the person (constant), x6: toolchain "the toolchain of this repository" (indexical), x7: service the toolchain service (constant)]
  while
    exists(x1)
    not
      exists(x2)
    not
      exists(x3)
    not
      exists(x4)
  when
    request(e1, toolchain.probe, subject: x5, object: x6)
    noparam(e1, Python interpreter)
  response
    return(e2, subject: x7, object: x1)
```

## r21
From: b941 r21.

```reading
While the `<main-checkout>/venv/bin/python` Python interpreter exists and the `<main-checkout>/.venv/bin/python` Python interpreter does not exist and the `.venv/bin/python` Python interpreter does not exist and the `venv/bin/python` Python interpreter does not exist and the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return the `<main-checkout>/venv/bin/python` Python interpreter.
shall [x1: Python interpreter `<main-checkout>/venv/bin/python` (parameter), x2: Python interpreter `<main-checkout>/.venv/bin/python` (parameter), x3: Python interpreter `.venv/bin/python` (parameter), x4: Python interpreter `venv/bin/python` (parameter), x5: Python interpreter `$VIRTUAL_ENV/bin/python` (parameter), x6: agent the person (constant), x7: toolchain "the toolchain of this repository" (indexical), x8: service the toolchain service (constant)]
  while
    exists(x1)
    not
      exists(x2)
    not
      exists(x3)
    not
      exists(x4)
    not
      exists(x5)
  when
    request(e1, toolchain.probe, subject: x6, object: x7)
    noparam(e1, Python interpreter)
  response
    return(e2, subject: x8, object: x1)
```

## r22
Retires: r5. From: b941 r22.

```reading
While the `.venv/bin/python` Python interpreter does not exist and the `venv/bin/python` Python interpreter does not exist and the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist and the `<main-checkout>/.venv/bin/python` Python interpreter does not exist and the `<main-checkout>/venv/bin/python` Python interpreter does not exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return a Python interpreter that executes the `scripts/tools` file.
shall [x1: Python interpreter `.venv/bin/python` (parameter), x2: Python interpreter `venv/bin/python` (parameter), x3: Python interpreter `$VIRTUAL_ENV/bin/python` (parameter), x4: Python interpreter `<main-checkout>/.venv/bin/python` (parameter), x5: Python interpreter `<main-checkout>/venv/bin/python` (parameter), x6: agent the person (constant), x7: toolchain "the toolchain of this repository" (indexical), x8: service the toolchain service (constant), x10: file `scripts/tools` (parameter)]
  while
    not
      exists(x1)
    not
      exists(x2)
    not
      exists(x3)
    not
      exists(x4)
    not
      exists(x5)
  when
    request(e1, toolchain.probe, subject: x6, object: x7)
    noparam(e1, Python interpreter)
  response [x9: Python interpreter]
    execute(subject: x9, object: x10)
    return(e2, subject: x8, object: x9)
```

## r25
From: b1085 r25.

```reading
While a grammar tool is `missing` and this repository holds no index file, when a session starts, the toolchain service shall change nothing.
shall [x2: repository "the repository the request is made in" (indexical), x5: service the toolchain service (constant)]
  while [x1: grammar tool]
    presence(x1) = `missing`
    not [x3: index file]
      in(x3, x2)
  when [x4: session]
    start(e1, subject: x4)
  response
    not [x6: thing]
      change(e2, subject: x5, object: x6)
```

## r28
From: b1085 r28.

```reading
While `gf` is `missing` and `dpkg-deb` does not exist and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install `gf` and complete the request.
shall [x1: grammar tool `gf` (constant), x2: file `dpkg-deb` (constant), x3: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x4: agent the person (constant), x5: toolchain "the toolchain of this repository" (indexical), x6: service the toolchain service (constant), x7: request "the request the trigger makes" (indexical)]
  while
    presence(x1) = `missing`
    not
      exists(x2)
    environment(x3) = `virtualenv`
  when
    request(e1, toolchain.install, subject: x4, object: x5)
  response
    request(e2, toolchain.install, subject: x6, object: x1)
    complete(e3, subject: x6, object: x7)
```

## r33
Retires: r13. From: i1511 r33.

```reading
While an analysis tool is `uninstallable` and the environment of the Python interpreter is `virtualenv`, if the person installs the toolchain, then the toolchain service shall return the pip installation of the analysis tool, refuse the request and name the analysis tool.
shall [x2: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x3: agent the person (constant), x4: toolchain "the toolchain of this repository" (indexical), x5: service the toolchain service (constant), x7: request "the request the trigger makes" (indexical)]
  while [x1: analysis tool]
    presence(x1) = `uninstallable`
    environment(x2) = `virtualenv`
  if
    request(e1, toolchain.install, subject: x3, object: x4)
  response [x6: pip installation]
    of(x6, x1)
    return(e2, subject: x5, object: x6)
    refuse(e3, subject: x5, object: x7)
    name(e4, subject: x5, object: x1)
```

## r34
Retires: r27. From: i1511 r34.

```reading
While a grammar tool is `missing`, if the person parses a requirement, then the language service shall refuse the request and name the grammar tool and the installation of the toolchain.
shall [x2: agent the person (constant), x4: service the language service (constant), x5: request "the request the trigger makes" (indexical), x6: toolchain "the toolchain of this repository" (indexical)]
  while [x1: grammar tool]
    presence(x1) = `missing`
  if [x3: requirement]
    request(e1, language.parse, subject: x2, object: x3)
  response [x7: installation]
    refuse(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
    of(x7, x6)
    name(e4, subject: x4, object: x7)
```

## r35
Retires: r29. From: i1511 r35.

```reading
While `pgf` is `missing` and no analysis tool is `uninstallable` and the management of the Python interpreter is `externally-managed`, if the person installs the toolchain, then the toolchain service shall refuse the request and name the virtualenv creation of the toolchain and the installation of the toolchain.
shall [x1: grammar tool `pgf` (constant), x3: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x4: agent the person (constant), x5: toolchain "the toolchain of this repository" (indexical), x6: service the toolchain service (constant), x7: request "the request the trigger makes" (indexical)]
  while
    presence(x1) = `missing`
    not [x2: analysis tool]
      presence(x2) = `uninstallable`
    management(x3) = `externally-managed`
  if
    request(e1, toolchain.install, subject: x4, object: x5)
  response [x8: virtualenv creation, x9: installation]
    refuse(e2, subject: x6, object: x7)
    of(x8, x5)
    name(e3, subject: x6, object: x8)
    of(x9, x5)
    name(e4, subject: x6, object: x9)
```

## r36
Retires: r30. From: i1511 r36.

```reading
While a grammar tool is `missing` and this repository holds an index file and the platform of the toolchain is `supported`, when a session starts, the toolchain service shall notify the session of the installation of the toolchain and `without asking the person` and change no file.
shall [x2: repository "the repository the request is made in" (indexical), x4: toolchain "the toolchain of this repository" (indexical), x7: service the toolchain service (constant), x9: text `without asking the person` (constant)]
  while [x1: grammar tool, x3: index file, x5: platform]
    presence(x1) = `missing`
    in(x3, x2)
    of(x5, x4)
    support(x5) = `supported`
  when [x6: session]
    start(e1, subject: x6)
  response [x8: installation]
    of(x8, x4)
    notify(e2, subject: x7, object: x6, of: x8)
    notify(e3, subject: x7, object: x6, of: x9)
    not [x10: file]
      change(e4, subject: x7, object: x10)
```

## r37
Retires: r31. From: i1511 r37.

```reading
While a grammar tool has a version that the plugin does not pin and this repository holds an index file and the platform of the toolchain is `supported`, when a session starts, the toolchain service shall notify the session of the installation of the toolchain and `without asking the person` and change no file.
shall [x3: plugin "the plugin the request is made with" (indexical), x4: repository "the repository the request is made in" (indexical), x6: toolchain "the toolchain of this repository" (indexical), x9: service the toolchain service (constant), x11: text `without asking the person` (constant)]
  while [x1: grammar tool, x2: version, x5: index file, x7: platform]
    not
      pin(subject: x3, object: x2)
    of(x2, x1)
    in(x5, x4)
    of(x7, x6)
    support(x7) = `supported`
  when [x8: session]
    start(e1, subject: x8)
  response [x10: installation]
    of(x10, x6)
    notify(e2, subject: x9, object: x8, of: x10)
    notify(e3, subject: x9, object: x8, of: x11)
    not [x12: file]
      change(e4, subject: x9, object: x12)
```

## r38
From: i1552 r38.

```reading
While `gf` is `missing` and the platform is `macos-arm64` and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install `gf` and complete the request.
shall [x1: grammar tool `gf` (constant), x2: platform "the platform the plugin's scripts run on" (indexical), x3: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x4: agent the person (constant), x5: toolchain "the toolchain of this repository" (indexical), x6: service the toolchain service (constant), x7: request "the request the trigger makes" (indexical)]
  while
    presence(x1) = `missing`
    machine(x2) = `macos-arm64`
    environment(x3) = `virtualenv`
  when
    request(e1, toolchain.install, subject: x4, object: x5)
  response
    request(e2, toolchain.install, subject: x6, object: x1)
    complete(e3, subject: x6, object: x7)
```

## r39
From: i1552 r39.

```reading
While the platform is `other-machine` and no analysis tool is `uninstallable`, if the person installs the toolchain, then the toolchain service shall refuse the request and name the platform.
shall [x1: platform "the platform the plugin's scripts run on" (indexical), x3: agent the person (constant), x4: toolchain "the toolchain of this repository" (indexical), x5: service the toolchain service (constant), x6: request "the request the trigger makes" (indexical)]
  while
    machine(x1) = `other-machine`
    not [x2: analysis tool]
      presence(x2) = `uninstallable`
  if
    request(e1, toolchain.install, subject: x3, object: x4)
  response
    refuse(e2, subject: x5, object: x6)
    name(e3, subject: x5, object: x1)
```

## r40
From: i1552 r40.

```reading
While a grammar tool is `missing` and this repository holds an index file and the platform is `macos-arm64`, when a session starts, the toolchain service shall notify the session of the installation of the toolchain and `without asking the person`, not notify the session of the platform note of the toolchain and change no file.
shall [x2: repository "the repository the request is made in" (indexical), x4: platform "the platform the plugin's scripts run on" (indexical), x6: service the toolchain service (constant), x7: toolchain "the toolchain of this repository" (indexical), x9: text `without asking the person` (constant)]
  while [x1: grammar tool, x3: index file]
    presence(x1) = `missing`
    in(x3, x2)
    machine(x4) = `macos-arm64`
  when [x5: session]
    start(e1, subject: x5)
  response [x8: installation, x10: platform note]
    of(x8, x7)
    notify(e2, subject: x6, object: x5, of: x8)
    notify(e3, subject: x6, object: x5, of: x9)
    of(x10, x7)
    not
      notify(e4, subject: x6, object: x5, of: x10)
    not [x11: file]
      change(e5, subject: x6, object: x11)
```

## r41
Retires: r32. From: i1552 r41.

```reading
While a grammar tool is `missing` and this repository holds an index file and the platform is `other-machine`, when a session starts, the toolchain service shall notify the session of the platform note of the toolchain and change no file.
shall [x2: repository "the repository the request is made in" (indexical), x4: platform "the platform the plugin's scripts run on" (indexical), x6: service the toolchain service (constant), x7: toolchain "the toolchain of this repository" (indexical)]
  while [x1: grammar tool, x3: index file]
    presence(x1) = `missing`
    in(x3, x2)
    machine(x4) = `other-machine`
  when [x5: session]
    start(e1, subject: x5)
  response [x8: platform note]
    of(x8, x7)
    notify(e2, subject: x6, object: x5, of: x8)
    not [x9: file]
      change(e3, subject: x6, object: x9)
```

## r42
Retires: r7. From: i1547 r42.

```reading
While no analysis tool is `missing` and `langgraph` is `installed`, when the person probes the toolchain, the toolchain service shall return every analysis tool and complete the request.
shall [x2: graph library `langgraph` (constant), x3: agent the person (constant), x4: toolchain "the toolchain of this repository" (indexical), x5: service the toolchain service (constant), x7: request "the request the trigger makes" (indexical)]
  while
    not [x1: analysis tool]
      presence(x1) = `missing`
    presence(x2) = `installed`
  when
    request(e1, toolchain.probe, subject: x3, object: x4)
  response
    every [x6: analysis tool]
      scope
        return(e2, subject: x5, object: x6)
    complete(e3, subject: x5, object: x7)
```

## r43
From: i1547 r43.

```reading
While `langgraph` is `missing`, when the person installs the toolchain, the toolchain service shall install the version of `langgraph` that the plugin pins.
shall [x1: graph library `langgraph` (constant), x2: agent the person (constant), x3: toolchain "the toolchain of this repository" (indexical), x4: service the toolchain service (constant), x6: plugin "the plugin the request is made with" (indexical)]
  while
    presence(x1) = `missing`
  when
    request(e1, toolchain.install, subject: x2, object: x3)
  response [x5: version]
    of(x5, x1)
    pin(subject: x6, object: x5)
    request(e2, toolchain.install, subject: x4, object: x5)
```

## r44
From: i1547 r44.

```reading
While the platform is not `other-machine` and `langgraph` is `missing` and `langgraph` is `unavailable` and no analysis tool is `uninstallable` and the environment of the Python interpreter is `virtualenv` and the management of the Python interpreter is `unmanaged`, if the person installs the toolchain, then the toolchain service shall install every analysis tool whose presence is `missing`, fail the request and name `langgraph` and the version of `langgraph` that the plugin pins.
shall [x1: platform "the platform the plugin's scripts run on" (indexical), x2: graph library `langgraph` (constant), x4: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x5: agent the person (constant), x6: toolchain "the toolchain of this repository" (indexical), x7: service the toolchain service (constant), x9: request "the request the trigger makes" (indexical), x11: plugin "the plugin the request is made with" (indexical)]
  while
    not
      machine(x1) = `other-machine`
    presence(x2) = `missing`
    availability(x2) = `unavailable`
    not [x3: analysis tool]
      presence(x3) = `uninstallable`
    environment(x4) = `virtualenv`
    management(x4) = `unmanaged`
  if
    request(e1, toolchain.install, subject: x5, object: x6)
  response [x10: version]
    every [x8: analysis tool]
      presence(x8) = `missing`
      scope
        request(e2, toolchain.install, subject: x7, object: x8)
    fail(e3, subject: x7, object: x9)
    name(e4, subject: x7, object: x2)
    of(x10, x2)
    pin(subject: x11, object: x10)
    name(e5, subject: x7, object: x10)
```

## r45
From: i1547 r45.

```reading
While `langgraph` is `installed`, when the person probes the toolchain, the toolchain service shall return `langgraph` and the version of `langgraph`.
shall [x1: graph library `langgraph` (constant), x2: agent the person (constant), x3: toolchain "the toolchain of this repository" (indexical), x4: service the toolchain service (constant)]
  while
    presence(x1) = `installed`
  when
    request(e1, toolchain.probe, subject: x2, object: x3)
  response [x5: version]
    return(e2, subject: x4, object: x1)
    of(x5, x1)
    return(e3, subject: x4, object: x5)
```

## r46
From: i1547 r46.

```reading
While `langgraph` is `missing`, when the person probes the toolchain, the toolchain service shall fail the check and name `langgraph`.
shall [x1: graph library `langgraph` (constant), x2: agent the person (constant), x3: toolchain "the toolchain of this repository" (indexical), x4: service the toolchain service (constant), x5: check "the check the trigger makes" (indexical)]
  while
    presence(x1) = `missing`
  when
    request(e1, toolchain.probe, subject: x2, object: x3)
  response
    fail(e2, subject: x4, object: x5)
    name(e3, subject: x4, object: x1)
```

## r47
From: i1656 r47.

```reading
While a dependency file holds a context package and the context package is `missing` and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install the context package and change no dependency file.
shall [x3: Python interpreter "the Python interpreter `tools` runs the analysis tools with" (indexical), x4: agent the person (constant), x5: toolchain "the toolchain of this repository" (indexical), x6: service the toolchain service (constant)]
  while [x1: dependency file, x2: context package]
    in(x2, x1)
    presence(x2) = `missing`
    environment(x3) = `virtualenv`
  when
    request(e1, toolchain.install, subject: x4, object: x5)
  response
    request(e2, toolchain.install, subject: x6, object: x2)
    not [x7: dependency file]
      change(e3, subject: x6, object: x7)
```

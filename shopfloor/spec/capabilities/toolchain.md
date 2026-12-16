---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/toolchain
kind: capability
title: Toolchain
narrator: the person
group: service
module: analysis
specifies: service toolchain
language: codified-2
retired: [g5, r5, g23, r23, g24, r24, g13, r13, g27, r27, g29, r29, g30, r30, g31, r31, g32, r32, g7, r7]
unbuilt: [r47]
---

# Toolchain

## Purpose
The analysis tools and the Python interpreter they run with: probed and installed.

## Behaviour

### [g1] A probe with a Python interpreter gives that interpreter
Restates: analysis-tools#r1@0.29.
- [r1] When the person probes the toolchain with a Python interpreter, the toolchain service shall return the Python
  interpreter.

### [g2] A probe finds the `.venv` interpreter first
Restates: analysis-tools#r1@0.29.
- [r2] While the `.venv/bin/python` Python interpreter exists, when the person probes the toolchain without a Python
  interpreter, the toolchain service shall return the `.venv/bin/python` Python interpreter.

### [g3] A probe finds the `venv` interpreter when there is no `.venv` one
Restates: analysis-tools#r1@0.29.
- [r3] While the `venv/bin/python` Python interpreter exists and the `.venv/bin/python` Python interpreter does not
  exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return the
  `venv/bin/python` Python interpreter.

### [g4] A probe finds the active virtualenv's interpreter when there is no local one
Restates: analysis-tools#r1@0.29.
- [r4] While the `$VIRTUAL_ENV/bin/python` Python interpreter exists and the `.venv/bin/python` Python interpreter does
  not exist and the `venv/bin/python` Python interpreter does not exist, when the person probes the toolchain without a
  Python interpreter, the toolchain service shall return the `$VIRTUAL_ENV/bin/python` Python interpreter.

### [g6] A probe does not give the `venv` interpreter beside a `.venv` one
Restates: analysis-tools#r1@0.29.
- [r6] While the `.venv/bin/python` Python interpreter exists and the `venv/bin/python` Python interpreter exists, when
  the person probes the toolchain without a Python interpreter, the toolchain service shall not return the
  `venv/bin/python` Python interpreter.

### [g8] A probe with a missing analysis tool fails naming it
Restates: analysis-tools#r3@0.29.
- [r8] While an analysis tool is `missing`, when the person probes the toolchain, the toolchain service shall fail the
  check and name the analysis tool.

### [g9] A probe with the log gives one log line and every analysis tool
Restates: analysis-tools#r4@0.29.
- [r9] When the person probes the toolchain with the log, the toolchain service shall return one log line and every
  analysis tool.

### [g10] An install in a virtualenv installs every missing analysis tool and changes no dependency file
Restates: analysis-tools#r5@0.29.
- [r10] While the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the
  toolchain service shall install every analysis tool whose presence is `missing` and change no dependency file.
```given
the dependency file `requirements.txt` holds "pytest"
```

### [g11] An install installs the version of `ruff` the plugin pins
Restates: analysis-tools#r58@0.29.
- [r11] While `ruff` is `missing` and the environment of the Python interpreter is `virtualenv`, when the person
  installs the toolchain, the toolchain service shall install the version of `ruff` that the plugin pins.

### [g12] An install outside a virtualenv is refused
Restates: analysis-tools#r6@0.29.
- [r12] While an analysis tool is `missing` and the environment of the Python interpreter is `system`, if the person
  installs the toolchain, then the toolchain service shall refuse the request and name the analysis tool.

### [g14] A function is not traced while `coverage` is missing
Restates: analysis-tools#r17@0.29.
- [r14] While `coverage` is `missing`, if the person traces a function, then the code analysis service shall refuse the
  request and name `coverage`.

### [g15] An identifier is not located while `jedi` is missing
Restates: analysis-tools#r17@0.29.
- [r15] While `jedi` is `missing`, if the person locates an identifier, then the code analysis service shall refuse the
  request and name `jedi`.

### [g16] An install in a virtualenv installs a missing `gf-rgl`
- [r16] While `gf-rgl` is `missing` and the environment of the Python interpreter is `virtualenv`, when the person
  installs the toolchain, the toolchain service shall install `gf-rgl`.

### [g17] A probe gives `gf-rgl`
- [r17] When the person probes the toolchain, the toolchain service shall return `gf-rgl`.

### [g18] An install in a repository with no Python file installs `gf-rgl`
- [r18] While no Python file exists and `gf-rgl` is `missing` and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install `gf-rgl` and complete the request.

### [g19] A probe in a repository with no Python file gives `gf-rgl`
- [r19] While no Python file exists, when the person probes the toolchain, the toolchain service shall return `gf-rgl` and complete the request.

### [g20] A probe in a worktree finds the main checkout's `.venv` interpreter when there is no local or active one
- [r20] While the `<main-checkout>/.venv/bin/python` Python interpreter exists and the `.venv/bin/python` Python interpreter does not exist and the `venv/bin/python` Python interpreter does not exist and the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return the `<main-checkout>/.venv/bin/python` Python interpreter.

### [g21] A probe in a worktree finds the main checkout's `venv` interpreter when it has no `.venv` one
- [r21] While the `<main-checkout>/venv/bin/python` Python interpreter exists and the `<main-checkout>/.venv/bin/python` Python interpreter does not exist and the `.venv/bin/python` Python interpreter does not exist and the `venv/bin/python` Python interpreter does not exist and the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return the `<main-checkout>/venv/bin/python` Python interpreter.

### [g22] A probe falls back to the interpreter that executes the tools when the main checkout has none
- [r22] While the `.venv/bin/python` Python interpreter does not exist and the `venv/bin/python` Python interpreter does not exist and the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist and the `<main-checkout>/.venv/bin/python` Python interpreter does not exist and the `<main-checkout>/venv/bin/python` Python interpreter does not exist, when the person probes the toolchain without a Python interpreter, the toolchain service shall return a Python interpreter that executes the `scripts/tools` file.

### [g25] A session that starts in a repository with no index file is told nothing of the grammar tools
- [r25] While a grammar tool is `missing` and this repository holds no index file, when a session starts, the toolchain service shall change nothing.

### [g28] An install unpacks GF without dpkg-deb
- [r28] While `gf` is `missing` and `dpkg-deb` does not exist and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install `gf` and complete the request.

### [g33] An install of an uninstallable analysis tool gives its pip installation and is refused
- [r33] While an analysis tool is `uninstallable` and the environment of the Python interpreter is `virtualenv`, if the person installs the toolchain, then the toolchain service shall return the pip installation of the analysis tool, refuse the request and name the analysis tool.

### [g34] A parse with a missing grammar tool is refused naming the installation of the toolchain by the plugin's scripts path
- [r34] While a grammar tool is `missing`, if the person parses a requirement, then the language service shall refuse the request and name the grammar tool and the installation of the toolchain.

### [g35] An install into an externally managed interpreter is refused naming the virtualenv to make and the installation of the toolchain
- [r35] While `pgf` is `missing` and no analysis tool is `uninstallable` and the management of the Python interpreter is `externally-managed`, if the person installs the toolchain, then the toolchain service shall refuse the request and name the virtualenv creation of the toolchain and the installation of the toolchain.

### [g36] A session that starts with a missing grammar tool on a supported platform is told to install the toolchain without asking the person
- [r36] While a grammar tool is `missing` and this repository holds an index file and the platform of the toolchain is `supported`, when a session starts, the toolchain service shall notify the session of the installation of the toolchain and `without asking the person` and change no file.

### [g37] A session that starts with a grammar tool off its pin on a supported platform is told to install the toolchain without asking the person
- [r37] While a grammar tool has a version that the plugin does not pin and this repository holds an index file and the platform of the toolchain is `supported`, when a session starts, the toolchain service shall notify the session of the installation of the toolchain and `without asking the person` and change no file.

### [g38] An install on macOS on Apple silicon installs GF
- [r38] While `gf` is `missing` and the platform is `macos-arm64` and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install `gf` and complete the request.

### [g39] An install on a platform other than Linux x86_64 and macOS on Apple silicon is refused naming the platform
- [r39] While the platform is `other-machine` and no analysis tool is `uninstallable`, if the person installs the toolchain, then the toolchain service shall refuse the request and name the platform.

### [g40] A session that starts with a missing grammar tool on macOS on Apple silicon is told to install the toolchain, not the platform note
- [r40] While a grammar tool is `missing` and this repository holds an index file and the platform is `macos-arm64`, when a session starts, the toolchain service shall notify the session of the installation of the toolchain and `without asking the person`, not notify the session of the platform note of the toolchain and change no file.

### [g41] A session that starts with a missing grammar tool on a platform other than Linux x86_64 and macOS on Apple silicon is told the platforms the grammar tools need
- [r41] While a grammar tool is `missing` and this repository holds an index file and the platform is `other-machine`, when a session starts, the toolchain service shall notify the session of the platform note of the toolchain and change no file.

### [g43] An install installs the version of LangGraph the plugin pins
- [r43] While `langgraph` is `missing`, when the person installs the toolchain, the toolchain service shall install the version of `langgraph` that the plugin pins.

### [g44] An install that cannot install LangGraph installs every missing analysis tool and fails naming LangGraph and its version
- [r44] While the platform is not `other-machine` and `langgraph` is `missing` and `langgraph` is `unavailable` and no analysis tool is `uninstallable` and the environment of the Python interpreter is `virtualenv` and the management of the Python interpreter is `unmanaged`, if the person installs the toolchain, then the toolchain service shall install every analysis tool whose presence is `missing`, fail the request and name `langgraph` and the version of `langgraph` that the plugin pins.

### [g45] A probe gives LangGraph and its version
- [r45] While `langgraph` is `installed`, when the person probes the toolchain, the toolchain service shall return `langgraph` and the version of `langgraph`.

### [g46] A probe with LangGraph missing fails naming it
- [r46] While `langgraph` is `missing`, when the person probes the toolchain, the toolchain service shall fail the check and name `langgraph`.

### [g42] A probe with no missing analysis tool and LangGraph installed gives every analysis tool
- [r42] While no analysis tool is `missing` and `langgraph` is `installed`, when the person probes the toolchain, the toolchain service shall return every analysis tool and complete the request.

### [g47] An install in a virtualenv installs each missing context package the dependency file of the repository holds
- [r47] While a dependency file holds a context package and the context package is `missing` and the environment of the Python interpreter is `virtualenv`, when the person installs the toolchain, the toolchain service shall install the context package and change no dependency file.

```given
the dependency file `requirements.txt` holds "textual>=8.2"
```

## Dropped
- analysis-tools#r7@0.29: retired with toolchain#r13 by i1511.

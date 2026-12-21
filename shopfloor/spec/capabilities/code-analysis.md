---
id: capability/missingmass.io/shopsystem/shopsystem-bdd/code-analysis
kind: capability
title: Code analysis
narrator: the person
group: service
module: analysis
specifies: service code analysis
language: codified-2
retired: [g12, r12]
unbuilt: [r29, r30, r31, r32, r33]
---

# Code analysis

## Purpose
This repository's code read: test coverage mapped and traced, untested functions screened, references located, files
linted and sized.

## Behaviour

### [r1] A coverage map is kept while a test breaks
While a test breaks, when the person maps this repository, the code analysis service shall keep a coverage map and complete the request.
Restates: analysis-tools#r8@0.29.

### [r2] Mapping replaces the coverage map
While a coverage map exists, when the person maps this repository, the code analysis service shall keep a different coverage map.
Restates: analysis-tools#r8@0.29.

### [r3] A function traced gives the tests that execute it
While a coverage map exists, when the person traces a function, the code analysis service shall return every test that executes the function, the number of tests that execute the function and the revision of the coverage map.
Restates: analysis-tools#r9@0.29.

### [r4] A function traced by file gives the Python files of its tests
While a coverage map exists, when the person traces a function with the file view, the code analysis service shall return every Python file that holds a test that executes the function.
Restates: analysis-tools#r10@0.29.

### [r5] A function no test executes traced gives the coverage map's commit
While a coverage map exists, when the person traces a function that no test executes, the code analysis service shall return the revision of the coverage map and complete the request.
Restates: analysis-tools#r11@0.29.

### [r6] An identifier no Python file defines is not traced
While a coverage map exists, if the person traces an identifier that no Python file defines, then the code analysis service shall refuse the request and name the identifier.
Restates: analysis-tools#r49@0.29, analysis-tools#r57@0.29.

### [r7] A function is not traced with no coverage map
While no coverage map exists, if the person traces a function, then the code analysis service shall refuse the request and name the coverage map.
Restates: analysis-tools#r49@0.29.

### [r8] A Python file screened gives its functions no test executes
While a coverage map exists, when the person screens a Python file, the code analysis service shall return every function of the Python file that no test executes and the revision of the coverage map and complete the request.
Restates: analysis-tools#r13@0.29.

### [r9] An identifier located gives its references
When the person locates an identifier that a Python file defines, the code analysis service shall return every reference to the identifier and the number of references to the identifier and complete the request.
Restates: analysis-tools#r14@0.29.

### [r10] An identifier no Python file defines is not located
If the person locates an identifier that no Python file defines, then the code analysis service shall refuse the request and name the identifier.
Restates: analysis-tools#r49@0.29.

### [r11] A file linted gives each finding under its analysis tool and fails
While a file holds a finding of an analysis tool, when the person lints the file, the code analysis service shall return the heading of the analysis tool and the finding, fail the check and name the finding.
Restates: analysis-tools#r16@0.29.

### [r13] A Python file over the size limit fails the sizing
While a Python file exceeds a size limit, when the person sizes this repository with the size limit, the code analysis service shall return the Python file, fail the check and name the Python file.
Restates: analysis-tools#r50@0.29, analysis-tools#r51@0.29, analysis-tools#r52@0.29.

### [r14] Sizing passes when no Python file exceeds the default limit
While no Python file exceeds the `300` size limit, when the person sizes this repository without a size limit, the code analysis service shall complete the request.
Restates: analysis-tools#r52@0.29.

### [r15] Linting this repository checks the Python files its branch changed
While a Python file differs from the base branch and the Python file holds a finding of an analysis tool, when the person lints this repository, the code analysis service shall return the finding and fail the check.

### [r16] Linting this repository leaves the Python files its branch did not change
While a Python file holds a finding of an analysis tool and the Python file does not differ from the base branch, when the person lints this repository, the code analysis service shall complete the request.

### [r17] Linting a file in a worktree uses the main checkout's analysis tools
While the `<main-checkout>/.venv/bin/python` Python interpreter exists and the `.venv/bin/python` Python interpreter does not exist and the `venv/bin/python` Python interpreter does not exist and the `$VIRTUAL_ENV/bin/python` Python interpreter does not exist and no analysis tool is `missing` and a Python file holds no finding, when the person lints the Python file, the code analysis service shall complete the request.

### [r18] A check that could not run refuses, naming what is missing, apart from a check that found something
While `vulture` is `missing`, if the person lints a file, then the code analysis service shall refuse the request and name `vulture`.

### [r19] A layout path a change adds fails the lint
While a Python file adds a layout path, when the person lints this repository, the code analysis service shall return the layout path, fail the check and name the Python file.

### [r20] A layout path a path module adds passes the lint
While a path module adds a layout path, when the person lints this repository, the code analysis service shall complete the request.

### [r21] A layout path no change adds passes the lint
While a Python file holds a layout path and the Python file adds no layout path, when the person lints this repository, the code analysis service shall complete the request.

### [r22] A Python file of a project folder that differs from the base branch is linted
While this session works in a project folder and a Python file differs from the base branch and the Python file holds a finding of an analysis tool, when the person lints this repository, the code analysis service shall return the finding and fail the check.

### [r23] Linting this repository when no Python file differs from the base branch refuses, naming the base branch
While no Python file differs from the base branch, if the person lints this repository, then the code analysis service shall refuse the request and name the base branch.

### [r24] A function is not traced with a coverage map that has no revision file
While a coverage map has no revision file, if the person traces a function, then the code analysis service shall refuse the request and name the revision file.

### [r25] A Python file is not screened with a coverage map that has no revision file
While a coverage map has no revision file, if the person screens a Python file, then the code analysis service shall refuse the request and name the revision file.

### [r26] A file is not linted with a base revision
If the person lints a file with a base revision, then the code analysis service shall refuse the request and name the base revision.

### [r27] Linting this repository with a base revision checks a Python file no commit holds yet
While a Python file has an uncommitted change and the Python file holds a finding of an analysis tool, when the person lints this repository with a base revision, the code analysis service shall return the finding and fail the check.

### [r28] A Python file a change leaves over the size limit fails the lint where the settings hold the size rule
While a Python file differs from the base branch and the Python file exceeds the `300` size limit and a settings file holds a size rule, when the person lints this repository, the code analysis service shall return the Python file and the line count of the Python file, fail the check and name the Python file.

### [r29] A search of the code map with several lookup texts gives a row that contains any of them
While a lookup holds a lookup text and another lookup text and a code map row contains the lookup text, when a session searches the code map with the lookup, the code analysis service shall return the code map row.

### [r30] A search of the code map that finds nothing says so and is no refusal
While a code map exists and a lookup holds no lookup text that a code map row contains, when a session searches the code map with the lookup, the code analysis service shall return `no row` and complete the request.

### [r31] A Python file the code map holds no row for is named as without one
While a lookup holds a lookup text that identifies a Python file and a code map exists and no code map row describes the Python file, when a session searches the code map with the lookup, the code analysis service shall return the Python file and `no row`.

### [r32] The code map is not searched where the context keeps none
While no code map exists, if a session searches the code map with a lookup, then the code analysis service shall refuse the request and name the code map.

### [r33] A search of the code map gives each row that contains the lookup text, whole and in the order of the map
When a session searches the code map with a lookup, the code analysis service shall return every code map row that contains a lookup text in the lookup, ordered by row number, in ascending order.

## Dropped
- analysis-tools#r17@0.29: retired with code-analysis#r12 by b942.

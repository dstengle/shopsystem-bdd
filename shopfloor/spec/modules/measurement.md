---
id: module/missingmass.io/shopsystem/shopsystem-bdd/measurement
kind: module
imports: [execution, tracking, specification, analysis, graph-runner]
---

# Measurement

## Purpose

What work cost: the measurement of a merged batch, the defects found after it, and trials.

```model
object dispatch kind of session
  relations: has → reply (one)
  relations: has → dispatch description (one)
  relations: has → digression (one)

object compaction

object measurement kind of record
  relations: has → stage row | total row | session row (many); holds → tool use | compaction (many); includes → measurement (many)
  relations: has → test run | opening time (many)
  relations: has → opening phase (many)
  relations: has → review wait (many)
  relations: has → agent role (many)
  attributes: batch driver: graph runner | workflow

object trial
  relations: has → target | measurement (many)

object defect kind of file
  relations: for → batch (many)

object stage row kind of text
  relations: has → round trip (many)

object total row kind of text

object round trip

object session row kind of text
  relations: has → round trip | tool use | dispatch | compaction (many)

object tool use

object wall time
  relations: has → trend (one)

object session time
  relations: has → trend (one)

object token

object role kind of text
  relations: has → cost (many)
  relations: has → agent time (one)
  attributes: activity: planning | implementing | review | fixing
  relations: holds → node run (many)

object cost
  relations: has → trend (one)
  relations: at → price (one, optional)

object ratio kind of text

object target
  relations: holds → file (many)

object reply kind of text
  relations: follows → review brief (one)
  relations: holds → review finding (many)
  relations: holds → slip (many)

object trial-runner kind of session

service measurement
  operation measure(batch)  outcomes: done → the measurement
  operation report(defect, item)  outcomes: done → the defect
  operation view(measurement)  outcomes: returned → the measurement
  operation compare(measurement)  outcomes: returned
  operation conduct(trial)  outcomes: done → the measurement
  operation hand(trial, session)  outcomes: done
  operation review batches(batch)  outcomes: done → the operational review
  operation list test failures()  outcomes: returned → every test failure

object test run
  relations: has → duration (many)
  attributes: parallelism: serial | parallel
  relations: selects → test (many)
  relations: has → test report (one, optional)

object opening time
  relations: has → trend (one)

object duration
  relations: has → trend (one)

object opening phase
  relations: has → duration (one)

object start-up
  relations: has → round trip (many)
  relations: has → cost (one)

object digression
  relations: has → round trip (many)
  relations: has → cost (one)

object review wait
  relations: has → duration (one)

object dispatch description kind of text

object operational review kind of record
  relations: has → role | agent type | test run | opening phase | tool run | signal (many)
  relations: has → wall time | session time | opening time (one)
  relations: has → outlier (many)

object trend kind of text
  relations: has → outlier (many)

object outlier kind of text

object agent time
  relations: has → trend (one)

object agent type kind of text
  relations: has → agent time (one)

object tool run
  relations: has → duration (one)

object signal kind of text
  relations: has → trend (one)

object run log kind of file
  relations: holds → node run (many)

object test failure kind of text
  attributes: batch operation: finish | submit; later pass: same commit | another commit | no commit
  relations: has → test | error line | kept change (one)

object error line kind of text

object test report kind of file
  relations: confirms → test (many)

object model name kind of text
  attributes: pricing: priced | unpriced
  relations: has → price (one, optional)
  relations: has → dated id | further version (many)

object dated id kind of model name

object further version kind of model name

object price

object agent cost

object node cost

object cost difference
  relations: exceeds → cost tolerance (many)

object cost tolerance
```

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
  relations: has → verdict (one)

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
  operation compare arms(variation, baseline)  outcomes: returned

object test run
  relations: has → duration (many)
  attributes: parallelism: serial | parallel
  relations: selects → test (many)

object opening time
  relations: has → trend (one)

object duration
  relations: has → trend (one)
  relations: has → verdict (one)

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

object evaluation
  relations: has → variation | baseline | quality | cost | duration (one)
  relations: has → standard task | attempt | verdict (many); holds → arm (many)

object arm
  relations: has → attempt (many)

object variation kind of arm

object baseline kind of arm

object standard task
  relations: has → attempt (many)
  relations: calls for → question (one, optional)
  relations: has → hidden check (one)

object attempt
  attributes: state: finished | broken | not run; result: passed | not passed
  relations: has → question (many)
  relations: meets → hidden check (one, optional)

object quality
  relations: has → verdict (one)

object verdict
  attributes: standing: better | worse | holds | inconclusive

object hidden check

object run log kind of file
  relations: holds → node run (many)
```

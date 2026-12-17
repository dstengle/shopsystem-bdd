---
id: module/missingmass.io/shopsystem/evals/evaluations
kind: module
imports: []
---

# Evaluations

## Purpose

What an evaluation says of a variation: compared with its baseline by quality, cost and duration, and said to be inconclusive where its attempts are too few.

```model
actor the person kind of agent

service evaluations
  operation compare(variation, baseline)  outcomes: returned
  operation run(evaluation)  outcomes: done | refused
  operation start(agent process)  outcomes: done

object evaluation
  relations: has → variation | baseline | quality | cost | duration (one)
  relations: has → standard task | attempt | verdict (many); holds → arm (many)
  relations: has → spend limit (one)
  relations: has → plan (one, optional)
  relations: has → evaluation file (one)

object arm
  relations: has → attempt (many)
  relations: has → recall | precision (one)
  relations: has → node setting (many)
  relations: has → plugin (one)
  relations: has → graph node (many)

object variation kind of arm

object baseline kind of arm

object standard task
  relations: has → attempt (many)
  relations: calls for → question (one, optional)
  relations: has → hidden check (one)
  relations: has → time limit (one)
  attributes: unit: graph | node | review
  relations: has → graph node (one, optional)
  relations: has → prepared change (one, optional)

object attempt
  attributes: state: finished | broken | not run; result: passed | not passed
  relations: has → question (many)
  relations: meets → hidden check (one, optional)
  relations: has → batch (one)
  relations: holds → cost | token | session | duration | budget (many)
  relations: has → agent process (many)
  relations: has → toolchain (one)
  relations: exceeds → limit (many)
  relations: has → try (many)
  relations: has → transcript (many)
  relations: has → checkout (one)
  relations: has → reply (one, optional)
  relations: holds → agent model | agent effort | acceptance (many)
  relations: has → review finding (many)

object quality
  relations: has → verdict (one)

object cost
  relations: has → verdict (one)

object duration
  relations: has → verdict (one)

object verdict
  attributes: standing: better | worse | holds | inconclusive

object hidden check
  relations: has → wrong build (many)
  relations: has → reference solution (one, optional)
  relations: has → planted finding (many)

object question kind of text

service shop program
  operation run(batch)  outcomes: done
  operation run node(graph node, batch)  outcomes: done
  operation finish(batch)  outcomes: done | refused
  operation read(reply)  outcomes: returned | refused

object batch
  relations: has → run log (one)
  relations: has → acceptance (one, optional)

object run log kind of file
  relations: holds → node run (many)

object node run
  relations: has → cost | session | duration (one)
  relations: has → token (many)
  relations: has → agent model | agent effort (one)

object token

object session

object agent process
  attributes: ending: ended | killed
  relations: has → budget (one)
  relations: holds → budget | session | checkout | time limit (many)
  relations: exceeds → time limit (one, optional)

object budget

object toolchain
  attributes: presence: installed | missing

object limit

object spend limit kind of limit

object time limit kind of limit

object plan
  relations: has → difference (many)

object difference

object try
  attributes: provider: answered | failed

object transcript
  relations: escapes → checkout (one, optional)

object checkout
  relations: holds → prepared change (many)
  relations: has → delivery settings (one)

object graph node

object reply kind of response

object acceptance kind of response

object agent model

object agent effort

object build
  relations: meets → hidden check (one, optional)

object reference solution kind of build

object wrong build kind of build

object sample product kind of build

object prepared change
  relations: has → acceptance (one, optional)

object planted finding

object review finding
  attributes: triage: fix now | observation | drop
  relations: borders → planted finding (many)
  relations: points at → planted finding (one, optional)
  relations: mentions → planted finding (many)
  relations: holds → planted finding (many)

object findings form kind of artifact

object recall

object precision

object node setting
  relations: has → graph node (one)
  relations: has → agent model | agent effort (one, optional)

object delivery settings kind of file
  relations: holds → node setting (many)

object evaluation file kind of file
  relations: has → key (many)

object key

object evaluation form kind of artifact

object plugin
  relations: holds → graph node (many)
```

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

object arm
  relations: has → attempt (many)

object variation kind of arm

object baseline kind of arm

object standard task
  relations: has → attempt (many)
  relations: calls for → question (one, optional)
  relations: has → hidden check (one)
  relations: has → time limit (one)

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

object quality
  relations: has → verdict (one)

object cost
  relations: has → verdict (one)

object duration
  relations: has → verdict (one)

object verdict
  attributes: standing: better | worse | holds | inconclusive

object hidden check

object question kind of text

service shop program
  operation run(batch)  outcomes: done

object batch
  relations: has → run log (one)

object run log kind of file
  relations: holds → node run (many)

object node run
  relations: has → cost | session | duration (one)
  relations: has → token (many)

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
```

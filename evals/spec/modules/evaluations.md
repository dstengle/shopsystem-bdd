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

object cost
  relations: has → verdict (one)

object duration
  relations: has → verdict (one)

object verdict
  attributes: standing: better | worse | holds | inconclusive

object hidden check

object question kind of text
```

---
id: vocabulary/missingmass.io/shopsystem/evals/evaluations
kind: vocabulary
module: evaluations
---

# The words of evaluations

## Terms

- **the person** (proper noun) → actor the person. The human who has an evaluation run and reads its verdicts.
- **the evaluations service** (proper noun) → service evaluations. What gives the verdicts of an evaluation from the attempts of its arms.
- **evaluation** (noun) → object evaluation. A variation and a baseline run over the same standard tasks, several attempts a task, and compared by quality, cost and duration.
- **arm** (noun) → object arm. One of the two sides of an evaluation, its variation or its baseline, with the attempts made for it.
- **variation** (noun) → object variation. The arm of an evaluation that holds the change to be judged, as another model for one node of a graph or another version of the graph.
- **baseline** (noun) → object baseline. The arm of an evaluation the variation is compared with.
- **standard task** (noun) → object standard task. A task of fixed content that every arm of an evaluation attempts, each attempt from a fresh copy.
- **attempt** (noun) → object attempt. One run of an arm of an evaluation on one standard task.
- **quality** (noun) → object quality. How many of the attempts of each arm of an evaluation passed.
- **cost** (noun) → object cost. What the agents of the attempts of each arm of an evaluation spent.
- **duration** (noun) → object duration. How long the attempts of each arm of an evaluation took from their start to their end.
- **verdict** (noun) → object verdict. What an evaluation says of its variation against its baseline by one measure: its quality, its cost or its duration.
- **standing** (attribute) → attribute verdict.standing. Where a verdict places the variation against the baseline.
- **better** (adjective) → value verdict.standing better. The variation beats the baseline: the 95% interval of the difference of the pass rates is above 0, or that of the ratio of the mean costs or durations is below 1.
- **worse** (adjective) → value verdict.standing worse. The baseline beats the variation: the 95% interval of the difference of the pass rates is below 0, or that of the ratio of the mean costs or durations is above 1.
- **holds** (noun) → value verdict.standing holds. On quality alone, the variation keeps that of the baseline: the 95% interval of the difference of the pass rates includes 0 and its lower end is above minus the margin, 20 points to screen a variation and 10 to change a default.
- **inconclusive** (adjective) → value verdict.standing inconclusive. The attempts settle no other standing, or an arm has fewer than five attempts of a standard task, or more than one in ten of the attempts of an arm were to start and are `not run`, those a limit left out not counted.
- **state** (attribute) → attribute attempt.state. How far an attempt went.
- **finished** (adjective) → value attempt.state finished. The attempt ran to its end and was judged.
- **broken** (adjective) → value attempt.state broken. The attempt started and ended with no result to judge.
- **not run** (adjective) → value attempt.state not run. The attempt was never started, as when the spend limit was reached.
- **result** (attribute) → attribute attempt.result. Whether an attempt counts as passed in the quality of its evaluation.
- **passed** (adjective) → value attempt.result passed. The attempt did what its standard task asks.
- **not passed** (adjective) → value attempt.result not passed. The attempt did not do what its standard task asks.
- **question** (noun) → object question. A question the agent of an attempt asks the person in place of deciding a point its task leaves open.
- **call** (verb, state) → relation standard task.calls for. A standard task is one whose right answer is a question to the person, as its item leaves a decision open. Forms: calls, called. Frame: <standard task> calls for <question>.
- **compare** (verb, action) → operation evaluations.compare. The person asks for the verdicts of an evaluation. Forms: compares, compared. Frame: <actor> compares <variation> with <baseline>.
- **hidden check** (noun) → object hidden check. The check of a standard task that judges what an attempt left, kept from the attempt and not met by one with no question where the standard task calls for a question.
- **meet** (verb, state) → relation attempt.meets. What an attempt left is all that the hidden check of its standard task asks. Forms: meets, met. Frame: <attempt> meets <hidden check>.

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
- **run** (verb, action) → operation evaluations.run. The person has every attempt of an evaluation made, the batch of each through the shop program, and its spend read from the run log of the batch. Forms: runs, ran. Frame: <actor> runs <evaluation>.
- **run** (verb, action) → operation shop program.run. The shop program takes the batch of an attempt through its graph, in the attempt's own copy of the sample product with the plugin of the attempt's arm. Forms: runs, ran. Frame: <actor> runs <batch>.
- **batch** (noun) → object batch. The batch of the standard task of an attempt, opened in the attempt's own copy of the sample product and run through its graph by the shop program.
- **run log** (noun) → object run log. The file in which the shop program keeps each node run of a batch as it runs the graph of the batch.
- **node run** (noun) → object node run. One request of a graph node's operation in a run of a batch, kept in the run log with its cost, its tokens, the session of its agent and its duration.
- **token** (noun) → object token. A unit of what the agent of a node run read and wrote, as its model counts them.
- **session** (noun) → object session. The session of the agent of a node run, by which its transcript is found.
- **agent process** (noun) → object agent process. One agent started for an attempt, given its budget, its session, the folders it may not read and its time limit by the evaluation's own wrapper of the agent program.
- **ending** (attribute) → attribute agent process.ending. How an agent process ended.
- **ended** (adjective) → value agent process.ending ended. The agent of the process ended of itself.
- **killed** (adjective) → value agent process.ending killed. The agent of the process was ended by the evaluation, at its time limit or when the run was stopped, so what it spent is not known.
- **budget** (noun) → object budget. The dollars one agent process of an attempt may spend, kept in the attempt as its cost where what the agent spent is not known, so that a spend is never told too low.
- **toolchain** (noun) → object toolchain. The tools the shop program needs to run the graph of the batch of an attempt, LangGraph among them.
- **presence** (attribute) → attribute toolchain.presence. Whether the toolchain of an attempt is there for the shop program.
- **installed** (adjective) → value toolchain.presence installed. The shop program found the toolchain and ran the batch.
- **missing** (adjective) → value toolchain.presence missing. The shop program refused to run the batch of the attempt for want of the toolchain, naming it.
- **the shop program** (proper noun) → service shop program. The program of the plugin of an arm, which runs the graph of a batch and keeps its run log, used by an evaluation that imports nothing of it.
- **limit** (noun) → object limit. What the attempts of an evaluation are held within, of spend or of time.
- **spend limit** (noun) → object spend limit. The dollars the attempts of an evaluation may spend together, an attempt being started only while what is spent, what each running attempt is counted at and its own count stay within it.
- **time limit** (noun) → object time limit. The time the run of the batch of an attempt of a standard task may take, after which the shop program and every agent process it started are killed.
- **exceed** (verb, state) → relation attempt.exceeds. An attempt goes over a limit: started, it would bring what the evaluation spends past its spend limit, or its run went on past the time limit of its standard task. Forms: exceeds, exceeded. Frame: <attempt> exceeds <limit>.
- **plan** (noun) → object plan. The standard tasks, the arms and the sample product the first run of an evaluation began with, kept so that a later run of the evaluation pools only attempts made alike.
- **difference** (noun) → object difference. A standard task, an arm or the sample product of an evaluation that is not as the plan of the evaluation holds it.
- **try** (noun) → object try. One run of the batch of an attempt, of which an attempt whose provider failed has a second.
- **provider** (attribute) → attribute try.provider. How the provider of the model of the agents of a try, the service that answers them, did in the try.
- **answered** (adjective) → value try.provider answered. The provider answered the agents of the try, so the try has an end to judge.
- **failed** (adjective) → value try.provider failed. The provider did not answer the agents of the try, so the try has no end to judge.
- **transcript** (noun) → object transcript. What Claude Code keeps of an agent process of an attempt, its tool calls among them, found by its session.
- **checkout** (noun) → object checkout. The attempt's own copy of the sample product, the one folder its agents may read.
- **escape** (verb, state) → relation transcript.escapes. A tool call the transcript holds names a folder outside the checkout of its attempt. Forms: escapes, escaped. Frame: <transcript> escapes <checkout>.
- **start** (verb, action) → operation evaluations.start. The shop program has one agent of an attempt started by the evaluation's own wrapper of the agent program, first on the attempt's PATH, which gives the agent its budget, its session, its checkout as the one folder it may read and its time limit. Forms: starts, started. Frame: the shop program starts <agent process>. Redefines: request.
- **exceed** (verb, state) → relation agent process.exceeds. An agent process runs on past its time limit. Forms: exceeds, exceeded. Frame: <agent process> exceeds <time limit>.

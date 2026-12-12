---
id: vocabulary/missingmass.io/shopsystem/shopsystem-bdd/measurement
kind: vocabulary
module: measurement
---

# The words of measurement

## Terms

- **compaction** (noun) → object compaction. Claude Code's replacement of a session's earlier messages by a summary, recorded in its transcript.
- **defect** (noun) → object defect. A file of a batch that records a fault in the behaviour of the repository's code, with its reproduction, found by a review or after a merge.
- **stage row** (noun) → object stage row. The figures a measurement gives for one logged stage: its work-item, stage, agent, session and turns.
- **total row** (noun) → object total row. The sums of the figures of a measurement.
- **round trip** (noun) → object round trip. One request of a session to its model and the reply.
- **session row** (noun) → object session row. The figures a measurement gives for one session: its tokens, round trips, tool uses, dispatches and compactions.
- **tool use** (noun) → object tool use. One call of a tool by a session.
- **wall time** (noun) → object wall time. The time from the start of a batch to its close.
- **session time** (noun) → object session time. The time the sessions of a batch spent on it.
- **token** (noun) → object token. A unit of the text a model of a session reads or writes.
- **role** (noun) → object role. What a session did in a batch: planning, implementing, review or fixing.
- **cost** (noun) → object cost. What the tokens of a role cost.
- **ratio** (noun) → object ratio. A figure of the second of two measurements divided by the same figure of the first.
- **reply** (noun) → object reply. The message a dispatch gives back to the session that started it. Plural: replies.
- **include** (verb, state) → relation measurement.includes. A measurement holds a figure or a name. Forms: includes, included. Frame: <measurement> includes <thing>.
- **measure** (verb, action) → operation measurement.measure. Forms: measures, measured. Frame: <actor> measures <batch>.
- **report** (verb, action) → operation measurement.report. Forms: reports, reported. Frame: <actor> reports <defect> in <item>.
- **view** (verb, action) → operation measurement.view. Forms: views, viewed. Frame: <actor> views <measurement>.
- **compare** (verb, action) → operation measurement.compare. Forms: compares, compared. Frame: <actor> compares <measurement>. Frame: <actor> compares <batch>.
- **conduct** (verb, action) → operation measurement.conduct. Forms: conducts, conducted. Frame: <actor> conducts <trial>.
- **the measurement service** (proper noun) → service measurement.
- **hand** (verb, action) → operation measurement.hand. Forms: hands, handed. Frame: <actor> hands <trial> to <session>.
- **compare** (verb, action) → operation measurement.compare. Forms: compares, compared. Frame: <actor> compares <batch> with <batch>. Frame: <actor> compares <measurement> with <measurement>.
- **test run** (noun) → object test run. One run of the tests of a batch when `work` finishes a task of the batch or submits the batch.
- **duration** (noun) → object duration. The time a thing took from its start to its end.
- **dispatch** (noun) → object dispatch. A session another session starts with its Agent tool, and the transcript it leaves. Plural: dispatches. Not: subagent.
- **measurement** (noun) → object measurement. A record under `.shop/records/measurements/` of the figures of one batch, of one earlier delivery or of a trial, written by `measure` or by the trial. Not: facts file.
- **trial** (noun) → object trial. One run by the `trial-runner` of a plugin tool or `work run` on a real target or a fixture repository, measuring what its input names.
- **target** (noun) → object target. The real target or the fixture repository a trial runs on, with the plugin's scripts.
- **`trial-runner`** (proper noun) → object trial-runner. The agent that conducts a trial.
- **opening time** (noun) → object opening time. The time `work` takes to open a batch: its readiness check of the items again, its application of each item to its task's workspace and its run of their scenarios.
- **opening phase** (noun) → object opening phase. One part of the time `work` takes to open a batch: the pick of its items with their readiness checks, the compile of grammar 4, the parse of the lines, the apply, the features and corpus written again, the catalogues and the Composition, the check of each item, the run of the applied scenarios, or the worktree and the commit.
- **start-up** (noun) → object start-up. The work of the session that started a batch, from the batch's start to its dispatch of the batch's driver, or to the batch's build when it dispatched no driver.
- **review wait** (noun) → object review wait. The time from the last round trip of the `pr-reviewer` of a review of a batch to the record of the review in the batch.
- **digression** (noun) → object digression. The work of a session the person started, inside a batch's window, that is not the start-up of the batch: work on something other than the batch while it runs, counted in no role of the batch.
- **dispatch description** (noun) → object dispatch description. The short text a session gives a dispatch it starts with its Agent tool, as `batch-229 t1 b1085`, which names the batch for a dispatch of the batch's own work.
- **operational review** (noun) → object operational review. A record of the trends across the measurements of a range of batches, with each figure's outliers named.
- **trend** (noun) → object trend. How a figure moved across the batches an operational review covers, batch by batch.
- **outlier** (noun) → object outlier. A batch whose figure stands apart from its trend, named with the figure and its value.
- **agent time** (noun) → object agent time. The time the dispatches of a batch spent working, summed by role or by agent type.
- **agent type** (noun) → object agent type. The kind of agent a dispatch ran as, as `general-purpose` or `pr-reviewer`.
- **tool run** (noun) → object tool run. One run of a tool a batch waits on outside an agent: a full-suite run, a done run, a review run, a spec check or a publish.
- **signal** (noun) → object signal. A count that tells how a batch went beyond its cost and time: review findings per item by grade, fix rounds, parked items, refused done runs by reason, defects after the merge, flaky tests, changed lines and stalls.
- **review** (verb, action) → operation measurement.review batches. The person asks for the trends of the measurements of the batches from one batch to the newest. Forms: reviews, reviewed. Frame: <actor> reviews the batches since <batch>.
- **parallelism** (attribute) → attribute test run.parallelism. Whether a test run runs its tests in the one process that collects them or spreads them over pytest-xdist workers.
- **serial** (adjective) → value test run.parallelism serial. A test run runs its tests in the one process that collects them, starting no pytest-xdist worker.
- **parallel** (adjective) → value test run.parallelism parallel. A test run spreads its tests over pytest-xdist workers.
- **select** (verb, state) → relation test run.selects. A test run collects a test to run it: a test that a task's change reaches when a session finishes the task, or a scenario of a laid line when the person opens a batch. Forms: selects, selected. Frame: <test run> selects <test>.
- **evaluation** (noun) → object evaluation. A variation and a baseline run over the same standard tasks, several attempts a task, and compared by quality, cost and duration.
- **arm** (noun) → object arm. One of the two sides of an evaluation, its variation or its baseline, with the attempts made for it.
- **variation** (noun) → object variation. The arm of an evaluation that holds the change to be judged, as another model for one node of a graph or another version of the graph.
- **baseline** (noun) → object baseline. The arm of an evaluation the variation is compared with.
- **standard task** (noun) → object standard task. A task of fixed content that every arm of an evaluation attempts, each attempt from a fresh copy.
- **attempt** (noun) → object attempt. One run of an arm of an evaluation on one standard task.
- **quality** (noun) → object quality. How many of the attempts of each arm of an evaluation passed.
- **verdict** (noun) → object verdict. What an evaluation says of its variation against its baseline by one measure: its quality, its cost or its duration.
- **standing** (attribute) → attribute verdict.standing. Where a verdict places the variation against the baseline.
- **better** (adjective) → value verdict.standing better. The variation beats the baseline: the 95% interval of the difference of the pass rates is above 0, or that of the ratio of the mean costs or durations is below 1.
- **worse** (adjective) → value verdict.standing worse. The baseline beats the variation: the 95% interval of the difference of the pass rates is below 0, or that of the ratio of the mean costs or durations is above 1.
- **holds** (noun) → value verdict.standing holds. On quality alone, the variation keeps that of the baseline: the 95% interval of the difference of the pass rates includes 0 and its lower end is above minus the margin, 20 points to screen a variation and 10 to change a default.
- **inconclusive** (adjective) → value verdict.standing inconclusive. The attempts settle no other standing, or an arm has fewer than five attempts of a standard task.
- **state** (attribute) → attribute attempt.state. How far an attempt went.
- **finished** (adjective) → value attempt.state finished. The attempt ran to its end and was judged.
- **broken** (adjective) → value attempt.state broken. The attempt started and ended with no result to judge.
- **not run** (adjective) → value attempt.state not run. The attempt was never started, as when the spend limit was reached.
- **result** (attribute) → attribute attempt.result. Whether an attempt counts as passed in the quality of its evaluation.
- **passed** (adjective) → value attempt.result passed. The attempt did what its standard task asks.
- **not passed** (adjective) → value attempt.result not passed. The attempt did not do what its standard task asks.
- **call** (verb, state) → relation standard task.calls for. A standard task is one whose right answer is a question to the person, as its item leaves a decision open. Forms: calls, called. Frame: <standard task> calls for <question>.
- **compare** (verb, action) → operation measurement.compare arms. The person asks for the verdicts of an evaluation. Forms: compares, compared. Frame: <actor> compares <variation> with <baseline>.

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
- **run log** (noun) → object run log. The file in which the graph runner, as it runs the graph of a batch, keeps each node run of the batch, with its operation, its cost and its agent's session. Plural: run logs.
- **activity** (attribute) → attribute role.activity. Which work of a batch a role sums.
- **planning** (noun) → value role.activity planning. The work of the session that starts a batch and of an agent that runs the batch.
- **implementing** (noun) → value role.activity implementing. The work of the agents that build, repair or look at what a batch's tasks make.
- **review** (noun) → value role.activity review. The work of the agents that review a batch's proposed change.
- **fixing** (noun) → value role.activity fixing. The work of the agents that correct a batch's review findings.
- **batch driver** (attribute) → attribute measurement.batch driver. What ran the batch a measurement is of.
- **graph runner** (noun) → value measurement.batch driver graph runner. The graph runner ran the graph of `batches.run` for the batch and kept its run log.
- **workflow** (noun) → value measurement.batch driver workflow. The batch workflow ran the batch, or a session that takes the same steps by hand, with each agent a dispatch and no run log kept.
- **test failure** (noun) → object test failure. A test that broke in a test run of a batch or of one of its tasks, kept with its error line, the batch operation that ran it and the kept change it ran on, whether or not a later test run passes. Plural: test failures.
- **error line** (noun) → object error line. The first line of the test error of a test. Plural: error lines.
- **batch operation** (attribute) → attribute test failure.batch operation. Whether the test broke in the test run of the finish of a task or of the submit of a batch.
- **finish** (noun) → value test failure.batch operation finish. The test broke when a session finished a task.
- **submit** (noun) → value test failure.batch operation submit. The test broke when the person submitted a batch.
- **later pass** (attribute) → attribute test failure.later pass. Where the test of a test failure passed after it broke: on the kept change it broke on, only on another one, or on none.
- **another commit** (noun) → value test failure.later pass another commit. The test passed later only on another kept change than the one it broke on.
- **no commit** (noun) → value test failure.later pass no commit. The test has not passed since it broke.
- **list** (verb, action) → operation measurement.list test failures. The person asks for the test failures kept across the batches, each with where its test passed later. Forms: lists, listed. Frame: <actor> lists the failures.
- **test report** (noun) → object test report. The file in which a test run says which of its tests passed. Plural: test reports.
- **confirm** (verb, state) → relation test report.confirms. The test report says that the test passed, which it says of no test that was skipped or that failed as expected. Forms: confirms, confirmed. Frame: <test report> confirms <test>.
- **same commit** (noun) → value test failure.later pass same commit. The test passed later on the kept change it broke on or on one that matches it, so the failure is no fault.

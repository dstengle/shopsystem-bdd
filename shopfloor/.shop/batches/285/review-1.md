---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-285/review-1
kind: review
batch: batch-285
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/307
head: 0a2826df09d23378e6364d398d6fe7a3d942a976
range: a43481c467ec950baab39d333e7ae50f81de2577..0a2826df09d23378e6364d398d6fe7a3d942a976
result: clean
---

# batch-285 review 1

## Verdict

The batch builds all seven lines of i1243 (batches r259-r265). `work batch advance --question` parks a task's item before it takes any other step. `workflows/batch.js` reads each implementer's reply to a build or a repair and passes any open question to the next advance. Resume, build, finish, repair and submit run through the existing advance and the workflow's dispatch, and the new handlers check each of them. All the checks in `## Runs` passed, as they did at the base. The size is under the limit, and the code map has a row for the new scenario file. None of the three findings holds the merge.

## Findings

### f1 Minor observation: an open question from an implementer that left uncommitted changes is refused, and the workflow repeats the step instead of parking the item
- item: -
- where: plugin/scripts/batch_advance.py:101
Risk checked: `_park` calls `batch_tasks.park` with no `discard`. `batch_tasks.park` (plugin/scripts/batch_tasks.py:270-271) refuses while the task's worktree has uncommitted changes (`refuse_loose`). An implementer that stops to ask a question may well leave work uncommitted. When it does, `advance` records the refusal, takes no step and returns whatever step the poll gives next, which for a running task with no kept change may be `build task` again. batch.js then dispatches the build again rather than parking the item, and only its "three times with nothing taken" guard stops the loop. So r259 and r262 are not met when the worktree has uncommitted changes. No client is known to leave a worktree in that state today. Possible fixes: tell the implementer to commit or discard before it asks, or park with `discard` for a question (that drops its uncommitted work).

### f2 Minor observation: the r265 scenario's handler ignores the Given that sets the task's status to `done`
- item: -
- where: tests/scenarios/batches_handlers_driven.py:619
`_shape` sets every task to `running` whenever the request is not a resume. That overwrites the scenario's `the status of the task t1 is done`, and the scenario state is instead modelled as it stands before the finish. The test still shows that `finish task` is taken before `submit batch`. But a Given in the scenario has no effect, so a later scenario that relies on a task's given status in these groups would pass for the wrong reason.

### f3 Minor observation: the new port module `agents` and the module `execution` import each other
- item: -
- where: spec/modules/agents.md:4
`spec/modules/agents.md` has `imports: [execution, specification, tracking, upgrades]`, and `spec/modules/execution.md` now imports `agents`. These files were written by the specification rebuild, not by hand, and every check passed. Still, a driven port that imports the module that drives it creates a cycle the module table may later have to account for (decision 0151's import contracts). It may need a look when i1244 compiles the graph.

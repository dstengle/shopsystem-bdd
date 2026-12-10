---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-336/review-1
kind: review
batch: batch-336
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/357
head: cf7ac1ab6e5fca95f492b1ff5671a636a3d48cb3
range: ce5fc1b61108eb08650f30cf2200854d626e3873..cf7ac1ab6e5fca95f492b1ff5671a636a3d48cb3
result: fix-now
---

# batch-336 review 1

## Verdict

The batch builds i1395, i1402 and i1392. It builds i1399's batches#r354 only in `work batch route`. `work batch run`, the command cli.toml binds r354 to, still does not name the proposed change. That is one finding to fix.

## Findings

### f1 Important fix now: `work batch run` on a batch awaiting merge does not name its proposed change
- item: i1399
- where: plugin/scripts/batch_advance.py:199
r354 says that when the person runs a batch that is `awaiting-merge` and has a proposed change, the batches service completes the request and names the proposed change. In this change, spec/adapters/cli.toml:2505 lists r354 under `command = "work batch run"`.

The batch adds only `entry_awaiting_merge` in batch_route_build.py:409. That decision is the route's end, `ends("done", names=["proposed change:<url>"])`, which `work batch route --from batches.run` returns.

`work batch run` (`cmd_run` -> `ended`, batch_advance.py:197-203) is unchanged. It answers `Response("done", step)` from batch_next's `stop` step, and that step holds no pull request. I checked batch_next.py's `report` and `poll`, and neither puts the pull request in the step.

The scenario's name Then (tests/scenarios/batches_handlers_run_merged.py:1064-1070) reads only the route's `ends`. The response of the run the person makes is checked for `done` alone, so the gap does not show in the tests.

Fix: make `ended` name `proposed change:<pull request>` when the step stops at `awaiting-merge`, with the batch's pull request read from its plan. Then make the `names` Then assert it in `world(step)["run"]` as well as in the route.

### f2 Minor observation: any failed test of a task is refused as a `breaking scenario`
- item: i1395
- where: plugin/scripts/batch_tasks.py:102
r352 is about a scenario *of the item* that breaks. `tests_pass` gives the `breaking scenario` reason and a `scenario:<id>` name to every id that `batch_rerun.kept` holds. That includes unit tests and other items' scenarios. r353's repair then hands the implementer those test files. This fits today's driver, but the reason says more than the line does.

Also, when a failing run leaves no parsed ids (a collection error, or a `[batch] tests` command that prints no FAILED lines), the refusal carries no reason. So batches.run still ends with no exit in that case. No line names it.

### f3 Minor observation: g23's heading is the item's title and describes the change, not the behaviour
- item: i1402
- where: spec/capabilities/graph-runner.md:40
The group heading, and so the generated scenario title in features/graph-runner.feature, reads "graph-runner's node-outcome refusal (r8) is relied on by graphs#r70, ... so spec check's v_pb3 and v_pb4 pass". That text describes why the line was re-id'd, not what the runner does. The retired g8's heading ("A node outcome no transition takes refuses the run, naming each node run with its outcome and cost") would read correctly. Changing it now needs a new group id, so the heading is recorded here only.

### f4 Minor observation: release/prepare.py exits 1 on a refusal
- item: i1392
- where: release/prepare.py:693
Decision 0156 has every command exit 0 on a refusal. prepare.py exits 1 on one, as release/publish.py already does. Both live outside plugin/ and the skill's steps read the `outcome:` line, so nothing breaks today. Still, the two release scripts and the plugin's commands follow different exit conventions.

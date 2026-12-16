---
id: review/missingmass.io/shopsystem/evals/batch-8/review-1
kind: review
batch: batch-8
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/472
head: 4a22e2eeeeb1049c8e76b0484901faf913c8f52b
range: 880921148b8b2d1e50e4f45c725f7bbd5e446cf8..4a22e2eeeeb1049c8e76b0484901faf913c8f52b
result: clean
---

# batch-8 review 1

## Verdict

The batch builds all five lines of i4 (r25–r29). attempt_node runs the task's graph node alone with `work batch node --node <operation> --request <batch>`. It sets an attempt to `broken` when the reply is neither done nor a question. When the reply is done and asks nothing, it finishes the batch with `work batch done` and keeps that answer as the acceptance. run_log keeps each node run's agent model and effort, and attempt_graph keeps the acceptance of the batch's last finish. Each line has a scenario and unit tests. The moved check tests match their shopfloor originals case for case, with nothing dropped or loosened. Every Python file is under 300 lines, and the change (+841 -52) is under the 1000-line limit. Three observations, none to fix now.

## Findings

### f1 Important observation: the moved hard-check test imports shopfloor's work_items module
- item: i4
- where: evals/tests/checks/test_hard_checks.py:167
The item's title says evals imports nothing of shopfloor. The test of the silent wrong builds now finds the plugin's scripts folder with this line:

```
scripts = Path(importlib.import_module("work_items").__file__).parent
```

That imports shopfloor's `work_items` module into the evals test process. evals' `tests/conftest.py` puts only evals' own `scripts/` and `tests/` on `sys.path`. So this test passes only when the runner has already loaded `work_items` with `-p work_items` or put it on the path. Run any other way, it fails with `ModuleNotFoundError` rather than checking anything. The original in `shopfloor/evals/checks/test_hard_checks.py:166-168` imported nothing and named the folder as a path (`prepare.PLUGIN / "scripts"`). Suggested fix: pass the arm plugin's `scripts` folder (the repository's `shopfloor/plugin/scripts`) as a path in `PYTHONPATH`, and leave `-p work_items` to the subprocess alone.

### f2 Minor observation: cli.toml leaves unexposed an operation the model does not have
- item: -
- where: evals/spec/adapters/cli.toml:2
The `[unexposed]` list now names `shop program.read`. The module (`evals/spec/modules/evaluations.md`) gives the shop program only `run`, `run node` and `finish`, and the vocabulary has no `shop program.read`. It looks like something left behind when the review unit was split off to i9. Nothing checks it today, but the adapter now names an operation that does not exist.

### f3 Minor observation: the decisions index check fails at the base as well
- item: -
- where: -
`shop spec decisions --check` reports `failed (base: failed)`: `spec/decisions/index.md is not what shop spec decisions writes`. The batch did not cause it, but it means the decisions index went unchecked for this batch.

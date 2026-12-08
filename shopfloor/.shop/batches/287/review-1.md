---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-287/review-1
kind: review
batch: batch-287
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/309
head: b95ee9a45176bc1e15b9e01b00512f29d91e3e5b
range: 5fb39f315c8e49a44a118fd3fd26db56ca80cc10..b95ee9a45176bc1e15b9e01b00512f29d91e3e5b
result: clean
---

# batch-287 review 1

## Verdict

The batch builds i1248's line batches#r273. I found nothing to fix now. As the implementer's commit says, the behaviour was already in the code before this batch: `batch_next.poll` returns `fix task` for the later task, with `files` and `merge branch`, when two task branches conflict, and `workflows/batch.js` dispatches that step through `settle`. The batch adds the line, the model changes the item gives (a fourth refusal reason on `batches.submit`, and `file` and `branch` on `implementers.repair`), the generated scenario, the corpus reading and one handler file. That file is 135 lines and has a code-map row. The size, layout, ruff, vulture, import-linter, features generate and bindings, and decision checks all passed at Head. No test was removed or weakened, and the change adds no code that no line asks for. There is one observation.

## Findings

### f1 Minor observation: no run in the brief shows the new r273 scenario passing
- item: i1248
- where: tests/scenarios/batches_handlers_driven_conflict.py:83
`## Runs` holds no pytest run, so nothing shows that the new g273 scenario passes at Head. I checked three things by reading instead.

- **The handlers are loaded.** `tests/scenarios/vocab.py:83` collects every `*_handlers*.py` file.
- **The refusal check follows the existing pattern.** `batches_handlers_base_merge.py:112` also expects a refused `work batch review` to exit non-zero.
- **The step's fields exist.** `batch_next.py:219-220` sets `files` and `merge branch`, and `batch.js:154` dispatches `fix task` through `settle(step)`.

One risk is still open. The handler at line 83 asserts `refused.returncode != 0` for `work batch review`, but decision 0156 says a refusal exits 0. If `work batch review` is ever brought into line with 0156, this test will start failing. Reproduction: run `pytest -k g273` in `shopfloor/` from the batch worktree. Reading the refusal's outcome, not its exit code, would make the handler hold either way.

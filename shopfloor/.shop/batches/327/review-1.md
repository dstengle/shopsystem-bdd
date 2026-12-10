---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-327/review-1
kind: review
batch: batch-327
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/348
head: e2694917b1f90e80bc71e9db6788f148bc98c7da
range: 53fc7698d6dfa717b732148b9c653785cb164291..e2694917b1f90e80bc71e9db6788f148bc98c7da
result: clean
---

# batch-327 review 1

## Verdict

The batch builds all three items. I found nothing to fix.

- **i1371 (r335, r336).** `batch_tasks.checked` and `_done` now take a `done` task as well as a `running` one. When a `done` task passes its checks and tests again it stays `done`, and the plan is not committed again. When its tests fail, `tests_pass` refuses, and the refusal names the item's scenario test. `batches_handlers_refinish.py` tests this, and `batches_handlers_parked.failing_tests` now prints pytest's `FAILED ...::<test>` line, so the scenario's name can be read from the refusal. The new handler file has its row in the code map.
- **i1369 (r337, r338).** The abandon decision now cites r337 and ends the run with the `batch abandoned` reason. `batches_handlers_run_exit.names` tests that through `work batch route` and through `--lines`. For r338, `batch_route` names each reason the node run replied as `replied reason:<reason>`. I searched `plugin/` for anything reading the old `reason:` prefix and found nothing. `batches_handlers_route` sends a reply refused with a reason that no transition holds, and checks that the refusal names that reason.
- **i1372 (r28).** The line is built by code that already exists: `batch_queries.uncited` checks commits only against the items in the batch the task may cite. The step "cites no item in the batch b1" is handled by `batches_handlers_settle.cites_none_in_batch`. The only test code removed is the "no item" branch for r25's old Given in `batches_handlers4.cites_given`, which nothing uses now that r25 is retired.

Retirements are done properly. r276, r319 and r25 are retired with new ids and `Retires:` entries, not edited in place. Their scenarios left the feature files through `features generate`, and `--check` passed. The `cli.toml` requirement lists are updated. The size, layout, lint, bindings and decision checks all passed, and the change is within the size limit.

## Findings

None.

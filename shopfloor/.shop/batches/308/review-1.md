---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-308/review-1
kind: review
batch: batch-308
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/330
head: d472d10c15a98041e13ee9a1652556f785f0e8dd
range: 9bef6e7b1092270e604ebb26efc3de2dbcec9eb6..d472d10c15a98041e13ee9a1652556f785f0e8dd
result: clean
---

# batch-308 review 1

## Verdict

The batch builds i1295: graph-runner r1–r10 and graphs r60–r62 are written, and the retired graphs ids are moved to `retired:`. The handlers run against today's runtime and the runtime change does what r9 and r10 ask. The brief's runs include no pytest run, so the scenarios themselves were not seen passing. Nothing needs fixing now; there are three observations.

## Findings

### f1 Minor observation: nothing now tests what the compiler writes for a transition's outcome, reason, condition and shared referents
- item: i1295
- where: tests/scenarios/graphs_handlers_wrapped_program.py:126
Retiring graphs r29, r30, r34 and r39 removed the Thens that checked a compiled program's transition: the `evaluate` and `bind` Thens, `while_box` and `shared`. The old r44 handler (`graphs_handlers_wrapped_program_run.py`) compiled a real line with `spec compile --target langgraph` before running it. Its replacement, `graph_runner_programs.taken`, builds the program as data by hand instead. As a result, nothing checks the `outcome`, `reason`, `condition` and `binds` fields that `spec_program.py` writes. I searched `tests/` for `"binds"`, `["condition"]` and `"form"`. The only hits on the compiled program's fields are in the new hand-built scenario modules and `test_spec_program_runtime.py`, which tests the runtime, not the compile. The item asks for these retirements and leaves the langgraph target to i1318, so this does not hold the merge. Still, i1317–i1320 should give these compile outputs a line again, or the code is left behaving with no line and no test behind it.

### f2 Minor observation: docstrings and the code map still cite the retired graphs ids
- item: i1295
- where: plugin/scripts/spec_program_runtime.py:15
The `spec_program_runtime.py` module docstring and the `router` docstring still give graphs r44, r51, r54, r57, r58 and r59 as the behaviour they build. Every one of those ids is now in graphs' `retired:`. The code-map rows for `scripts/spec_program.py` (r29–r35, r39) and `scripts/spec_program_runtime.py` (r44, r51, r54, r57–r59) cite them too. These should cite graph-runner r1–r10 where the behaviour moved. This is cheap to correct the next time either file is touched.

### f3 Minor observation: the change is over the size limit
- item: i1295
- where: -
`## Size` gives 26 files, +1239 −960, against a limit of 1000 changed lines. All of it is i1295, the batch's one item. Most of it is:
- the generated `features/graph-runner.feature` and its corpus file;
- four old scenario modules deleted (`graphs_handlers_wrapped_program_run/_takes/_unfanned/_untaken.py`);
- three new modules that replace them (`graph_runner_world.py`, `graph_runner_programs.py`, `graph_runner_handlers.py`).

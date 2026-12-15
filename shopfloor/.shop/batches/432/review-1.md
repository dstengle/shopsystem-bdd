---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-432/review-1
kind: review
batch: batch-432
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/450
head: 5f5ae12c43b0715179970bd2fb9520217019a064
range: 949755c301eb761999ec5440f81575434f0cc88e..5f5ae12c43b0715179970bd2fb9520217019a064
result: fix-now
---

# batch-432 review 1

## Verdict

The batch builds i1639's lines r470 to r477. `work batch run` now always runs the graph runner. `batch_run.py` and `--graph-runner` are gone from the code, the docs, the skill and the CLI contract, and the shipped graph was regenerated. The retired r423 scenario's handler went with its line, and the rewritten tests check more than before. One finding needs fixing: now that the graph runner is the only path, an abandoned batch is no longer refused with `batch abandoned` while LangGraph is missing, so batches#r337 breaks in that state.

## Findings

### f1 Important fix now: an abandoned batch run where LangGraph is missing is refused for the library, not `batch abandoned` (r337)
- item: i1639
- where: shopfloor/plugin/scripts/batch_graph_run.py:138
The risk: `driven` looks for LangGraph before it answers from the batch's status. It runs `graph_library.required(COMMAND)` first and reaches `stopped(batch)` only after that, as this shows:

```
    if batch.status == "awaiting-merge":
        return stopped(batch)
    graph_library.required(COMMAND)
    if batch.status not in DRIVEN:
        return stopped(batch)
```

What I verified: `required` raises `Refused` with the reason `graph library missing` and the names `graph library:langgraph` and `version:1.3.0` (graph_library.py:55-60). An abandoned batch run without LangGraph therefore gets that refusal, and `batch abandoned` is never named.

batches#r337 has no condition on LangGraph: once a batch is abandoned, running it "shall refuse the request ... and name the `batch abandoned` reason". Before this batch, `work batch run` without the option always met r337 through `batch_run.py`. That path is gone, and i1639's notes say the graph runner now refuses an abandoned batch "itself, from batch_graph_run.py". In this state it does not. r472 also applies here (the batch is not `awaiting-merge` and LangGraph is missing), so the response has to carry both refusals.

Fix: answer an abandoned batch before the library check. Have its refusal hold the `batch abandoned` error naming the batch and, when `graph_library.installed()` is false, the `graph library missing` error with `graph_library.NAMES` as well. Add a case to `test_a_missing_library_refuses_every_batch_but_one_awaiting_its_merge` for an abandoned batch with the library missing that checks both reasons.

### f2 Minor observation: the change is over the review size limit
- item: -
- where: -
`## Size` gives 32 files, +591 -661: 1252 changed lines against a limit of 1000. All of it is i1639's, the batch's only item. Most of it is generated or mechanical: `features/batches.feature` and `grammar/corpus/spec/batches.md` regenerated for the retired and new lines (about 650 lines between them), the move of the `batches.run` table in `spec/adapters/cli.toml`, and the 95-line deletion of `batch_run.py`.

### f3 Minor observation: some docstrings and a code-map row still cite the retired ids
- item: -
- where: shopfloor/docs/reference/code-map.md:316
The code-map row of `scripts/shipped_graph.py` still says "batches r455". The batch retired r455 for r473. The same stale ids are in files the change does not touch: `plugin/scripts/langgraph_target.py:206` cites r456, `tests/scripts/test_batch_instruction.py:1` cites "batches r466-r469", and `tests/scripts/test_shipped_graph.py:1` cites "batches r455". Each should cite its successor (r473, r474, r476 and r477). Nothing checks these citations, so a later reader following them lands on retired lines.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-335/review-1
kind: review
batch: batch-335
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/356
head: 5c02bb37d7217b127c270a1e8c5cf8f24b8584f8
range: ea823ceb0bf289db98c675c532b4848b1f3bf2b1..5c02bb37d7217b127c270a1e8c5cf8f24b8584f8
result: clean
---

# batch-335 review 1

## Verdict

The batch builds both items. i1398's stub of `work batch done` now runs the same `unmergeable` check the real `checked` runs, with the same reason and names. i1393's graph target names r71's unhandled outcomes and r72's unreplied reasons of the operations a graph declaration's members request. Nothing needs fixing now; there are two observations.

## Findings

### f1 Minor observation: compile's model declares two refusal reasons that nothing produces
- item: i1393
- where: spec/modules/specification.md:314
The model line adds `operation outcome no member requirement handles` and `replied reason no member requirement has` as refusal reasons of `specification.compile`. The item's Notes also say "the langgraph target refuses such a graph". But r71 and r72 only ask the graph target to name these gaps. No line asks the langgraph target to refuse, and `spec_graph_render`'s langgraph path does not refuse on them; only r68 and r69 refuse there. The two strings are used only as notice reasons. I checked `spec_graph_answers.py`, which defines them as notice names only, and the render diff, which only adds them to `text` and `notices`. As a result, the declared refusal reasons can never occur, and a run of `batches.run` compiled with the langgraph target still does not catch the R8 gaps at compile time. Follow-up: write the langgraph refusal lines as a new item (as r68 and r69 did for r66 and r67), or drop the two reasons from the model until such a line exists.

### f2 Minor observation: path 7 no longer exercises the repair when a submit is refused for a merged commit citing no item
- item: i1398
- where: tests/scripts/test_batches_run_paths.py:90
Path 7's assertions changed from `len(submits(world)) == 2` to `== 1`, plus a check that `batch done t1` ran twice. The finish stub now refuses the bare commit first, so t1 is repaired through `batches.finish`'s r348 route. The `batches.submit` refusal that i1397 added (r350, r351) is no longer reached by this compiled-graph path. This matches the real shop and the item asks for exactly that parity, so it is not a weakened test. I checked whether r350 and r351 are still tested elsewhere: they are, in `tests/scenarios/batches_handlers_route_merged.py` and `batches_handlers_route_review.py`. What is lost is that coverage through the whole run graph.

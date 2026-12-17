---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-483/review-1
kind: review
batch: batch-483
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/528
head: 090a35aadfef708339ebd8af0da110bd76a9a351
range: 076f764ca2496cb8dadbbfaba1888f6e4c8b0ada..090a35aadfef708339ebd8af0da110bd76a9a351
result: fix-now
---

# batch-483 review 1

## Verdict

The code builds every requirement line of i1724 (graphs r85-r94 and graph-runner r40-r46), and the scenarios check each one with values the node must not take. One finding needs fixing: the change goes against design-decision 0200, which is still accepted. There are two observations.

## Findings

### f1 Important fix now: agent choices are now compiled in, against design-decision 0200, which is still in force
- item: i1724
- where: plugin/scripts/langgraph_target.py:108
The risk: the change goes against an accepted `judgement` decision without superseding it. What I verified: `spec/decisions/0200-a-program-s-agent-choices-are-run-time-settings-never-compiled-in.md` is `status: accepted`, `tier: judgement`, and the brief lists it as in force. Its Decision says the agent, agent model and effort "are read from the shop's settings each time the node runs, never written into the compiled program". Its Alternatives section names "Keep the values compiled in" as the option it rejected.

This change does the rejected thing. `settled` writes `agent`, `model` and `effort` into each agent node. `written` calls it before building the source, so `spec compile --target langgraph` prints them, and `batch_graph_run.compiled` and `shipped_graph.source` embed them in the run's program. `chosen` in `langgraph_nodes.py` no longer reads any settings. The `SETTINGS` constant is gone, and so is `test_the_settings_file_is_read_at_each_node_run`, the test that checked the decision.

The person's direction in i1724 (quote-410, "settle at compile time, the simplest") does change the decision. But no superseding design-decision was written, so the decision index and every later brief still tell agents the opposite of what the code does.

Fix: on i1724's branch, write a design-decision with `work decision "<title>" --summary "<one sentence>" --tier judgement --decision "<text>"`. It should say that agent nodes are settled from the settings file when the graph is written (each batch run writes its graph once, at its start), cite quote-408 to quote-410, and supersede 0200. Then 0200 is no longer listed as in force.

### f2 Minor observation: the change is over the size limit
- item: -
- where: -
`## Size` gives 26 files, +1104 -884, against a limit of 1000 changed lines. The whole change is i1724, the batch's only item. Most of the lines are spec text and generated text, not code:
- the regenerated `features/graph-runner.feature` (about 260 lines of retired scenarios removed) and `features/graphs.feature`;
- the grammar corpus copies `grammar/corpus/spec/graph-runner.md` and `grammar/corpus/spec/graphs.md` (about 770 diff lines);
- the 14 retired lines and 17 new lines, repeated across `spec/capabilities/*.md` and `spec/adapters/cli.toml`.

### f3 Minor observation: the code map still cites retired graph-runner ids
- item: -
- where: docs/reference/code-map.md:532
The `tests/scenarios/graph_runner_world.py` row still says "(`denied`, r28)", but this change renumbered that file's docstring to r42. The `scripts/langgraph_lookups.py` row (graph-runner r28) and the `scripts/langgraph_prompts.py` row (`prompt_slices`, graph-runner r29) also cite ids this batch retired, which are now r42 and r43. Nothing breaks, but a reader who follows those ids lands on retired lines. Fix: change r28 to r42 and r29 to r43 in those rows.

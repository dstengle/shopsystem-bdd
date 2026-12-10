---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-325/review-1
kind: review
batch: batch-325
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/346
head: c0c6f8a6d722d36d3673f71f87e9b1ff2b22f9e4
range: 780be12c41581dc4957456178753d0ad2892b7a5..c0c6f8a6d722d36d3673f71f87e9b1ff2b22f9e4
result: fix-now
---

# batch-325 review 1

## Verdict

The batch builds i1382's four lines (r66–r69) and i1373's three lines (r330–r332) on `work batch route`. Each check in Runs passed, as it did at the base. One finding to fix: i1373 removes the only tests of the path the live driver uses to park an item with an implementer's question. The size is under the limit (+615 −176, limit 1000).

## Findings

### f1 Important fix now: the driver's own park-with-question path is left with no test
- item: i1373
- where: shopfloor/tests/scenarios/batches_handlers_driven.py:136
i1373 retires the scenarios of r259, r262 and r270. With them it deletes the `parks` Then handlers in `batches_handlers_driven.py` and `batches_handlers_driven_review.py`, and the `--question` passing in their Whens. Those handlers were the only tests that:
- `work batch advance --question <task|item> <text>` takes `park item` and leaves the item `needs-input`, with the implementer's question written into it;
- `plugin/workflows/batch.js` passes the question on: ``work batch advance ${B} --json${asking}`` with ` --question ${task} ` at line 81, and `questions = await fix(step)` at line 191.

That path is still how the live driver parks. batch.js calls the advance, not `work batch route`. The `batch_advance.py` docstring now names r330, r331 and r332 for it.

What I verified: a search of `tests/` for `--question` with `advance`, and for the batch.js strings, finds nothing. `test_batch_workflow.py::test_it_takes_a_question_in_the_implementers_own_words` only checks that batch.js reads a question from the reply. It does not check that the question reaches the advance, or that the advance parks with it.

The new `batches_handlers_route_park.py` covers only `work batch route`'s returned request. So the behaviour the person relies on, "the driver shall park the item with the open question", has lost its test.

Fix: restore the coverage as a script test, for example in `tests/scripts/`. It should run `work batch advance --json --question t1 <text>` (and `--question <item> <text>` for a correction) over a building batch. It should assert the `park item` step was taken, the item is `needs-input` and the question is in the item file. It should also assert batch.js still passes ` --question ${task} ` and `questions = await fix(step)`.

### f2 Minor observation: graphs.md alone loses its `unbuilt:` line
- item: i1382
- where: shopfloor/spec/capabilities/graphs.md:11
Commit c0c6f8a6d deletes `unbuilt: []` from the front matter of graphs.md. The other 44 capability files, batches.md included, keep `unbuilt: []` once their lines are built. Nothing breaks: the runs pass and a missing list reads as empty. Still, graphs.md is now the only capability with a different front matter, so whatever wrote that commit treats an empty list unlike `work batch done` does elsewhere. Reproduction: search the capability files for `^unbuilt:`; graphs.md is the one with no match.

### f3 Minor observation: the langgraph target now refuses every declared graph of a service with no route operation
- item: i1382
- where: shopfloor/plugin/scripts/spec_graph_routes.py:707
If no command is bound to `<service>.route`, `listed` returns `[]`. Every member line of that service's graph is then unrouted. So `spec compile --target langgraph --operation <op>` refuses any graph of a service other than batches, and the graph target names all of that graph's members as gaps. r66 and r68 read this way, since no routing decision takes those lines. But no line says which routing decisions a service with no route operation has. A context whose graphs are run only through spec_program's runtime, never through a route command, can no longer compile them for langgraph. It is recorded here so that rule is stated, as a line or a decision, before a second service declares a graph.

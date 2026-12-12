---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-365/review-1
kind: review
batch: batch-365
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/386
head: d034faccfa9568cbf94f79a61f7901a9e768b972
range: ea5f02a0ea6fbb100e50ffe6acd366d1bdcc40fc..d034faccfa9568cbf94f79a61f7901a9e768b972
result: fix-now
---

# batch-365 review 1

## Verdict

The batch builds all six lines of i1470. One finding needs a fix: the compiled program takes its agent models from the settings at the batch's base revision, not from the current ones. No run in the brief failed, and the change is under the size limit.

## Findings

### f1 Important fix now: the agent models are read from the settings at the batch's base revision, not the shop's current ones
- item: i1470
- where: shopfloor/plugin/scripts/langgraph_target.py:225
`written(root, operation, home)` is called by `batch_program.compiled` with `root` set to the detached worktree of the batch's base revision. It passes that `root` to `wired`, which reads the agent models with `models(root)` (line 248). That reads `.shop/delivery.toml` as committed at the base revision. `home` is used only for the paths in the source.

Risk checked: whether the base checkout's settings reach the run in any other way. They do not. `wired` writes each node's `model` into the compiled graph, and `langgraph_runtime.once` passes `node.get("model")` to `claude --model`.

So if the person changes `[agents]` in the base checkout after `work batch start`, or has not committed the change, `work batch run <batch> --program-driver` silently ignores it. It runs hours of agents on the old models, or on the default (opus for most roles) where the base names none. Compiling again does not help, because the base revision never changes.

This goes against decision 0200: agent choices come from the shop's settings when the node runs, "so tuning them for an experiment needs no new compile". i1459 holds the full run-time read. Until now a compile at least read the current checkout's settings, and this change takes that away for the new command.

Fix: read the roles from the context the program runs in, by giving `wired` the `home` folder for `models(...)` while the specification and contracts still come from `root`. Add a test where the base checkout's `[agents]` differs from the base revision's.

### f2 Important observation: new lines, terms, code names and documents use the word program, which decision 0192 retires
- item: i1470
- where: shopfloor/spec/vocabulary/execution.md:169
Decision 0192 is in force. It says the word program is not used for a compiled graph or its run in a requirement line, an item, a code or test file name, a code-map row or a document, and that a review raises each new use.

The change adds:
- the model objects and terms `compiled program` and `program run`, and the parameter `program driver`
- lines r405 to r410, which use them
- the option `--program-driver`
- the files `batch_program.py`, `batches_handlers_program.py` and `test_batch_program.py`
- new text in the code map, the command reference and the changelog

Decision 0192's words are graph, run and graph runner. The later decisions 0200 and 0201 say "compiled program" themselves, so the decisions in force disagree. The item's lines were accepted with these words, and a reword needs new ids. Either a decision supersedes 0192 on this point, or an item rewords these lines before more lines stand on the terms.

### f3 Minor observation: where LangGraph is missing, routing the entry of a building batch returns both a next request and a refused end
- item: i1470
- where: shopfloor/plugin/scripts/batch_route_build.py:124
`entry_no_library` (r409) cannot see whether the run was requested with the program driver. It holds for any batch not awaiting its merge when LangGraph is not installed. `entry_building` (r325) and `entry_in_review` (r326) hold for the same node run, and `batch_route.route` collects every decision's result.

Read in the code, not run: in an interpreter without LangGraph, `shop work batch route batch-1 --from batches.run --json` on a building batch returns the `batches.resume` request together with `ends: refused (graph library missing)`. Before this change it returned the request alone.

No client meets this today. The batch workflow uses `work batch run` and `work batch advance`, and a compiled program routes with the interpreter that already has LangGraph. A later runner that routes without LangGraph would be told both to go on and to stop.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-388/review-1
kind: review
batch: batch-388
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/409
head: 69377b10453e4d881c51e7bf412614e634ebf9c9
range: d0c9759f92c4c84fb4bb39bc93fb26a7318097e2..69377b10453e4d881c51e7bf412614e634ebf9c9
result: clean
---

# batch-388 review 1

## Verdict

The batch builds i1546's five lines: r455-r457 in the run, r81 and r82 in `spec shipped graph`. I found nothing to fix before the merge. There are three minor observations and one drop. I ran nothing. This rests on reading the change, the code it calls and the brief's Runs, which all passed. None of those Runs is the test suite.

## Findings

### f1 Minor observation: new text calls the shipped graph's source a program
- item: i1546
- where: shopfloor/docs/reference/code-map.md:290
Decision 0192 retires the word program for a compiled graph or its run in documents, code-map rows, lines, items and file names, and says a review raises each new use as a finding. This change adds several:

- the code-map row of `scripts/shipped_graph.py`: "the program a batch's run is run on";
- the code-map row of `tests/scripts/test_shipped_graph.py`: "its program's folders, settings and programs";
- the docstring of `compiled` in `plugin/scripts/batch_graph_run.py`: "The path the program of the batch's graph is kept at";
- the module docstring of `plugin/scripts/shipped_graph.py` ("a run writes its program from it") and the docstring of `source` ("The program of the graph the plugin ships");
- docstrings and names in `tests/scripts/test_shipped_graph.py` and `tests/scenarios/batches_handlers_graph_shipped.py` ("the program run holds the nodes").

The same texts also use "program" for a script the CLI adapter contract names, which is a correct use, so the two meanings sit side by side. No behaviour is affected. Fix: say "the graph's source" or "the graph file" for what is written and run, and keep "program" for the contract's `[programs]`.

### f2 Minor observation: a context whose own program is named work has the shipped graph run that program
- item: i1546
- where: shopfloor/plugin/scripts/langgraph_source.py:98
The risk I checked is a name collision between the plugin's programs and the user's. The constants merge the plugin's own programs with the context's, and the context's win:

```
{**(own or {}), **programs(root)}
```

The shipped graph's commands all start with `work` (`work batch done`, `work batch route`). A user's `spec/adapters/cli.toml` names the programs of the user's own product. If one of those is called `work`, `run_script` in `langgraph_nodes.py` runs it with `batch route ...` and the batch ends broken. `prompt` in the same file also derives the path of `shop` that the agents are given from that program's folder.

The item's notes ask for this precedence ("the plugin's own programs where the context's CLI adapter contract names none"), and `test_a_program_the_context_s_contract_names_is_the_context_s` fixes it, so it is not a wrong answer against a line. A possible hardening is to run a shipped graph's commands always with the plugin's own programs, since the graph and its commands are the plugin's.

### f3 Minor observation: the change is over the size limit
- item: i1546
- where: -
The range changes 32 files, +1037 -129, against a limit of 1000 changed lines. i1546 is the batch's only item and makes all of it. The generated `plugin/graphs/batches.run.json` is 334 of those lines. The generated features and grammar corpus make up much of the rest, so the hand-written part is well under the limit.

### f4 Minor drop: a missing space in the list of file forms
- item: i1546
- where: shopfloor/plugin/scripts/model_forms.py:115
The edit beside the new `shipped graph` form lost the space after a comma in the next entry:

```
Form("catalogue entries",plugin_home.relative(plugin_home.CATALOGUE_ENTRIES), "spec catalogue entry"),
```

It has no effect on behaviour, and ruff passes.

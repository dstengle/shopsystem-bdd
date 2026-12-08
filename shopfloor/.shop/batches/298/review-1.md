---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-298/review-1
kind: review
batch: batch-298
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/320
head: 6223f413a9552a5012a83470d9c8989477227f33
range: edbaaca47ced6541875bb4f6310f321bdba62fe2..6223f413a9552a5012a83470d9c8989477227f33
result: fix-now
---

# batch-298 review 1

## Verdict

The batch builds graphs#r46 and graphs#r47 for the gherkin target, and the new repair entry for i1252. One finding to fix: the change also refuses `--Mermaid-format` with the langgraph target, which no line asks for.

## Findings

### f1 Important fix now: the langgraph target now refuses the Mermaid format, which no line asks for
- item: i1261
- where: plugin/scripts/spec_graph_render.py:144
`READS` gives the langgraph target only `("operation",)`. So `unread()` now refuses `shop spec compile --target langgraph --operation <op> --Mermaid-format`, naming `--Mermaid-format` and the langgraph target:
```
READS = {"gherkin": (), "graph": ("operation", "Mermaid_format"), "langgraph": ("operation",)}
```
Before this batch that request ran and the flag was ignored. graphs#r46 and graphs#r47 name only the gherkin target. No line of the batch asks for this refusal, and neither does the graphs capability. The CHANGELOG entry (plugin/CHANGELOG.md:74) also announces it: "and `--target langgraph` with `--Mermaid-format`, is refused". This is a new refusal on an existing command, with no line, scenario or test behind it. Fix: add `"Mermaid_format"` to the langgraph entry of `READS`, or check only the gherkin target. Then drop the langgraph clause from the CHANGELOG entry. If the person wants the langgraph refusal, it needs its own item with a line.

### f2 Minor observation: no run shows the new scenarios g46 and g47 passing
- item: i1261
- where: tests/scenarios/graphs_handlers_targets.py:73
`## Runs` has no pytest run, so nothing given shows that the scenarios for r46 and r47 pass. Two things the new test code relies on could not be checked from the brief:
- The `compiles` handler now adds `--operation` for every Given of kind `operation` in any scenario it takes (any scenario that says "with the gherkin target" or "with the graph target"). It does this without checking the target.
- The Then "names the Mermaid format" reaches the new `NAMED` branch only if `requested.py:207` rewrites a parameter's noun phrase to "the `--Mermaid-format` option".

What I verified: `requested.py:198-207` does that rewrite for a parameter that has an option, so the second point is plausible. I did not run the suite. Run `pytest tests/` on graphs.feature before the merge.

### f3 Minor observation: the implementers service entry still says only a refused finish
- item: i1252
- where: spec/vocabulary/agents.md:11
The new repair entry says "a task whose finish or submit was refused". The service's own entry still says "repairing a task whose finish was refused". i1252 asks only for the repair entry, and idea i1282 already holds the rest, so this is recorded and does not hold the merge.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-319/review-1
kind: review
batch: batch-319
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/341
head: 832857648d7acc4cfa81696d7b462606275ac215
range: d0dc3e1bbb1be79f5d95de033f457b3eb1bc24a0..832857648d7acc4cfa81696d7b462606275ac215
result: clean
---

# batch-319 review 1

## Verdict

The batch builds all six lines of i1344. The grammar now parses two "whose" clauses joined by "and". The logical form keeps both clauses as the `every` box's conditions. `spec logic` translates the line with no unread lines, which is now asserted. `spec compile --target graph --operation` gives each transition `fan-outs` with its `restrictions`. The graph runner's existing `every`-body evaluation runs the node only for a thing that meets both clauses, and the r16/r17 scenarios drive that through given tables. All five checks in Runs pass, as they did at the base. The change is 557 lines, under the limit. No test is removed or weakened: the translate Then is stricter. There is nothing to fix now, and three observations.

## Findings

### f1 Minor observation: the graph target now imports the LangGraph program's flow module
- item: i1344
- where: plugin/scripts/spec_graph_fans.py:9
`spec_graph_fans` is the graph target's code, called from `spec_graph.built`. It gets its fan-outs from `spec_program_flow.fanning`, which lives in the module of the LangGraph program (`spec_program_flow`'s docstring and code-map row: "what a langgraph program's transition passes"). Until now the reliance went the other way: `spec_program` builds on `spec_graph`, and `spec_graph_taken` serves both. Decision 0189 keeps how a run is realised in the LangGraph adapter, so the model-side compile should not depend on that adapter's module. Import-linter has no contract on this, so the check passed. A cheap fix would be to move `fanning` (and `_requests`/`_object`) into `spec_graph_fans` and have `spec_program_flow.fan_outs` call it there.

### f2 Minor observation: `fan-outs` is added to the graph compiled without an operation, and the text output does not show it
- item: i1344
- where: plugin/scripts/spec_graph.py:215
graphs r65 asks for the fan-out's restrictions when the specification is compiled "with the graph target and the operation". `built` adds `"fan-outs"` to every transition whether `operation` is set or not, so `spec compile --json` without `--operation` gains the key too. `spec_graph_render`'s text form prints neither `fan-outs` nor `inherits` (a grep of spec_graph_render.py for `fan|inherits` finds nothing), so only `--json` shows r65's answer. Both are harmless today, and `inherits` set the precedent. They are recorded so the text output and the operation-less compile get a line if someone relies on them.

### f3 Minor observation: rc-whose-and joins exactly two attribute "whose" clauses
- item: i1344
- where: plugin/scripts/spec_rgl_rel.py:136
`B_WhoseAnd : B_WRS -> B_WRS -> B_RS` takes two `T_WhoseOf_B` clauses and returns an `RS`. A third clause ("whose triage is `fix now` and whose status is `open` and whose round is `1`") has no tree. Neither does an attribute clause paired with a relation clause (`r<n>_Whose_S`, "whose worktree holds a file"). Such a line does not parse. No line of this batch asks for either form, and i1342's r293 needs only two clauses. The construct's Form in constructs.md says two, so this is consistent. Reproduction: parse a line of three "whose ... is ..." clauses on one noun.

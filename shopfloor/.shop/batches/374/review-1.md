---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-374/review-1
kind: review
batch: batch-374
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/395
head: 241c654daaeddb095f25346d074719fd00741b2a
range: d9744d5018255741786ace4833ef332db1bd4002..241c654daaeddb095f25346d074719fd00741b2a
result: clean
---

# batch-374 review 1

## Verdict

The batch builds its three items. Nothing needs fixing before the merge: five observations, the size among them.

i1507: both tasks, their given modules, their hidden checks and the four wrong builds match the item. The order of removed notes, stars on equal titles and a file of today were each read against the checks. i1476: every node the graph adapter contract binds has a refused, broken and killed case. The one strict xfail names i1513, as the item asks. i1495: the schema, StructuredOutput added through `--agents`, the events, the outcome read from `structured_output` alone and the report are built as r33, r34 and adapter decision 0016 say, but for the edges below. No test was removed or weakened: the changed assertions follow the changed form of the reply. No check in the brief's runs failed. Those runs hold neither the chores' pytest checks nor the provider-marked contract scenarios (print#r8, print#r9), so this review did not see them pass.

## Findings

### f1 Minor observation: a reviewer asked again is held to a reply schema, and its findings are kept nowhere
- item: i1495
- where: plugin/scripts/langgraph_nodes.py:124
The item gives a schema to each agent node "but the reviewer's", and adapter decision 0016 says the reviewer is the one agent given none. The code decides this by `keep`, not by the operation. The risk I checked was `reviews.review` run a second time, after a conclude refused for a reply outside the findings form (batches r380). That node run follows `reviews.conclude`, whose reply names no review brief. So `findings(because)` is None, `keep` is None, and the reviewer gets `--json-schema` with `ANY_OUTCOME` and the generic prompt.

Its findings then go only into `report`, never to the findings file. The next conclude reads the old file again and is refused a second time. The fixture says the same in `World.claude`: "a reviewer asked again follows no brief, so it is held to one".

It does not hold the merge, because the second reply was not kept at the base either: `keep` was None there too, and the run ended refused in the same way. Fix: give the second review its brief and findings file, or at least leave `reviews.review` out of the schema by its operation. i1494 reworks this path (it retires r380) and is a natural place for it.

### f2 Minor observation: the report of an agent whose final result is an error is dropped
- item: i1495
- where: plugin/scripts/langgraph_nodes.py:159
r34 says the graph runner keeps a node run that has the report whenever the Claude CLI returns a final result that has one, with no exception. `answered` returns `reply("broken", ...)` for an `is_error` final result without the `report` it was passed, and `test_an_error_stays_broken_and_output_with_no_final_result_names_what_was_printed_beside_its_events` asserts the content is None. An implementer stopped by a turn or budget limit therefore leaves no prose in its node run, where the person would most want it.

The item's notes say an error "stays broken as today", so this is the shaped behaviour and the line is wider than it. Fix: pass the report as the content of the broken reply, or narrow the line with a new id.

### f3 Minor observation: the command reference still says the outcome is the JSON the final result ends with
- item: i1495
- where: plugin/docs/reference/commands.md:1912
The text on `--target langgraph` says an agent node runs with "its outcome the JSON reply its final result ends with". After this batch the outcome is read from the final result's `structured_output`, and JSON in the prose is never read. The file is not among the chore's files, so the task could not change it. Fix in a later item: say the outcome is that of the reply schema the agent's run is held to, and that its prose is kept as its report.

### f4 Minor observation: a missing space in the Claude CLI contract's `prompt` term
- item: i1495
- where: adapters/langgraph/provider/missingmass.io/shopsystem/claude-cli/2.1.340/contract.toml:33
The term now reads as below, with no space after the semicolon. It is text only and nothing reads it as data.

```
--json-schema when it gives a reply schema;`--setting-sources ''` reads no user
```

### f5 Minor observation: the change is over the size limit
- item: -
- where: -
The range changes 58 files, +1976 -141, against a limit of 1000 changed lines. i1507 (the two tasks with their checks, references and wrong builds) and i1495 (the reply schema across the adapter spec, runtime, evaluations and tests) make most of it. i1476's test file and fixture make the rest. i1507's notes alone estimated about 820 lines, so the three items together could not fit one batch.

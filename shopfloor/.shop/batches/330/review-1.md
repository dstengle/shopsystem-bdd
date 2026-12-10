---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-330/review-1
kind: review
batch: batch-330
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/351
head: 4d93a81f2737f18b1eb85a4c0f6123a9e24b11a9
range: de615e5be55bc13abda47f90c804bb7cc003b179..4d93a81f2737f18b1eb85a4c0f6123a9e24b11a9
result: fix-now
---

# batch-330 review 1

## Verdict

The batch builds i1383's lines: graph-runner r18–r22 and graphs r70. It leaves the LangGraph adapter's read-binding lines live after deleting the code and the tests that realised them, so there is one finding to fix.

## Findings

### f1 Important fix now: the adapter's read-binding lines stay live after their code and tests are deleted
- item: i1383
- where: adapters/langgraph/spec/capabilities/langgraph.md:52
What is wrong:
- The batch deletes `spec_program_runtime_reads.py` and its test, `tests/scripts/test_spec_program_runtime_reads.py`. That test covered the adapter's r9, r10 and r13. The batch also removes the test's exemption from `test_shop_run.py`.
- After this change the program reads nothing. `spec_program.program` no longer calls `reading`, `taking`, `unread` or `unreturned`.
- Yet the adapter capability still keeps r9–r13 live, with `unbuilt: []`. It states, as current behaviour, that a read binding is read and that a read object without a supplied attribute fails the run as broken. Its Purpose also says "the read bindings stay until i1384 retires them".
- Adapter ADR 0007 still says the langgraph target refuses a condition's referent of a kind no read binding returns. The target no longer does.
- `spec_program.py` keeps `reading`, `taking`, `condition`, `refers`, `orders`, `unread`, `unreturned` and `relations`. Only tests call them.

Why it matters: live lines now say the runtime does things it no longer does, and the tests that held those lines were removed.

Fix: make the adapter spec say what the code does. Either:
- list r9–r13 in the adapter capability's `unbuilt:`, say in its Purpose that reads are no longer performed, and drop the uncalled helpers and their tests along with ADR 0007's claim; or
- retire r9–r13 now rather than in i1384.

Do not leave them live and unbuilt.

### f2 Minor observation: a plain edge passes no reply, and gives one node run only within a single step
- item: i1383
- where: plugin/scripts/spec_program_runtime.py:161
The `take` entry (specification vocabulary, used by r18) says the node run takes "the reply, errors included, of the node run whose routing returned the next request". It also says one node run takes every next request that names only the run's own things. A plain edge carries no `because`, so a node reached that way takes no reply. Today these are only `batches.brief` and `batches.submit`, both script nodes, so nothing is lost yet.

In real LangGraph, a node targeted by a plain edge runs once per superstep that routes to it. Two tasks reaching `batches.submit` in different supersteps, for example after an `implementers.repair` loop on one task, give two submit runs. The tests run on a stand-in StateGraph, so they cannot show this.

### f3 Minor observation: two exits in one step write the `outcome` channel twice
- item: i1383
- where: plugin/scripts/spec_program_runtime.py:202
`outcome` and `reason` have no reducer. Under real LangGraph, two Sends of `exit` in the same superstep would make LangGraph raise an invalid-update error instead of returning an outcome. No graph today returns two exit nodes at once.

### f4 Minor observation: graph-runner's Purpose and r8's `Relied on by` are stale
- item: i1383
- where: spec/capabilities/graph-runner.md:22
- r8 still says `Relied on by: graphs#r60`, and this batch retires graphs r60. It should name graphs#r70.
- The Purpose still describes transitions taken on a condition, fan-outs and forwarded things. Those lines are now retired.

### f5 Minor observation: the item's Notes ask for adapter-side work the batch does not deliver
- item: i1383
- where: plugin/scripts/spec_program_runtime_nodes.py:120
- **Prompts (D16, D19, D26):** the Notes say agent prompts are "templates copied from workflows/batch.js's texts", so that i1265's run 3 compares drivers rather than prompts. `prompt` writes one generic text instead: "Carry out the operation X with ... It follows ...".
- **Adapter r6 (D5):** the Notes ask for it to be rewritten. It is unchanged.

No requirement line of the batch asks for either, but the comparison the item is for depends on the prompts.

### f6 Minor observation: a run is refused for a missing parameter that is not a thing
- item: i1383
- where: plugin/scripts/spec_program_runtime.py:63
`entered` lists every parameter of the entry operation, including text ones with `kind: None`. `requested` refuses a run lacking any of them as `shared referent the request does not name`. r20 is about a shared referent only. `batches.run` takes only `batch` today.

### f7 Minor observation: bad usage of the route command refuses the run instead of failing it as broken
- item: i1383
- where: plugin/scripts/spec_program_runtime.py:111
`routed` maps any non-`returned` route reply that is not `broken` to `refused`. A `bad usage` from `work batch route` itself, meaning the runtime spelled its words wrongly, would refuse the run under r8 rather than fail it as broken. The adapter's r17 and decision 0115 make bad usage of every other command break the run.

### f8 Minor observation: the change is over the size limit
- item: i1383
- where: -
48 files, +977 −2493, against a limit of 1000 changed lines. All of it is i1383, and most of it is the evaluator, fan-out, reads and inherits code and tests being deleted.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-293/review-1
kind: review
batch: batch-293
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/315
head: 017fbe817ef1c6571c12f39f8c90fa0333789573
range: c38eb17cc4388678bef4d6a96f3f8968a461bffe..017fbe817ef1c6571c12f39f8c90fa0333789573
result: clean
---

# batch-293 review 1

## Verdict

The batch builds both items. i1272's chore stays inside its listed files and its check covers the two exit lines. i1268 builds graphs r36-r38 in `spec_graph.built` and adds scenarios, handlers and code-map rows. Every run passed, and the change is within the size limit. One hardening observation, nothing to fix now.

## Findings

### f1 Minor observation: the Mermaid render crashes when a member line reaches an outcome the entry operation does not declare as an exit
- item: i1268
- where: plugin/scripts/spec_graph_render.py:284
Risk: `built` adds an exit transition for every outcome a member line reaches (`Line.reaches`). `mermaid` then looks up `exits[t["exit"]]`, which holds only the outcomes the model declares for the entry operation.

I checked `spec_graph.outcomes` and `missing`. An operation whose refusal has reasons declares only `refused: <reason>` outcomes, never a bare `refused`. A member line that says "shall refuse the request to …" with no reason gives the exit `refused`. `missing` already treats that as reaching every `refused: <reason>` exit, but `mermaid` raises a KeyError on the same transition. The same happens when a line completes the request of an operation that declares no `done` (for example one whose only outcome is `returned`).

Text and JSON output show a transition to an exit that `exits` does not list. `batches.run` (`done | refused`, no reasons) is not affected today.

Reproduction: declare a graph of an operation whose outcomes are `done | refused: r1`. Add a member line that refuses its request with no reason. Run `shop spec compile --operation <op> --Mermaid-format`.

Fix: draw a reasonless refusal to each `refused: <reason>` exit. Leave an undeclared outcome as a plain notice rather than an exit edge.

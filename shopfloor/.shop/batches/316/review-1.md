---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-316/review-1
kind: review
batch: batch-316
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/338
head: 46bc5b6054a43f584c6cdbb2ade882c59871debf
range: e70019c7d3fd807f21edf8758b51a7d5b16a17b4..46bc5b6054a43f584c6cdbb2ade882c59871debf
result: clean
---

# batch-316 review 1

## Verdict

The batch builds all three requirement lines of i1335. `cli.toml` now binds `batches.finish` with the batch and the task, and `batches.park` with the batch, the item and `--question`. The model's `finish(task, batch)` and `park(item, batch, question)` match those tables. The runtime gives a node run the replied reason of the run it is reached from as its question and spells it as the node's question-kind option. The scenario handlers pick the task and the item out of the When whether or not it names the batch. No test was removed or weakened, and the feature files are what `features generate` writes. The code map rows are updated for `asked` and the graph-runner test files, and every check in `## Runs` passed at Head. No finding holds the merge; there are two observations.

## Findings

### f1 Minor observation: a question can be spelled twice when the request already gives the node its question
- item: i1335
- where: shopfloor/plugin/scripts/spec_program_runtime_nodes.py:150
`asked` always appends the node's question-kind option after the words the node run already has. A node run that is not taking a read object gets its words from the run's own `arguments` for the operation. If those already hold `--question <text>`, and the run it is reached from replied a reason, the node runs with:
```
work batch park batch-1 i1 --question <given> --question <reason>
```
argparse keeps the last one, so the given question is silently replaced by the refusal's reason. No client sends a park question in a run's request today, so this is hardening only. A fix would be to skip the append when `words` already holds the option.

### f2 Minor observation: the batch's scenario runs are not among the given runs
- item: -
- where: -
`## Runs` gives size, `tools check`, `features generate --check`, `features bindings --unbound` and `spec decisions --check`, but no pytest run of the scenarios. That leaves the new g298, g299 and g11 scenarios unchecked here, along with the changed `batch_done` and `batch_park` handlers, which used to take `step.names[-1]` and now look the task or item up among the Givens. I read the handlers and the program built for g11 (`graph_runner_programs.taken`: the entry refuses with `REASON` and the reached node has the `--question` parameter `ASKS`), and I found nothing wrong in them. Whether they pass was not checked in this review.

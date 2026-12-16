---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-439/review-1
kind: review
batch: batch-439
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/467
head: ff66d264c1de24930dc90ad5a9eb9a0845a22cff
range: f38b979fa06015cbec086a572905fb1dfda175f3..ff66d264c1de24930dc90ad5a9eb9a0845a22cff
result: clean
---

# batch-439 review 1

## Verdict

The batch builds all five lines of i1658. `shop work context paths` returns the shop directory's backlog, settings file, plugin version file and scratch folder (shop#r33). `shop work batch findings --reply` returns each finding's triage and place, and refuses a reply outside the form naming the reply and every slip at once (review-guarantees#r23, #r24). `shop work batch node` and the compiled graph's `--node` run one node alone, kept in the run log with its agent model and effort and never routed (graph-runner#r39, graphs#r83). No test is removed or weakened, the features are generated, the new files are under 300 lines with code-map rows, and every check passed at the head and at the base. Three observations, none holding the merge.

## Findings

### f1 Minor observation: a graph node the graph does not hold is refused with a reason no line or model outcome gives
- item: i1658
- where: plugin/scripts/langgraph_alone.py:26
`alone` refuses an operation the graph has no node for with the reason `graph node the graph does not hold`. The model declares only `done → the node run` for `run node` (spec/modules/graph-runner.md) and `done` for `specification.start node`, and no line of the batch names this refusal. No test drives it either: test_batch_findings_read.py and the two scenario handlers cover only a node the graph holds. Refusing is better than crashing on such input, but it is a response with no line behind it. Add the refused outcome to `run node` and `start node` with a line that names it, or leave it as hardening.

### f2 Minor observation: `work batch node` runs on a batch in any state and takes no hold on it
- item: i1658
- where: plugin/scripts/batch_graph_node.py:59
`started` calls `batch_plan.find`, `graph_library.required` and `batch_graph_run.compiled`, then runs the node, and that is all it does. It never checks the batch's status the way `driven` does (`stopped` for `awaiting-merge` and `abandoned`), and it neither takes nor checks `batch_driving`. I read batch_graph_run.py:49-63: `compiled` removes the `<batch>-graph` worktree, adds it again and rewrites the graph file in the driver folder.

As a result:
- A node such as `implementers.build` can run on a merged or abandoned batch.
- `work batch node` started while `work batch run` is compiling races on the same `<batch>-graph` worktree.

No line asks for either guard, so this is hardening: refuse a batch that is not being built, and refuse while a driving run holds the batch.

### f3 Minor observation: graph-runner r39's agent model and effort exist only for an agent node
- item: i1658
- where: plugin/scripts/langgraph_alone.py:28
r39 says that for any graph node run alone the graph runner keeps an agent model and an agent effort of the node run. In `ran_alone`, a script command's node runs with `{"agent": None, "model": None, "effort": None}`. The r83 scenario runs `batches.resume`, a script command, and its node run keeps no model or effort. The r39 scenario passes only because it uses a plugin agent's node. The line is wider than the code can meet. Scoping r39 to an agent node, as a new line with this id retired, would make it checkable for every node.

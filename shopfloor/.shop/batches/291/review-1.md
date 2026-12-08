---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-291/review-1
kind: review
batch: batch-291
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/313
head: 1829b8485ca7c009ff0cfccc844b87c7a34a4a14
range: b48f6df55a85abaab4c751870d8abef971fd3aac..1829b8485ca7c009ff0cfccc844b87c7a34a4a14
result: clean
---

# batch-291 review 1

## Verdict

The batch builds i1264's one line, batches#r274, and I found nothing that needs fixing now. `shop work batch run <batch>` is the entry of `batches.run`. Its first request resumes the batch, it then takes the advance's steps, and `workflows/batch.js` begins its run with it before its loop. The spec side matches the item: the operation and graph declaration in `spec/modules/execution.md`, the `run` vocabulary entry, `graph: batches.run` on g259-g274, and the `cli.toml` entry. `features/batches.feature` changed only by the generated scenario, and `features generate --check` passed. No test was removed or weakened, and every run passed at Head and at the base. The size is 135 changed lines against a limit of 1000. Both code-map rows the change touches were updated, and no Python file was added, moved or split.

## Findings

### f1 Minor observation: batches.run's declared outcomes do not match what the command returns
- item: i1264
- where: spec/modules/execution.md:86
The model declares this:
```
operation run(batch)  outcomes: done → the batch | refused
```
But `batch_cli.run` (plugin/scripts/batch_cli.py:209) is `batch_advance.cmd_advance`. It returns a batch step, like `advance(batch)  outcomes: returned → the batch step`, and never gives `done` with the batch. The item's Notes say this choice was made on purpose: the graph's exits are left to its declaration until the generator writes a response to a request. So this is recorded and does not hold the merge. There is a second effect. If `work batch run` is called on a batch with no pending task, for example when the workflow is restarted part way through, no resume happens and the call is just an advance. No line asks for that case yet. I read `batch_advance.py:124-160`, which shows the run has no step of its own beyond the advance.

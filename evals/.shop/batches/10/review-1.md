---
id: review/missingmass.io/shopsystem/evals/batch-10/review-1
kind: review
batch: batch-10
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/526
head: a91e3f26dcc3daafabe3363acb9b4a77fd905fb6
range: 8e8bc9d2a07b97433530dc69309c0d13e891a06e..a91e3f26dcc3daafabe3363acb9b4a77fd905fb6
result: clean
---

# batch-10 review 1

## Verdict

The batch builds all four items and I found nothing to fix now. r42 was already met by `prepare.py`, which writes each arm's node settings into the checkout's delivery settings as `[nodes."<operation>"]`. The batch adds the scenario and its bindings, and the stand-in shop program now records the settings it ran with. r43: `compared` builds each attempt's `result` before `confirmed` copies it, so the person gets every question asked where one is due together with that attempt's check result. r44: an arm whose `nodes` is not a table is refused, naming `<arm>.nodes`. r45: an arm that sets a node its plugin's graphs do not hold is refused, naming the node. In both cases the plan is now written only after both arms are made and checked, so a refused run leaves no plan. i14's chore check passes, and its changes only leave `__pycache__` out of copies and listings; no test lost a case. I found no removed test, no hand-written `.feature` edit (`features generate --check` passed) and no Python file over 300 lines (`run.py` is at 294). The change is within the size limit. Two observations follow.

## Findings

### f1 Minor observation: a plugin graph in another format crashes the run instead of refusing it
- item: i12
- where: evals/scripts/run.py:113
`unheld` reads every `graphs/*.json` of the arm's plugin as `json.loads(...)["nodes"]` and each node as `n["operation"]`. It handles no `KeyError`, `TypeError` or `JSONDecodeError`. Risk I checked: an arm pinned to an older plugin commit whose graph file has another shape. Today's `shopfloor/plugin/graphs/batches.run.json` has `{"entry", "nodes": [{"operation": ...}]}`, so current plugins are read correctly. A graph without that shape would end the run with a traceback rather than a refusal naming the arm. A plugin with no `graphs/` folder is refused correctly, because the glob finds nothing. Hardening: treat a graph that cannot be read as holding no nodes, or refuse and name the file.

### f2 Minor observation: a refused run now leaves an evaluation folder with no plan in the store
- item: i12
- where: evals/scripts/run.py:239
The refusals for r44 still come before the folder is made. The r45 refusal comes after `folder.mkdir`, the lock file and `prepare.arm`'s archive into `folder/arms`, and the plan is not written in that case. As r45 requires, no plan is kept. `folder_of` only picks folders that hold `plan.json`, so the next run is not affected. What is left behind is a dated folder holding just `lock` and `arms/`. A cleanup on refusal, or checking the nodes before making the folder, would leave the store clean.

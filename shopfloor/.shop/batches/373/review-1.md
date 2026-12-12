---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-373/review-1
kind: review
batch: batch-373
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/394
head: 6a32d12760f771813ed6ffa675a29e38dd0d6e6a
range: d5e10a44709018c09fcaf8f4ff82c25e414d5c47..6a32d12760f771813ed6ffa675a29e38dd0d6e6a
result: clean
---

# batch-373 review 1

## Verdict

The batch builds its three items. Each of the six requirement lines is met by the code and bound to a scenario that checks it, and both chores do what their items say. Nothing needs fixing before the merge; there are three minor observations.

## Findings

### f1 Minor observation: a graph that is killed leaves its agents running while the batch workflow is told to take over
- item: i1475
- where: plugin/scripts/batch_graph_run.py:121
The risk I checked is two drivers writing in one task's worktree after a broken graph run. `run_agent` in `plugin/scripts/langgraph_nodes.py:136` starts each `claude -p` with a plain `subprocess.Popen`, with no process group and no parent-death signal. If the graph process is killed (out of memory, SIGKILL), its running agents are orphaned and go on.

`driven` then ends the driving run and returns the instruction to start the batch workflow, and the skill says to follow it at once. The workflow can so dispatch a second implementer into a worktree where the orphan still edits and commits. I found this by reading and did not run it.

Lines r428 and r429 ask for exactly this hand-over, so no line is broken. A later fix could run the graph in its own process group and stop that group before the instruction is given. i1476, which tests the carrying on at each node, is a natural place for it.

### f2 Minor observation: driver_setting.py is in no module of .shop/modules.toml
- item: i1475
- where: .shop/modules.toml:20
Decision 0151 has the Python files of a module declared in `.shop/modules.toml`. The `[execution]` table names `scripts/delivery_settings.py`, `scripts/shop_inspect.py` and `scripts/batch_*.py`, but no pattern there matches the new `scripts/driver_setting.py`. `spec coupling` therefore counts its imports for no module. The same is already true of `scripts/agent_models.py`, so this is a gap the batch extends, not one it opens. The fix is to add both files to the `[execution]` list.

### f3 Minor observation: the change is over the size limit
- item: -
- where: -
The brief gives 45 files, +1026 -40, against a limit of 1000 changed lines. i1475 makes most of it: its scripts, scenario handlers, tests, docs, and the generated feature and corpus text. i1506 is second, with the new task and check folders, whose `every_task.py` and `wrong/built/notes.py` are largely copies. i1504 is small.

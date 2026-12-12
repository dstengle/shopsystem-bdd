---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-369/review-1
kind: review
batch: batch-369
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/390
head: b2f7f6defa122f8d0719b44e7b71471f9678c8d1
range: 0e84ab893316cfba5718f508ae31bbfcf9383f49..b2f7f6defa122f8d0719b44e7b71471f9678c8d1
result: clean
---

# batch-369 review 1

## Verdict

The batch builds all thirteen lines of i1459, and nothing has to be fixed before the merge. There are three observations.

## Findings

### f1 Important observation: the run's log and the batch's measurement do not name the agent, model and effort a node ran with
- item: i1459
- where: shopfloor/plugin/scripts/langgraph_log.py:58
Design-decision 0200 (judgement) says: "Each node run keeps the three it ran with, and a batch's measurement names them."

The first half is built. `once` in `langgraph_runtime.py` puts `agent`, `model` and `effort` on the node run in the run's final state.

The second half is not:
- `log_node_run` is called without `ran`, and its entry in `node-runs.jsonl` has none of the three.
- `knobs_of` in `measure_batch.py` still reads only each role's model, from the settings as they stand when the measurement runs. A node setting, an effort, an agent or a change made during the run never shows.

Why it matters: the settings can now change between two node runs. The log is written as each node run ends, so a run that is killed or broken without printing its final state leaves no trace of what its agents ran with. The item's own notes ask for the three to be kept "for i1471's log", and i1481 plans to read each node run from that log.

No requirement line of the batch asks for this, so it does not hold the merge.

Fix: pass `ran` to `log_node_run` and write the three fields, with the line that gives the log entry's fields, then have the measurement read them. This is a follow-up item.

### f2 Minor observation: `shop work settings set` refuses a node setting or role already written as its own table, the form the recipes show
- item: i1459
- where: shopfloor/plugin/scripts/delivery_settings.py:128
The recipes document a node setting as its own table:

```toml
[nodes."reviews.review"]
effort = "max"
```

Reproduction, from reading the code and not run: with that in `.shop/delivery.toml` and no `[nodes]` header, run `shop work settings set nodes.reviews.review '{ effort = "low" }'`.

`toml_edit.with_key` looks for a region `("nodes",)` and finds only `("nodes", "reviews.review")`. It appends `[nodes]` with `"reviews.review" = { ... }`, which declares the key twice. `tomllib` rejects the result, so the command is refused with a TOML error and nothing is written. `[agents.fixer]` written as a table header follows the same path.

Why it matters: `mended` in `shop_inspect.py` tells the person to run this command to mend a node setting that is out of form, so the remedy fails for the documented form. The refusal is clean and no data is lost. `prices.<model>` goes through the same code and had this limit before the batch.

Fix: have `with_key` replace an existing `[table."key"]` region, or show the inline form under `[nodes]` in the recipes.

### f3 Minor observation: the change is over the review size limit
- item: i1459
- where: -
The range changes 41 files, +1209 -284, which is 1493 changed lines against a limit of 1000. i1459 is the batch's only item, so it makes all of it. Much of the change is generated features, corpus readings and requirement lines, not code.

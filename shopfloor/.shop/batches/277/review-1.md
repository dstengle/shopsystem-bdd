---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-277/review-1
kind: review
batch: batch-277
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/299
head: 7dd06e5e9ed89855898dbdaf61ef42f098f74b31
range: bd099bf1144151c09ae20fdf20393b9c630aa50f..7dd06e5e9ed89855898dbdaf61ef42f098f74b31
result: fix-now
---

# batch-277 review 1

## Verdict

The batch builds all seven lines of i1224: batches r248 to r252, shop r23 and measurement r17. Every listed check passed at the head and at the base, and the change is within the size limit at 826 added and 26 removed lines. One finding needs a fix: `work inspect` now also fails on behaviour that no line asks for.

## Findings

### f1 Minor fix now: work inspect fails on an `[agents]` key that is not an agent role, which no line asks for
- item: i1224
- where: plugin/scripts/agent_models.py:87
`agent_models.problems` reports two kinds of entry, and `shop_inspect.agents` turns each one into a failed inspection:
```
if role not in DEFAULTS:
    out.append((role, "%s is no agent role (%s)" % (role, ", ".join(DEFAULTS))))
```
shop#r23 applies only when "a settings file holds an agent role and the agent model of the agent role does not conform to the delivery settings form". A key such as `[agents] planner = "opus"` is not an agent role, so r23 does not ask for this. The shop capability has no Implementation section that gives it either. No other inspection fails on settings keys outside the form, and no scenario or test covers this branch. Fix: drop the unknown-role branch from `problems`, keeping only the out-of-form model check that r23 asks for. If the shop wants this check, add a line for it instead.

### f2 Minor observation: agent_models.py is in no module of .shop/modules.toml
- item: -
- where: .shop/modules.toml:19
`scripts/agent_models.py` is new, and none of the `files` patterns match it. `[execution]` lists `batch_*.py`, `delivery_settings.py` and `shop_inspect.py`, but not this file. Decision 0151 says each module's files are declared there and read by `spec coupling`. The measurement module (`measure_batch.py`) now imports it, so that coupling is invisible to `spec coupling`. The agent role terms are in spec/modules/execution.md, so `scripts/agent_models.py` belongs under `[execution]`. Other scripts such as `shop_locate.py` are also in no module, so this is not a break today.

### f3 Minor observation: measure batch reads the agent models as they are when it is run, not as the batch ran
- item: -
- where: plugin/scripts/measure_batch.py:77
`knobs_of` takes `model.<role>` from the settings at measuring time, and its docstring says "the knobs as the batch ran with them". Epic-3's trials (i1225, i1226) will switch the model between batches. If a batch is measured after the next batch has changed `[agents]`, it is credited with the wrong model. Measure r17 says only "a settings file holds", and `batch_size` already reads current settings the same way, so this does not break a line. Reproduction: run a batch with `implementer = "opus"`, run `shop work settings set agents.implementer haiku`, then run `shop measure batch` on the first batch. Its knob `model.implementer` reads `haiku`.

### f4 Minor observation: an `[agents]` value that is not a table is ignored silently
- item: -
- where: plugin/scripts/agent_models.py:60
`table()` returns `{}` when `agents` is not a table, for example `agents = "haiku"` at the top level. In that case `work inspect` reports nothing and every role falls back to its default. `delivery_settings.problems` would still name the key `agents`, but `work inspect` does not call it. No client writes this today.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-290/review-1
kind: review
batch: batch-290
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/312
head: 02d0b1308155d757223ac3d9f3135155ff982238
range: 29addb8ec9d82f0ec355e12e44094f068629dcea..02d0b1308155d757223ac3d9f3135155ff982238
result: clean
---

# batch-290 review 1

## Verdict

The batch builds all five lines of i1260 (drafting#r138, applying#r73, checking#r197, r199 and r200). The scenarios cover each one, and every run in `## Runs` passed at Head, just as at the base. No test was removed or weakened, the `.feature` files pass `features generate --check`, the new Python files have code-map rows and the change is within the size limit. Nothing needs fixing before merge; four observations follow.

## Findings

### f1 Minor observation: an item whose graph pair names an undeclared operation is applied without being returned
- item: i1260
- where: plugin/scripts/spec_apply_check.py:86
`violating` blames a violation on an item only when one of the violation's arguments is one of the item's own requirement ids (`node in mine`). The arguments of `v_graph_undeclared` are a group id (`<cap>#g<n>`) and an operation. Those of `v_graph_twice` and `v_graph_no_operation` are a declaration and an operation. None of them is a requirement id, so `work batch start` lays an item whose `graph:` pair names an operation with no graph declaration and does not return it. The error shows only later, as a failing `spec check` on the batch. No line asks for this, so it is hardening. A later item could map a `joins` group back to the item that holds it.

### f2 Minor observation: `drafting.join graph` declares no refusal, but the command refuses
- item: i1260
- where: spec/modules/tracking.md:263
The model declares `operation join graph(requirement group, operation, item)  outcomes: done`. `backlog_graph.join` (plugin/scripts/backlog_graph.py:38-40) still refuses a group that neither the capability nor the item holds, naming it, as `--serves` does. The refusal guards the input and should stay. Still, the model's outcomes don't say it, and no line covers it. Declaring the reason (for example `refused: requirement group not in the capability`) in a later item would bring the model in line with the command.

### f3 Minor observation: the graph lay borrows `--serves`' private helpers and its refusal text
- item: i1260
- where: plugin/scripts/backlog_graph.py:74
`lay` calls `backlog_serves._heading`, and `join` calls `backlog_serves._groups`. Both are private helpers of another module. When the group's heading is missing, the graph lay refuses with `there is no requirement group gN to serve a job in the capability`, which is wrong for a graph pair. I checked `_heading` (plugin/scripts/backlog_serves.py:155-159). It is reached only when an item's pair names a group the capability no longer holds. A fix would make the helpers public with a neutral message.

### f4 Minor observation: code-map rows of the changed files do not mention the graph line
- item: i1260
- where: docs/reference/code-map.md:200
The rows for `backlog_section_render.py` (200), `backlog_renumber.py` (202), `backlog_section.py` (199) and `model_spec.py` (125) still describe only the `serves:` line and pairs. Those files now also render, renumber, read and turn into `joins` facts the item's `graph:` pairs. CLAUDE.md requires a row only for a new concern, and both new files got rows (`backlog_graph.py`, `model_graphs.py`). Updating these four rows would keep the map accurate.

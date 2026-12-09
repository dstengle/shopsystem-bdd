---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-302/review-1
kind: review
batch: batch-302
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/324
head: 643c19689a4621c91266e404ae61c231609c1fec
range: d901c6a15b0b56f193dd1166e65ee2447137f091..643c19689a4621c91266e404ae61c231609c1fec
result: fix-now
---

# batch-302 review 1

## Verdict

The batch builds graphs r57 (i1290), r58 and r59 (i1291). One finding must be fixed now: `tools check` fails at Head but passed at the base.

## Findings

### f1 Minor fix now: tools check fails at Head on a vulture finding in a test file the batch touched
- item: i1290
- where: tests/scripts/test_spec_program_runtime.py:176
`python3 plugin/scripts/tools check --base d901c6a15...` reports `outcome: failed` at Head and `passed` at the base. The output shows why:
```
== vulture ==
tests/scripts/test_spec_program_runtime.py:176: unused variable 'timeout' (100% confidence)
```
The line is older than the batch: it is `def communicate(self, timeout=None)` in the stand-in `Process` of `test_a_plugin_agent_runs_with_the_permissions_its_node_grants`. It shows up now because commit 453f4f3bc (i1290) changed this file, so the check, run against the base, reads the file again. The batch must leave the check passing. Fix, on i1290's branch: make the stand-in take the argument without leaving a variable vulture calls unused. For example, write `def communicate(self, **_):`, or keep the keyword and `del timeout` in the body, since `run_agent` calls `communicate(timeout=...)`.

### f2 Minor observation: the runtime's docstring says the fan-out refusals keep the earlier node runs, but they do not
- item: i1291
- where: plugin/scripts/spec_program_runtime.py:283
The module docstring says a node refusal keeps the node runs, outcome and cost of each, "as does a fan-out whose trigger referent the request does not name (r58) or that holds no read object (r59)". In `router`, `raise Refusal(UNASKED, ...)` and `raise Refusal(EMPTY, ...)` do not pass `state`, so `spent` is `{}` and those refusals print no `runs`, `trace` or `cost`. r58 and r59 do not ask for them, so the code meets its lines. Either the docstring should say that only r57 keeps them, or both raises should pass `state`. The docstring of `spec_program_source` says the same thing about all refusals.

### f3 Minor observation: the refusal prints a trace and a total cost that r57 does not ask for
- item: i1290
- where: plugin/scripts/spec_program_runtime.py:313
r57 asks for every node run with its outcome and cost. `Refusal.spent` and `refuse` also print the state's `trace` and its total `cost`, and the CHANGELOG entry announces them. Both come from the state a finished run already prints, so this is low risk. If they are meant to stay as an output, a line or the Implementation section should say so.

### f4 Minor observation: the r58 refusal names the trigger referent by its kind
- item: i1291
- where: plugin/scripts/spec_program_runtime_fans.py:425
`unasked` returns `n["kind"]` (e.g. `notebook`), not the referent. This fits the refusal of r44 for a shared referent, and the scenario binds the referent to its kind. If one line ever has two trigger referents of the same kind, the refusal cannot tell them apart.

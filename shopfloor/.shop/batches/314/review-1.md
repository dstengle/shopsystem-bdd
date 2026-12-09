---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-314/review-1
kind: review
batch: batch-314
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/336
head: d87b4a4073e8d5eb898243c96b16510abbc4b837
range: 04526693c34e779fe25de3e99382a5e55629b5a9..d87b4a4073e8d5eb898243c96b16510abbc4b837
result: clean
---

# batch-314 review 1

## Verdict

The batch builds all five items. i1334 and i1337 meet their chore lines, graph-runner r13 is built in the router, and batches r291–r294 are built. All runs passed, both at `Head:` and at the base, and the change is within the size limit. There is nothing to fix now. Two observations follow: three code-map rows are now stale, and the r13 refusal covers more than its line names.

## Findings

### f1 Minor observation: the code map's rows for the three changed spec_program files describe them as before the batch
- item: i1334
- where: docs/reference/code-map.md:269
The row for `scripts/spec_program_runtime_reads.py` still says that each read binding's command is "given the id of each thing the run's request names (`referents`)" under "the LangGraph adapter's r8-r10". The batch retires r8, makes `referents` take a binding and give only the kinds its operation's parameters name (r11, r12), and adds `unread` and `REFUSED` (r13). Two other rows are stale in the same way:
- The row for `scripts/spec_program.py` (line 264) names neither `unreturned` (adapter decision 0007, i1337) nor `taking`.
- The row for `scripts/spec_program_runtime.py` (line 266) does not name the new `UNHELD` refusal (graph-runner r13, i1338).

CLAUDE.md makes the code map binding when placing or reviewing a Python file, so a reviewer reading these rows gets a wrong picture. Fix: bring the three rows up to date, as the batch already did for `batch_refusals.py` and the graph_runner test helpers.

### f2 Minor observation: the router refuses when several transitions take the outcome and none holds, a case r13 does not name
- item: i1338
- where: plugin/scripts/spec_program_runtime.py:925
`unheld` becomes true for any transition that is taken because it holds an outcome and whose condition does not hold. If `out` ends up empty, the run is refused with `UNHELD`.

graph-runner r13 names only the case where exactly one transition leaving the node holds the outcome (`count exactly 1` in its logical form). Take two transitions that leave a node on the same outcome, each with a precondition that fails: before this batch the run went to END, and now it is refused. No line asks for either behaviour. Nothing produces this today. Reproduction: route a node with two `"outcome": "done"` transitions whose conditions both fail. The router raises `Refusal(UNHELD, ...)`, whereas r13 alone would leave this case undecided.

Two related changes are justified by r13 and are not weakenings:
- `test_a_router_goes_to_the_end_when_no_condition_holds` and `test_a_shared_referent_is_the_object_the_run_s_request_names` now use `"outcome": None`, because their old setup is exactly the case r13 now refuses.
- The `refusal(step, w)` check in `graph_runner_handlers.py` was narrowed. I checked that it still applies to graph-runner.feature:128 ("runs the graph g1 without a shared referent").

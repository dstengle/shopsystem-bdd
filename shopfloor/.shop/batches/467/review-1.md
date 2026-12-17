---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-467/review-1
kind: review
batch: batch-467
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/505
head: 5c5ae0c07470cc4aa4e37bf82a9a81b75c4ebbec
range: 65fc15dd517dd7fefd9457254ab17691bca04b51..5c5ae0c07470cc4aa4e37bf82a9a81b75c4ebbec
result: fix-now
---

# batch-467 review 1

## Verdict

The specification side and the run loop in context_run build r28 to r39, and the scenario handlers check each line. The default integration adapter is wrong, though. It judges `shop features test` by its exit code. Under decision 0156 that command exits 0 when scenarios fail. So in production an integration is never refused, and r31/r35 never actually check anything, while r36 to r39 can never happen. That is one finding to fix, plus observations.

## Findings

### f1 Critical fix now: integration reads `shop features test`'s exit, which is 0 when scenarios fail, so no integration is ever refused
- item: i1693
- where: plugin/scripts/context_integration.py:48
`_passes` decides whether an item's scenarios pass from the exit code alone:

```
return done.returncode == 0
```

The command it runs is `shop features test` (features_test.py), and that command keeps decision 0156. In features_test.py:44 it returns `1 if said == "broken" else 0`. So a run with failing scenarios (pytest exit 1) still exits 0, with `outcome: failed` in its output. A run that collects no test (pytest exit 5) does the same.

As a result, `integrate` always returns the transaction. In production the context run then delivers every transaction that needs upstreams without checking anything against them. r36 (report a defect in the item the integration names), r37 (remedy it), r38 (open a batch) and r39 never fire. The checks in `## Runs` do not catch this:
- The scenario handlers stand in for `integrate`.
- test_context_integration's `scenario_runs` fakes `returncode=1` for a failure, which the real command never gives.

Fix:
- Read the run's outcome as the CLI says it, `failed` or `broken` meaning not passed. outcome_read.py already reads an outcome off a `shop` command's output.
- Treat a `broken` run as an integration that could not run, not as a pass.
- Make the test's stand-in print `outcome: failed` and exit 0, as the real command does.

### f2 Minor observation: an item whose line selects no scenario is reported defective, and the integrate–remedy loop has no end
- item: i1693
- where: plugin/scripts/context_integration.py:37
`_scenarios` runs `-m r<n> or ...` against the capability's scenario test for each requirement id the item's `## Requirements` lists. If one of those ids is retired later, its scenario is gone and pytest collects nothing. features_test maps that to `failed`. Once the finding above is fixed, that item fails integration every time.

A remedy item writes a new item serving the same transaction but leaves the delivered one as it is. The next round of `while states:` in context_run.py:195 integrates the same old item again, fails again, reports a defect and remedies again. Nothing stops this loop. It ends only if a remedy is refused.

What I read: features_test.py:19 (`5: "failed"`), and context_integration.integrate, which re-integrates every item whose `serves:` is the transaction. The fix could skip ids that the capability no longer holds live, or count "no test collected" separately. Round caps belong to the execution context (decision 0186), so this does not hold the merge.

### f3 Minor observation: the change is over the size limit
- item: i1693
- where: -
`## Size` gives 21 files, +972 -248, which is 1220 changed lines against a limit of 1000. Most of it is i1693's:
- the regenerated grammar corpus and features for context-runs;
- the new context_integration.py and its test;
- the Thens split out into context_runs_handlers_then.py.

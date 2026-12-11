---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-360/review-2
kind: review
batch: batch-360
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/381
head: b6063dc9a0c421374ee1e22fce4021e970f8120f
range: 5eca3142ceb1d6422ff0f45dc6b726714b2d2337..b6063dc9a0c421374ee1e22fce4021e970f8120f
result: clean
---

# batch-360 review 2

## Verdict

The fix makes every prompt name each read-only tool its node grants, the reviewer's prompt included, so f1 is fixed. The fix's own change has no fault that needs fixing now; one observation follows.

## Findings

### f5 Minor observation: the g27 scenario now binds Read in place of a shell lookup instead of adding a Read case
- item: i1458
- where: tests/scenarios/graph_runner_programs.py:26
f1 asked for a scenario case that grants Read. The fix did not add one. It changed the scenario's one read-only grant from `Bash(sed -n:*)` to `Read`, so the g27 scenario no longer covers any shell lookup. The risk was that a shell lookup's naming would go unchecked. I checked: `test_every_implementer_prompt_names_its_granted_lookups_to_combine_in_one_call` in `tests/scripts/test_langgraph_cost.py` still asserts that grep, sed -n and head are named and joined by `&&`. Both paths are therefore tested, but in different places. A second scenario example with a shell lookup would cover both through r27's scenario.

## Earlier findings
- f1: fixed

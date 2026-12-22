---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-559/review-1
kind: review
batch: batch-559
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/613
head: 0a7f2364d4733be40ed80ed510bd7673aef5115c
range: a11d043081d26a3ecedaeb412c8a84559fa59c2e..0a7f2364d4733be40ed80ed510bd7673aef5115c
result: clean
---

# batch-559 review 1

## Verdict

The batch builds its one requirement line, items#r253, and both chores; nothing holds the merge. Two minor observations.

## Findings

### f1 Minor observation: the skill says the briefs give no list of the other decisions, and they list those for any code
- item: i1881
- where: plugin/skills/deciding-a-screen/SKILL.md:61
Step 7 now says the batch brief and the review brief give the whole text of the decisions an item is linked to, "and no list of the others". Risk checked: whether that is true of the briefs. `plugin/scripts/batch_decisions.py` (`any_code`) lists the path and summary of each judgement decision in force whose audience is `any code`, and `plugin/docs/how-it-works.md` says the same. The conclusion the skill draws still holds: step 6's command gives no `--audience`, so a screen's decision is not in that list and reaches the agents only by the link. Fix: say that the briefs list, of the others, only those marked for any code.

### f2 Minor observation: no test readies an item that really retires a bound operation
- item: i1898
- where: tests/scripts/test_readiness_unbound.py:38
The new tests give `readiness_named.reasons` violation tuples written by hand, and the scenario of r253 covers only the refusal of `v_aggregate_undeclared`. No test lays an item that retires an operation over a `spec/adapters/graph.toml` that binds it, which is the case that blocked i1872. Risk checked: whether the tuples have the shape the solver gives. In `plugin/scripts/model.lp`, `v_graph_binding_no_operation(B, O)` and `v_graph_binding_unrequested(B)` share the binding `B` as their first argument, and `model_graphs.binding_facts` names `B` by the contract's path, line and operation, so `_left` pairs them rightly. By reading, the code is right; a change to either rule's arguments would not be caught by these tests. Hardening: one test that runs the bar on a small context with a bound operation, an item that retires it, and no reason given.

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-412/review-1
kind: review
batch: batch-412
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/432
head: fbb4bffd986d2e5a1c39926fd5f8d127e5a0b49d
range: c9ba1d2537a64dba6ee69fde9419c73cc7a6ded4..fbb4bffd986d2e5a1c39926fd5f8d127e5a0b49d
result: clean
---

# batch-412 review 1

## Verdict

The batch builds both lines of i1607. `v_s1` now passes a scenario tagged with a derived requirement's name in the feature of the capability that owns its operation, and still fails one tagged with a name no derived requirement has. No test is removed or weakened, the code map rows are updated, and the size is within the limit. Nothing needs fixing before the merge; there are three minor observations.

## Findings

### f1 Minor observation: no run shows `shop spec check` passing on this repository
- item: i1607
- where: -
The item's notes say the task ends with `shop spec check` passing on this repository with 0 violations. The brief's `## Runs` holds the size, lint, features, bindings and decisions checks, but not `spec check`, so that end state is not shown here.

What I read supports it for `v_s1`. `spec/modules/specification.md` declares the aggregate `product` with four use cases of the service `product`. `spec/capabilities/product.md` specifies `service product`, and the derived scenarios are all in `features/product.feature`, tagged with their names. `derived_names` reads them through the same `spec_derive_scenarios.of` that `features generate` uses, and `features generate --check` passed. I could not confirm that the other rules give 0 violations. Run `python3 plugin/scripts/shop spec check` at the head before the release.

### f2 Minor observation: the vocabulary still says a scenario comes only from a requirement group
- item: i1607
- where: -
In `spec/vocabulary/specification.md`, line 273 defines a feature as "one scenario for each requirement group", and line 274 defines a scenario as "generated from one requirement group". The new lines r216 and r217 speak of a scenario that a derived requirement has, and the domain model declares that relation, so the two definitions no longer cover what the lines say. The mismatch dates from i1600, and this change does not touch the file. Fix: name the derived requirement in both entries.

### f3 Minor observation: the rule's own pass example does not cover the new clause
- item: i1607
- where: plugin/scripts/model.lp:292
The rule gained `not derives(_, S)`, but the `% pass v_s1:` example above it still shows only a scenario with a `generates` fact. The new clause is exercised by the scenario of g216 and by `test_a_feature_without_a_derived_requirement_s_scenario_is_stale`, so behaviour is tested; only the example beside the rule is incomplete. A pass example with `derives("d","s")` would document it.

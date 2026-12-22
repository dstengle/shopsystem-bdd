---
id: review/missingmass.io/shopsystem/messaging/batch-24/review-3
kind: review
batch: batch-24
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/518
head: 24e9178223e9a8ec83613074d18d44c1c0b84850
range: d8f5259a30a5df2eee80659cb6dfa2e840e62199..24e9178223e9a8ec83613074d18d44c1c0b84850
result: clean
---

# batch-24 review 3

## Verdict

The fix of f3 is right: the message and the handoff are each joined to their option, the graph run gets no standard input, and tests hold both. Nothing in the fix needs fixing. `shop features generate --check` fails at the head, and what I read puts the cause in the plugin on `main`, not in this change; it is recorded as an observation.

## Findings

### f4 Minor observation: the features check fails because the plugin on main no longer writes group tags
- item: -
- where: -
`shop features generate --check` is `failed` at the head and `passed` at the base, naming all eight features. The fix changes only `messaging/scripts/shop_agent.py` and `messaging/tests/test_shop_agent_port.py`, no feature.

The risk checked was a feature written by hand or left out of date by the batch. The check runs the main checkout's plugin on the batch's worktree, and the two have moved apart:

- In the main checkout, `shopfloor/plugin/scripts/features_generate.py` line 101 tags a scenario with its requirement ids alone. In the batch's tree the same function puts the group's id first.
- The batch's `messaging/features/shop-agent.feature` has `@g1 @r1` and its capability file has `### [g1]`. On `main` the feature has `@r1` and the capability file has `### [r1]`.
- The same check passed at the head in review 1. The base outcome `passed` matches the one saved in review 1's `base-runs.json`, so it was probably not run again with today's plugin.

I read this from the files and compared only the shop-agent feature; I ran nothing. Before the merge, bring `main` into the batch branch, take its capability files' new form, run `shop features generate` and see the check pass.

## Earlier findings
- f3: fixed

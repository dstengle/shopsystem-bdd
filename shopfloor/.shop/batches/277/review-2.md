---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-277/review-2
kind: review
batch: batch-277
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/299
head: 3a18eea22054b229af7c5666cbee6b1d50545251
range: 7dd06e5e9ed89855898dbdaf61ef42f098f74b31..3a18eea22054b229af7c5666cbee6b1d50545251
result: clean
---

# batch-277 review 2

## Verdict

Commit 431ccf08b fixes f1 and nothing in the fix needs more work. `agent_models.problems` now returns only agent roles whose model is out of form. `shop_inspect.agents`, its docstrings and the code-map row now describe that behaviour. A new test checks both cases: a non-role key such as `planner` is not named, and a role with an out-of-form model, `implementer = "gpt"`, is named. All checks in `## Runs` pass at `Head:`, as they did at the base. The change is 4 files, +18 -14, well under the size limit.

## Findings

None.

## Earlier findings
- f1: fixed

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-282/review-1
kind: review
batch: batch-282
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/304
head: e9362f91e3e9a1d85a4a6c8ebf9dc626b8954f6f
range: 04cdebd09a8bbc8e57861fce5cf7bd2638641b89..e9362f91e3e9a1d85a4a6c8ebf9dc626b8954f6f
result: clean
---

# batch-282 review 1

## Verdict

The batch builds i1240's chore. The three named files and the CHANGELOG now say that `work batch done` runs only the tests a change reaches and that `work batch review` runs the whole suite. They tell implementers, fixers and judges to run their own scenarios and reached tests, never the whole suite. The chore check's greps hold. Every run passed at Head and at the base. Nothing needs fixing now. One stale copy of the old claim is left in a file the chore could not touch.

## Findings

### f1 Important observation: the batch brief still tells every implementer that done runs the whole suite
- item: i1240
- where: plugin/scripts/batch_driver.py:48
`batch_driver.RULES` is the rule list written into every batch brief, and it still ends with this line:
```
"guess. `shop work batch done` runs the whole suite in the worktree and refuses with its last lines."),
```
`implementerBrief` in `plugin/workflows/batch.js:53` tells each implementer to read that batch brief and build "as its step 4 and your agent definition say". So an implementer still reads the old claim beside the new rule, and the item's notes give that claim as the cause of agents running the suite themselves.

The chore's files did not include `batch_driver.py`, and `done` refuses a chore commit that touches another path, so this batch could not fix it. It belongs in a follow-up item (`shop work idea`) that rewords this rule the way `agents/batch-implementer.md` now reads. I checked whether any other text in `plugin/` still claims `done` runs the whole suite. These do:
- `plugin/docs/internals-tour.md:345`, "the whole suite passes in the worktree"
- `plugin/docs/tutorial.md:701`, "once the whole suite passes in the worktree"

They should go in the same follow-up.

### f2 Minor drop: the implementer definition's list of reached tests is shorter than batch_reach's rule
- item: i1240
- where: plugin/agents/batch-implementer.md:51
The parenthetical "(the scenarios of your item's capabilities and of the features you touch, and the script tests that name a module you touch)" leaves out three things `batch_reach.py` does:
- it matches a test by the stem's first part (`batch_tasks.py` reaches `test_batch_*.py`);
- it reaches `test_bound.py` on any change to features or scenarios;
- it runs every test when a `conftest.py` or `pytest.ini` changes.

`SKILL.md` step 4 does name the `conftest.py`/`pytest.ini` case. The shorter list does not change what an agent should do, so this is polish.

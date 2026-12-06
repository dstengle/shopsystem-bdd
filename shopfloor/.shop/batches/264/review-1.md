---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-264/review-1
kind: review
batch: batch-264
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/286
head: 4ef79ac0e505ad82736da0e5672998f5342076c4
range: 92294fea1e2dcb76e37842adbd6a9c1bdbbb31fb..4ef79ac0e505ad82736da0e5672998f5342076c4
result: fix-now
---

# batch-264 review 1

## Verdict

The batch builds b1166's chore: the `shop-ci` wrapper, its tests, the CI recipe gated on its exit, the changelog line and the code-map rows. One finding to fix: a commit outside the chore's files loosens a test's CPU budget.

## Findings

### f1 Important fix now: features generate --check's CPU budget loosened from 5 s to 5.5 s
- item: b1166
- where: tests/scripts/test_features_generate.py:163
Commit 0ec2a2ce5 raises the budget in `test_check_on_the_live_repo_is_fast_and_clean` from 5 s to 5.5 s, in `cpu_budget.holds(...)`, in `cpu_budget.limit(...)` and in the message. A loosened assertion is a weakened test.

The commit also breaks two rules of the item:
- **Files outside the chore.** b1166's chore says a commit of the task touches no path but `plugin/scripts/shop-ci`, `tests/scripts/test_shop_ci.py`, `plugin/docs/recipes.md`, `plugin/CHANGELOG.md` and `docs/reference/code-map.md`. This commit touches `tests/scripts/test_features_generate.py`.
- **A false docstring.** The new docstring says the margin went "until the live spec's growth by batch-264 left no margin". But this batch adds no spec: its requirement-lines commit 31f2b2064 changes nothing outside `.shop/`, and `change.diff` touches no `spec/` file.

The budget itself is what b1184 (filed on main as d64411fcb) is for. Fix: revert 0ec2a2ce5 on b1166's branch, and leave the budget to b1184 or a decision of the person's.

### f2 Minor observation: shop-ci exits 0 when shop says passed and then crashes
- item: -
- where: plugin/scripts/shop-ci:140
`main` waits for the child but never reads `child.returncode`. The exit comes only from the outcome word.

The risk: decision 0156 says a non-zero exit from shop means a crash. The suite's own runner, `tests/shop_run.py:63-64` (`of`), reads "done, returned or passed with a non-zero exit" as `broken`. Decision 0181 maps broken to 2. shop-ci instead maps that run to 0, so a CI step would pass a crashed run.

Reproduction: a stand-in shop (as in `stand_in`) that writes `outcome: passed\n` to stderr and calls `sys.exit(1)` makes shop-ci exit 0. No test covers it.

Hardening: when the word maps to 0 and `child.returncode != 0`, return 2. Add a case to `test_shop_ci.py`.

### f3 Minor observation: shop-ci reads fewer outcome lines than the suite's runner does
- item: -
- where: plugin/scripts/shop-ci:15
The pattern is `^outcome: (\w+)\r?$`, so a line with trailing blanks is not read and the exit is 2. `tests/shop_run.py:25` accepts `[ \t]*` after the word. This is no fault today, since `adapter_cli_respond.say` writes no trailing blank, but the two readers of the same line differ.

### f4 Minor drop: an over-long line in the recipe's prose
- item: -
- where: plugin/docs/recipes.md:74
The rewrapped paragraph leaves one line far past the width of the lines around it.

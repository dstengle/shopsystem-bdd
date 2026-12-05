---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-231/review-1
kind: review
batch: batch-231
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/253
head: 5ba21700feb95535b7db10dc7350d646ae2ef9a1
range: 91927076ccce3b7600477c102152a1915b8b5fe0..5ba21700feb95535b7db10dc7350d646ae2ef9a1
result: fix-now
---

# batch-231 review 1

## Verdict

The batch builds all five items: b394 (r229, r230), b507 (r231), and the chores b258, b521 and b1109. One finding must be fixed before merge. `tools check` failed at Head and passed at the base, because a ruff violation was added in b507's scenario handler. There is one observation about the new publishing check.

## Findings

### f1 Important fix now: ruff SIM114 in batches_handlers4.py fails `tools check` (base: passed)
- item: b507
- where: tests/scenarios/batches_handlers4.py:98
The run of `python3 plugin/scripts/tools check --base 91927076c` failed at Head and passed at the base. Its output:
```
== ruff ==
tests/scenarios/batches_handlers4.py:98:5: SIM114 [*] Combine `if` branches using logical `or` operator
Found 1 error.
```
Commit 1a7289e6c added a new branch, `elif step.template == "GivenDoesNot": return False`. The branch just before it, `elif name not in step.context.get("scenario_of", {}): return False`, has the same body, so ruff asks for the two to be merged. The batch breaks a check that held at its base. Fix: make it one branch, `elif name not in step.context.get("scenario_of", {}) or step.template == "GivenDoesNot":`, and keep both comments. Then run `tools check` again.

### f2 Minor observation: the shared-store check reads only a git remote, even when `[batch] push` names another push command
- item: b394
- where: plugin/scripts/batch_publishing.py:14
`check` refuses to open a batch when the base branch's remote (`shop_files.remote`: the branch's upstream remote, else `origin`) is not listed by `git remote`. But `.shop/delivery.toml` can set `[batch] push` (batch_driver.py:57) to a push command of the context's own. Such a context may share its batches without a git remote of that name, and from now on it cannot open a batch. No line names `[batch] push`, and no test case covers a context with no remote and a custom push. So this is hardening, not a wrong answer against r229. To reproduce: set `[batch] push` to a command, remove `origin`, and run `shop work batch start`. It is refused with `no shared store`.

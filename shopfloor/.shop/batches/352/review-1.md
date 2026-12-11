---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-352/review-1
kind: review
batch: batch-352
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/373
head: 4aa137247c5feb92d0315e4054a5a7f4f5103334
range: ce950e9762e0fa232000c17f449d250ddfb939bb..4aa137247c5feb92d0315e4054a5a7f4f5103334
result: clean
---

# batch-352 review 1

## Verdict

The batch builds all four requirement lines across i1434, i1435 and i1436, and every run passes at `Head:` as it did at the base. The change is 28 files, +719 −54, under the 1000-line limit. The relocated retirement names are identical to the deleted ones. The one rewritten test still asserts what it did before. Each new Python file has its code-map row. There is nothing to fix; one cosmetic observation.

What was checked:

- **reviews#r34:** `discard(tree)` runs after `tree_for` and before the rebuild (`batch_review.py:197`). It uses `reset --hard HEAD` and `clean -fd`, leaving out `.shop/scratch/` and ignored files. So anything left uncommitted, staged or untracked is out of the proposed change. A workspace kept for a look-at keeps its merged state, because those merges are commits. The scenario checks the pushed branch holds neither a staged edit nor an untracked file.
- **batches#r385:** `regathered` only settles one kind of conflict: an entry in the changelog entries' folder that the batch branch deleted (no stage 2) and the task branch changed (stage 3). It puts the task's text into the changelog in place of the gathered text, removes the entry, and leaves every other conflict to the existing refusal.
- **batches#r387:** `refuse_retired` runs in `checked` against the task's own worktree. Its refusal names the retired command (`retired command:`), the entry (`changelog entry:`) and the reason.
- **batches#r386:** the reason is added to `REPAIRED`, and `changelog entry:` to `NAMED`, so the repair is given the entry as its file.
- **`test_retirement.py`:** the deleted `DELETED_*` tuples are moved, name for name, to `plugin_retired.py`, and the regex is unchanged.
- **`test_batch_review.py::test_no_conflict_refusal_for_a_review_s_merge_git_refuses_with_no_path_in_conflict`:** the untracked file in the way is now written by a post-commit hook, because the new discard would clean a file placed before the submit. The assertion is the same, so the test is not weakened.

## Findings

### f1 Minor observation: plugin_retired's docstring names a function that does not exist
- item: i1436
- where: plugin/scripts/plugin_retired.py:3
The module docstring says `work batch done` reads the entry through "batch_changelog's `retired`". The function is `refuse_retired` (`plugin/scripts/batch_changelog.py:40`), and the code map row names it correctly. Nothing behaves differently; the fix is to name `refuse_retired` in the docstring.

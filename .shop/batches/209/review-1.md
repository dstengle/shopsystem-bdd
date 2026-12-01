---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-209/review-1
kind: review
batch: batch-209
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/230
head: be83c46eed4c63a92d2f553f6fbd46ef8e285bd2
range: 50b99fd4564da5a74c7b27573fe70e088b34c700..be83c46eed4c63a92d2f553f6fbd46ef8e285bd2
result: fix-now
---

# batch-209 review 1

## Verdict

The batch builds r64 and r13 and the three chores, and the runs are clean. There is one finding to fix: `migrate upgrade` is now also refused for any batch file that does not read, which no line asks for and which can hide the open batch r64 says to name.

## Findings

### f1 Important fix now: an unreadable batch file, even a closed one, refuses the upgrade and can hide the open batch
- item: b997
- where: scripts/upgrades/migrate_upgrade.py:196
r64 refuses the upgrade only while a batch's status is `building`, `in-review` or `awaiting-merge`. The code also returns `str(refused)` for any `Refused` that `batch_plan.open_batch` raises, and so refuses the upgrade for that too. No line, no outcome of `upgrade` in `spec/modules/upgrades.md` (`uncommitted change, open batch`) and nothing in b997's notes asks for this third refusal.

I read `batch_plan.open_batch`, `batches`, `names`, `load`, `parse` and `_tasks` to check the risk. `batches(root)` loads every plan, closed ones too, before any status is looked at. So these follow:

- A merged or abandoned batch from long ago with one malformed task row or a title that is not its name, or a plan that is not UTF-8, now blocks an upgrade that went through before. The message gives no way out.
- A `.shop/batches/x/plan.md` blocks it the same way ("the directory name is not a number"). b998 in this same batch declares that file a side file of no form.
- With a malformed closed batch-1 and an open batch-2, the refusal names `.shop/batches/1/plan.md` and not batch-2, against r64's "name the batch".

`test_a_batch_file_that_does_not_read_is_named_and_nothing_changes` pins this behaviour, and the code map row states it.

Fix: take the status alone from the frontmatter of each numbered `.shop/batches/<n>/plan.md`. Refuse naming `batch-<n>` when it is one of `batch_plan.OPEN`, and let a file that gives no such status be no bar. Replace that test with a malformed closed batch that does not stop the upgrade, and one beside an open batch where the open batch is named. Take "or a batch file does not read" out of the code map row and the docstring.

### f2 Minor observation: the reference of shop migrate upgrade does not say the refusal
- item: b997
- where: docs/reference/commands.md:1891
The entry `shop migrate upgrade` describes the steps and the case with no step pending. It does not say that a repository before 0.47.0 is refused while a batch is open, which `docs/upgrading.md` and the changelog say. One sentence would do.

### f3 Minor observation: a constant was put between a comment and what it describes
- item: b994
- where: tests/scripts/test_spec_modules.py:14
`SAID` was inserted under the comment "the upgrade steps that write or read the folder as it was before 0.47.0", which belongs to `BEFORE` just after it. The comment now reads as describing the refusal's text. Move `SAID` above the comment.

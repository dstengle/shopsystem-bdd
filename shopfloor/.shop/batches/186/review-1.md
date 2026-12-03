---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-186/review-1
kind: review
batch: batch-186
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/207
head: 0caf05f24a79d6a7995e43b343163c8af20ce29a
range: e5330bc57f4163d7943c5ec4025abc3a02b0924b..0caf05f24a79d6a7995e43b343163c8af20ce29a
result: fix-now
---

# batch-186 review 1

## Verdict

The batch builds b869's chore: the skill, the step list, the hook, its SessionStart entry, the tests, the module-map rows and the line in `docs/tutorial.md`, all inside the chore's file list. One finding must be fixed: the batch's own code makes the review check fail.

## Findings

### f1 Important fix now: ruff fails on the new imports in docs_tutorial.py
- item: b869
- where: tests/scripts/docs_tutorial.py:200
`python3 scripts/tools check --base e5330bc57` exits 1 at the head and exited 0 at the base. Its output names the batch's new code:

```
== ruff ==
tests/scripts/docs_tutorial.py:200:5: I001 [*] Import block is un-sorted or un-formatted
Found 1 error.
```

The failing import block is the one inside the new `environment` function, which `import os` then `from batch_testing import gh_env`. The review check is the gate the batch has to pass, so it cannot merge while this fails. Fix: format that import block as ruff wants it (`ruff check --fix tests/scripts/docs_tutorial.py`, or move the imports to the top of the module) on b869's branch, then run the check again.

### f2 Minor observation: `tutorial_hook check` without a state exits 0 silently, the same as a hook failure
- item: b869
- where: scripts/tutorial_hook:296
`check` sits inside the same catch-all `except BaseException: return 0` as `status`. So in a folder with no `.tutorial/state.json`, or with a broken one, `check` prints nothing and exits 0. `test_the_hook_exits_0_silently_on_a_broken_state` asserts exactly this. Under design-decision 0103 that is right for the SessionStart `status`. `check`, though, is run by the skill, not by a hook, and its exit code means "step done or not". The skill always runs `start` first, so no flow the skill follows reaches this today. Reproduction: in an empty folder, run `python3 scripts/tutorial_hook check`. It exits 0 with no output, while a failing step exits 1. A later change could keep the silent catch-all for `status` only and have `start` and `check` refuse with a message.

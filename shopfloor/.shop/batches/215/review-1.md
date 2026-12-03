---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-215/review-1
kind: review
batch: batch-215
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/236
head: 655488c2f0822f0f7046bca0779bc6c4e415fda4
range: 89a860555300231aad931d40e03766b7e75fcd94..655488c2f0822f0f7046bca0779bc6c4e415fda4
result: fix-now
---

# batch-215 review 1

## Verdict

The batch builds b1031, b1022 and b1029, but `tools check` fails at `Head:` and passed at the base, so there is one finding to fix. The cause is that b1029's new test adds the layout paths that b1022's new rule refuses. There is also one hardening observation on the layout rule.

## Findings

### f1 Important fix now: b1029's new test adds layout paths, so `tools check` fails at Head
- item: b1029
- where: tests/scripts/test_shop_contexts.py:90
`tools check --base 89a860555` exited `failed` at `Head:` and `passed` at the base. These lines of its output show why:

```
== layout ==
tests/scripts/test_shop_contexts.py:90: layout path spec
tests/scripts/test_shop_contexts.py:91: layout path spec
```

The test that b1029 adds, `test_a_relative_context_folder_is_read_from_the_current_directory`, builds `tmp_path / "c" / "spec"` on two lines. That writes the layout folder `spec` as a path segment in a Python file under `tests`. b1022 (code-analysis#r19) makes the check refuse exactly that, and decision 0168 covers tests too. So the batch as a whole fails its own lint. The batch's other added files show how to avoid it: `tests/scenarios/analysis_tools_handlers_layout.py` takes the folder from `plumbing.layout.DEFAULT`.

Fix, on b1029's branch, inside its chore files: in the new test, get the spec folder's name from `layout.DEFAULT["spec"]` (imported from `plumbing`), not the literal `"spec"`. Then `tools check` reports the layout section clean, and the chore check (`-k relative_context_folder`) still passes.

### f2 Minor observation: with a two-dot `--base A..B`, the layout rule reads the working tree and not B
- item: b1022
- where: scripts/tools_layout.py:257
`source` reads the commit `HEAD` only when `since` contains `...`. Every other `since` reads the file in the working tree. With `--base A..B`, `git diff -U0 A..B` numbers its added lines in B's text. The rule then matches those numbers against the working tree's file, so a layout path can be reported on the wrong line, or missed, when B is not the checked-out working tree. No client passes a two-dot range today: `work` passes a sha, and the default is `<base>...HEAD`, so both run consistently. Hardening: read `git show <right side>:<path>` for any range, and the file only when `since` names a single commit.

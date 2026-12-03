---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-223/review-2
kind: review
batch: batch-223
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/244
head: 14971a56314a0294780ec849c82172ade925719f
range: 6395aad8d7537bf45613ac90193ab7bfb8cab743..14971a56314a0294780ec849c82172ade925719f
result: clean
---

# batch-223 review 2

## Verdict

The fix for f1 is right. The four code files and the scenario step now get the top level from `layout.top_level` and their folders from `layout.located(...)`. `tools check` passes its `== layout ==` section, and every check in `## Runs` passes at `Head:`. Commits 6c7aaf390 and 20dd3d665 rebuild the specification and lay b1061 again. Together they put `spec/adapters/cli.toml` back as it was, so the range's net change is only commit 1aeaefaa7. This review raises no new findings.

What was checked:
- `layout.top_level` (scripts/plumbing/layout.py:234) runs `git rev-parse --show-toplevel` itself, so in a git repository each replaced call gives the same path as before.
- `batch_merge.py:23`, `spec_apply.py:30` and `batch_git.py:12` already import `layout`.
- The assertion in `then_holds` changed from comparing strings to comparing `Path`s of the same git output, so it is no weaker.
- `layout.located(top / folder).index` is `<spec>/index.md` (layout.py:37), which matches the old hard-coded `spec/index.md` path under the default layout.

## Findings

None.

## Earlier findings
- f1: fixed

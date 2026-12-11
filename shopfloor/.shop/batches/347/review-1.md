---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-347/review-1
kind: review
batch: batch-347
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/368
head: bc28308aeac132775ee102a46e85c79de95e516a
range: b763d8dea74e312721439723c1b8f80fc2a7f40c..bc28308aeac132775ee102a46e85c79de95e516a
result: clean
---

# batch-347 review 1

## Verdict

The batch builds both items. i1427's r378 and r379 are built by `touching_feature`. That check now reads only the task's own commits on its first-parent line, and judges each merge by its combined diff (`--cc`), which is its resolution. The g378 scenario merges another branch's feature change and expects `done`. The g379 scenario keeps the own-commit refusal, and r277 is retired properly. i1429's r27 is built by `kept` and `tools_layout._added`, which add the untracked Python files when `--base` is a revision. The r27 scenario tells the change apart from the base: before the change, ruff got no paths and printed "nothing to check". All checks in `## Runs` pass at both Head and base. The size is within the limit, and the code map rows are updated. No finding needs fixing now; two observations follow.

## Findings

### f1 Minor observation: a task's own feature edit merged in from a side branch escapes the refusal
- item: i1427
- where: plugin/scripts/batch_commits.py:296
`touching_feature` reads only the first-parent line, and judges a merge by its combined diff. So suppose a task commits a hand edit of `features/` on a side branch off its own branch, citing its item, and then merges that branch with `--no-ff` and no conflict. The merge's combined diff does not list the feature file, because the file equals the side parent. The edit is never on the first-parent line, so `work batch done` finishes the task. The feature change is lost at submit's rebuild, which is what r379 guards against. No client works this way today; `uncited(own=True)` has the same blind spot for r346. Possible hardening: treat a merged commit that cites the task's own item as the task's own.

### f2 Minor observation: an untracked Python file that is not UTF-8 crashes `tools check --base`
- item: i1429
- where: plugin/scripts/tools_layout.py:63
`_added` reads each untracked file with `read_text(encoding="utf-8")` and no `errors=` argument. The tracked-file path through `git diff` uses `errors="replace"`. An untracked `.py` with bytes that are not UTF-8 raises `UnicodeDecodeError`, so the command crashes (exit 1) instead of returning ruff's finding. `source()` at line 81 has the same problem. Reproduction: write `b"\xff\n"` to `src/x.py` without committing it, then run `shop tools check --base main`. Fix: read with `errors="replace"`.

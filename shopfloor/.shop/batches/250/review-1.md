---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-250/review-1
kind: review
batch: batch-250
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/272
head: e52e7d60aaffb9a5b9e27e9f58b4d4d2f2cbb1d5
range: b2418672714269215e79c5c932bb76938bb7a17a..e52e7d60aaffb9a5b9e27e9f58b4d4d2f2cbb1d5
result: clean
---

# batch-250 review 1

## Verdict

The batch builds all five items. b248, b283 and b1111 meet their chore checks, b293 builds code-analysis#r23 and b1165 builds drafting#r130, each with its scenario. Every run passed at `Head:` as at the base, and the change is under the size limit. There is nothing to fix now; one observation is recorded.

## Findings

### f1 Minor observation: the code map's row for tools_check.py does not name the new refusal
- item: b293
- where: docs/reference/code-map.md:16
`plugin/scripts/tools_check.py:73-76` now refuses `check` when it is given no file and no `--base` and no Python file differs from the base branch. The refusal names the base branch. The module docstring and `docs/reference/commands.md` say so. The code map's row for `scripts/tools_check.py` still lists only the refusal for a missing tool, and CLAUDE.md makes the code map binding on a file's concern. Fix: add the refusal to that row, for example ", refused naming the base branch when no Python file differs from it (b293)".

Things I checked and found no fault in:
- **Removed requirement lines:** taking out the b460 comment in `backlog_chore.py` contradicts no requirement line. Only r19, r20, r21 and r130 in `drafting.md` speak of a chore.
- **The "does not differ" Given:** it now adds another changed file (`others` in place of `same`). That keeps r16's scenario from hitting the new r23 refusal. It still asserts the same outcome, so no test is weakened.
- **The scenario-end check:** `request.getfixturevalue("context")` in `vocab.py`'s after-scenario hook resolves, because both `conftest.py:33` and `vocab.py:214` define a `context` fixture.
- **`context["one_of"]`:** only `analysis_tools_handlers_thens.py` uses it. feature-file-tools keeps its own `one_of` inside `ff`, so the two `waiting` checks cannot read each other's names.

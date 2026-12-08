---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-288/review-2
kind: review
batch: batch-288
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/310
head: a491c3f7a505a1761e5365979f1121f454757a9d
range: 78d01d128b423ac132eb3c0be0a796c7dfb59d9a..a491c3f7a505a1761e5365979f1121f454757a9d
result: fix-now
---

# batch-288 review 2

## Verdict

The fix to f1 is correct. `gherkin` now runs `features generate --json` and takes the outcome from the envelope. A refusal is passed on with its reason and names, with the `features: ` prefix removed. A response with no envelope, or one that is not `done`, comes back as `broken`. I checked `adapter_cli_respond._read`/`respond` (plugin/scripts/adapter_cli_respond.py:158-224): an exit of 2 with a reason on stderr becomes `refused` with that reason, and a `Refused` becomes `refused` with its names. `domain_envelope.read` raises `ValueError` on empty stdout, so a crash is caught as `broken`. The fix's own new test file still has two faults: it fails the batch's `tools check` (vulture), and it has no row in the code map.

## Findings

### f3 Important fix now: the new test fails tools check, which passed at the base
- item: i1255
- where: tests/scripts/test_spec_compile_gherkin.py:26
`python3 plugin/scripts/tools check` gives `outcome: failed` at Head and `passed` at the base. Its output says why:
```
== vulture ==
tests/scripts/test_spec_compile_gherkin.py:26: unused variable 'a' (100% confidence)
```
The cause is the stand-in `lambda *a, **k: crash`, added by this fix (9bddd1f6a). Fix: name the arguments so vulture accepts them, for example `lambda *_args, **_kwargs: crash`, or use a small `def` that uses or ignores them the way the repository's other stand-ins do. Then rerun `tools check` and confirm it passes.

### f4 Minor fix now: the new test file has no row in the code map
- item: i1255
- where: docs/reference/code-map.md:259
CLAUDE.md says: "A new concern gets a new Python file and a row there." The code map gives every `tests/scripts/*.py` file a row with its concern (for example `tests/scripts/test_shop_ci.py`, line 599). This fix adds `tests/scripts/test_spec_compile_gherkin.py` but no row for it. Only `scripts/*.py` is checked by a test (tests/scripts/test_revision_done.py:96), so nothing catches the missing row. Fix: add the row in sorted order. It should say that `spec compile --target gherkin` (i1255) takes `features generate`'s outcome from its envelope, a refusal refused and a crash broken.

## Earlier findings
- f1: fixed

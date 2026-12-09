---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-313/review-1
kind: review
batch: batch-313
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/335
head: b604de21c73fd0738e0148646b1f4db0dd86b21e
range: a0576a85342008757cb3f978344e17c6ede9d82b..b604de21c73fd0738e0148646b1f4db0dd86b21e
result: fix-now
---

# batch-313 review 1

## Verdict

The batch builds both items. i1328's r139 is built: `HELD` now takes `ready`, there is a generated scenario, and the readiness handler covers it. i1275's chore makes the program check and evaluate `cmp2`. There is one finding to fix: `tools check` fails at Head and passed at the base.

## Findings

### f1 Important fix now: the new cmp2 test fails ruff (S102), so `tools check` fails at Head and passed at the base
- item: i1275
- where: tests/scripts/test_spec_program_cmp2.py:81
`## Runs` gives `python3 plugin/scripts/tools check --base a0576a85…`. Its outcome is `failed (base: passed)`, and it shows:
```
== ruff ==
tests/scripts/test_spec_program_cmp2.py:81:5: S102 Use of `exec` detected
Found 1 error.
```
`test_a_program_s_source_evaluates_a_comparison_of_two_things_values` runs the program's source with `exec(compile(...))`. No other test under `tests/scripts/` runs program source with `exec`; the only other `exec` is a string passed to a subprocess in test_plugin_installed.py:53. The batch should not end with this check failing.

Fix: run the source the way the other "in a program's source" tests do. Write it to a file in `tmp_path` and load it with `runpy.run_path` or `importlib`, or run it as a subprocess. If running it in process is the point of the test, add a justified `# noqa: S102` on that line. The file is on i1275's chore list, so the fix goes on i1275's branch.

### f2 Minor observation: spec_program.py's code-map row does not mention cmp2
- item: i1275
- where: docs/reference/code-map.md:264
The batch changed `refers` and `orders` in spec_program.py so that they name and order both things of a `cmp2` comparison. Its code-map row still describes the conditions as only "an attribute's value or a comparison of it". The new rows for spec_program_runtime_compare.py and test_spec_program_cmp2.py do cover the behaviour, so this is only a documentation gap: add "or of two things' values (`cmp2`)" to spec_program.py's row.

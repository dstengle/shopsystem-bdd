---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-198/review-1
kind: review
batch: batch-198
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/219
head: 39470326527b070f50fa990bc56453fdb555e917
range: 9aedb7a8da31008e8046fe193af5e63111ef3291..39470326527b070f50fa990bc56453fdb555e917
result: fix-now
---

# batch-198 review 1

## Verdict

The batch builds the lines of b963 and b966 and b956's chore. One finding to fix: the test file b956 adds fails the repository's own check (`tools check`, vulture), which passed at the base.

## Findings

### f1 Important fix now: `tools check` fails on an unused `capsys` in b956's new test
- item: b956
- where: tests/scripts/test_lines_read_once.py:72
The run of `python3 scripts/tools check --base 9aedb7a8da31008e8046fe193af5e63111ef3291` failed at Head and passed at the base. Its ruff and import-linter parts passed. The vulture part gave the failure:

```
== vulture ==
tests/scripts/test_lines_read_once.py:72: unused variable 'capsys' (100% confidence)
```

`test_spec_check_parses_each_line_once(tmp_path, monkeypatch, capsys)` takes the fixture and never reads it. The body only counts `spec_grammar4._parse` calls and asserts the return value. Merged as it is, the check fails on `main`. pytest captures output without the fixture, so nothing depends on it. Fix: drop `capsys` from the parameters, or use it to assert what `spec check --json` printed.

### f2 Minor observation: a release file of two parts, `0.45`, is taken as before 0.45.0
- item: b966
- where: scripts/upgrades/migrate_upgrade.py:224
`no_version` accepts any dotted number (`\d+(\.\d+)*`), so `.shop/plugin-version` may hold `0.45`. `number("0.45")` is `(0, 45)`, which Python orders before `(0, 45, 0)`, so `number(before) < number(RENAMED)` is true and the old command lines are rewritten. I read `number`, `no_version` and `pending` in `scripts/upgrades/migrate_upgrade.py`. `pending` compares the same way, and `upgrade` writes the plugin's own version string, so this needs a file written by hand. Hardening only.

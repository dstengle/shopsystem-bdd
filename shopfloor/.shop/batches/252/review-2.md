---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-252/review-2
kind: review
batch: batch-252
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/274
head: 40930eae6ba3c9471735aa06f489e5a2f46e2425
range: 08070ecedfe813af42af906d03cfc6148db8feaa..40930eae6ba3c9471735aa06f489e5a2f46e2425
result: clean
---

# batch-252 review 2

## Verdict

Commit 763076460 fixes f1. It deletes `migrate_upgrade_notice.notice` and stops `migrate upgrade` calling `print` on it before its first step at plugin/scripts/upgrades/migrate_upgrade.py:238. It also takes out the words in the docstring of `scripts/migrate`, the CHANGELOG entry and the code-map row that described the notice. `offer`, which builds upgrades#r66's text for the session, is left as it was. `migrate_upgrade.py` still imports `migrate_upgrade_notice` and uses it at line 149. In the tree at `Head:`, nothing calls `notice` and no test refers to it. The fix changes no test file. Every run passed, as it did at the base.

## Findings

None.

## Earlier findings
- f1: fixed

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-365/review-2
kind: review
batch: batch-365
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/386
head: c0ec5050582c0408183d4a057e19c5ffe70185c3
range: d034faccfa9568cbf94f79a61f7901a9e768b972..c0ec5050582c0408183d4a057e19c5ffe70185c3
result: clean
---

# batch-365 review 2

## Verdict

The fix closes f1, and I found nothing new.

The agent models now come from the settings of the folder the program runs in. `compiled` passes the base checkout as `home`, and the specification and the contracts still come from the batch's base revision. `compiled` rewrites the program on every run, so a changed `[agents]` table takes effect the next time the command runs. `spec compile --target langgraph` gives no `home` and behaves as before. The merge commit's net change outside `.shop/` matches the fix's, with its changelog entry moved into `CHANGELOG.md`.

The new test compiles with uncommitted `[agents]` settings that differ from the base revision's, so it would fail without the fix. The brief's runs include no pytest run, so I checked the test by reading it only.

## Findings

None.

## Earlier findings
- f1: fixed

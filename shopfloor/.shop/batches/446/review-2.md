---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-446/review-2
kind: review
batch: batch-446
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/479
head: 4be203100ad63056c2b7c4fc2cde6b60b5b35133
range: c2e440188ab0a101742ad015f75979ddc81dd889..4be203100ad63056c2b7c4fc2cde6b60b5b35133
result: clean
---

# batch-446 review 2

## Verdict

The fix for f1 is correct and complete. When `retire` restates a 0.29 id it now returns `None` as the id retired. `cmd_line` passes that on to `added`, so no ` retires ` line is printed and `_enforcing` is skipped. The `--no-line` caller at `backlog_cli.py:173` takes only `[0]`, so the third value in the return leaves it unaffected. The test now checks that the output has no ` retires ` line. The commits that rebuilt the specification change `grammar/rules.md` and then restore it, so it is not in the range's net change. Every run passed at `Head:`.

## Findings

None.

## Earlier findings
- f1: fixed

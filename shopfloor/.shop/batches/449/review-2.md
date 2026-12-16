---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-449/review-2
kind: review
batch: batch-449
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/481
head: 2722aa925c38822ce81d720807cdeab775aebb3c
range: 137e0e0cddcc08f91a3719d509be8ed492279854..2722aa925c38822ce81d720807cdeab775aebb3c
result: clean
---

# batch-449 review 2

## Verdict

The fix builds what f1 asked for. In a context with no command line, the apply now leaves out only the CLI tables of operations the item's model lines add. It still lays the item's other tables (r10, r13) and its withholdings (r11), and a new test covers both cases. No new findings.

## Findings

None.

## Earlier findings
- f1: fixed

---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-490/review-2
kind: review
batch: batch-490
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/535
head: 6ccdd3ae7777f7022efc5197a6e53b65eaadb179
range: 487c58515f77d1366e3740d56e3e674a2db8db29..6ccdd3ae7777f7022efc5197a6e53b65eaadb179
result: clean
---

# batch-490 review 2

## Verdict

The fix builds f1: a blank slot is kept by `read`, refused by `pick` with the elements it accepts, and `null` is documented as left out. No test was removed or weakened. There is one minor observation.

## Findings

### f3 Minor observation: with a bad value and a bad state, the state is named though the value comes first
- item: i1741
- where: shopfloor/plugin/scripts/spec_compose.py:137
The fix moves the `condition state` pick ahead of the refusal of a `condition attribute` or `condition value` beside it. That is right for a good value beside a blank state. When both slots hold nothing they accept, though, the state is now the one named. I read this in the code and did not run it. This form shows it, with `item` having the state `stall`:

```json
{"condition thing": "item", "condition value": "nonsense", "condition state": ""}
```

The refusal names `condition state`. `commands.md` says the refusal names "the first such slot of the line alone", and `SLOTS` puts `condition value` before `condition state`. r3 still holds, because the slot named does hold no element it accepts and its elements are listed, so nothing wrong is returned. A later change could say in `commands.md` that a condition state is checked before a value given beside it.

## Earlier findings
- f1: fixed

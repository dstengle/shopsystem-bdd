---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-257/review-2
kind: review
batch: batch-257
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/279
head: 21110b3e7daccce97b14a38effbedc508c8ee939
range: 72d0abf245a8ed551c01cd3748ad024d28f2d3f8..21110b3e7daccce97b14a38effbedc508c8ee939
result: fix-now
---

# batch-257 review 2

## Verdict

The fix takes both unlisted refusals out of `retire_capability`. The only refusals left are those of drafting r134 and r135, and commands.md now matches the code. The CHANGELOG already listed only those two refusals. One thing was missed: the code map's row for the file still lists the two refusals that were removed.

## Findings

### f4 Minor fix now: the code map still lists the two refusals the fix removed
- item: b101
- where: shopfloor/docs/reference/code-map.md:207
The code map is binding under CLAUDE.md. Its row for `scripts/backlog_retire_capability.py` still says the command is:
```
refused naming the capability when the specification holds none, the requirement when it holds a live one, the capability without a design-decision and the design-decision when the specification holds none
```
After a2e391017, `retire_capability` refuses only when the capability holds a live requirement (r134) or when no design-decision is given (r135). The fix changed the module docstring and commands.md but not this row, so the map now describes two refusals the code no longer has. Fix: on b101, cut the row down to the two refusals, as the docstring now has it.

### f5 Minor observation: a capability that does not exist is now kept as retired
- item: b101
- where: shopfloor/plugin/scripts/backlog_retire_capability.py:48
The line is now `held = model_retired.live(path) if path.is_file() else []`. So `shop work retire capability --capability nosuch --item <item> --design-decision anything` writes `- capability `nosuch` by design-decision/anything` into the item's retirements block without complaint. The same goes for a design-decision slug the specification does not hold. f1 already said this means a misspelled name only fails later, when the batch lays the item. A line in r123's form, plus a scenario, would bring the refusal back as specified behaviour. No line asks for it today.

## Earlier findings
- f1: fixed

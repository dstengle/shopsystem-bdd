---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-471/review-1
kind: review
batch: batch-471
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/511
head: 8d966b2bb3544de1856eca672046cb3ef132e209
range: aa79133bb86573b975d7c20e64510ef542764f37..8d966b2bb3544de1856eca672046cb3ef132e209
result: clean
---

# batch-471 review 1

## Verdict

The batch builds all three lines of i1709. A `batches.finish` refused for a specification violation now carries the fixed `specification violating a rule` reason (r505). The driver routes that reason to the task's repair (r504). `work ready` refuses an item whose new violation names nothing of the item, naming the rule and the violation detail (r175). Every check in the runs passed at Head and at the base. No test was weakened: the domain-model fixture now keeps its CLI contract, which makes `--withhold notes.pin` real rather than loosening an assertion. One minor observation.

## Findings

### f1 Minor observation: readiness_bar re-exports model_elements instead of its readers importing readiness_named
- item: -
- where: plugin/scripts/readiness_bar.py:47
`model_elements` moved to readiness_named, but readiness_bar keeps an unused import of it, silenced with `noqa: F401`, so that spec_apply_check can keep importing it from readiness_bar. I checked spec_apply_check: its lines 75 and 140, which this change does not touch, still read:

```
from readiness_bar import model_elements
```

readiness_bound's module docstring (line 4) still calls it "readiness_bar's `model_elements`". The code map now places `model_elements` in readiness_named. These readers should import it from there, and the re-export should go. The behaviour is unchanged.

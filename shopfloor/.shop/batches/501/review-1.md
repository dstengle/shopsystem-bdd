---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-501/review-1
kind: review
batch: batch-501
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/546
head: 8935f1dd1f9c6b44d064a360da84ccfa9ff2b7b6
range: 5b7eb882b1474204d985ae831d496c5975c6bf4c..8935f1dd1f9c6b44d064a360da84ccfa9ff2b7b6
result: clean
---

# batch-501 review 1

## Verdict

The batch builds both of i1765's lines, r47 and r48. No fix is needed before the merge; there is one minor observation about stale descriptions.

## Findings

### f1 Minor observation: two descriptions still give the earlier scope of the trigger verb and the test context
- item: i1765
- where: -
The module docstring of `plugin/scripts/spec_compose.py` (lines 6 to 8), which the change does not touch, still says the trigger is "an operation's verb and the object its frame takes". Since this batch, `Facts.triggers` also accepts a verb of no operation with nothing after it. The docstrings of `spec_compose_request.py` and `spec_compose_slots.py`, and the code map's row for `spec_compose.py`, were updated for r47 and r48, but this docstring's list of requirements has no r47.

The code map's row for `tests/scenarios/world_composition.py` (line 478) likewise still describes "the smallest context importing the request pack". `build` now also writes and imports a pack of the context's own, `sittings`.

Neither changes behaviour. Fix: name the intransitive verb and r47 in the docstring, and the `sittings` pack in the code map's row.

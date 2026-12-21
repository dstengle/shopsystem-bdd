---
id: review/missingmass.io/shopsystem/interfaces/batch-6/review-1
kind: review
batch: batch-6
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/584
head: 542eaf7f790ed24d6673c9a4732823e18cbb1836
range: fc7a6bee0dee645f14db4d458286a9c7c53e911b..542eaf7f790ed24d6673c9a4732823e18cbb1836
result: clean
---

# batch-6 review 1

## Verdict

The batch builds the lines of both items: I found nothing to fix now, and leave two observations and one drop. The brief's `## Runs` holds no run of the Python tests or of `shop tools size`, so whether the new tests pass is not confirmed here. By their line counts, the Python files the change touches are all under 300 lines.

## Findings

### f1 Minor observation: an object or embed inside an iframe is named without the iframe that holds it
- item: i10
- where: scripts/axe_checker.py:17
The risk was that a frame no checker runs in (r35) is named so that it cannot be found. I read `_put_in` and `findings`. axe-core names a nested iframe by its whole path: the test of a frame in a frame expects `#a #b`. The selector `NOT_ASKED` returns is that of the element in its own document alone, and it goes to `not_run_in` as it is.

Shown by reading, not run: a page with `<iframe id="a" src="/mid">`, where `/mid` holds `<object id="b" type="text/html" data="/bad">`. The finding names the frame `object#b`, with nothing of `#a`. Two iframes that serve the same document would give two identical lines.

The frame is still reported as uncertain, so nothing passes silently. Fix: put the selectors of the parent frames' elements before the element's own.

### f2 Minor observation: a flow step's assertion is loosened for every scenario that uses it
- item: i11
- where: tests/scenarios/flows_steps.py:81
The step "the flow has the step" asserted that the flow's steps were exactly the one named. It now asserts only that the first step has that name.

The scenario of r33 needs more than one step, so the change has a reason. The older scenarios that share the step no longer check that the flow has no other step. No scenario reads wrongly today. Fix: assert that the name is among the steps, and keep the exact check where the scenario adds no step.

### f3 Minor drop: a space is missing after an equals sign
- item: i10
- where: tests/scenarios/channels_world.py:71
The change turned `out = [` into `out =[`, which leaves the lines that continue the list one column out of line. Nothing behaves differently.

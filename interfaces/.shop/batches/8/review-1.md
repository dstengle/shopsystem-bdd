---
id: review/missingmass.io/shopsystem/interfaces/batch-8/review-1
kind: review
batch: batch-8
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/587
head: 352ec67d80af21b31e9b6b7b9fa190bb956b3c0b
range: eaa76404fea2e60927555c30196325e42a35eb07..352ec67d80af21b31e9b6b7b9fa190bb956b3c0b
result: fix-now
---

# batch-8 review 1

## Verdict

The batch builds i17, i6 and i15's named case (an object or embed in an iframe). One finding to fix: under r47, an iframe held by a frame that no checker runs in is not reported at all. The change is within the size limit, and the Python files I counted (the tests, and `axe_checker.py`) are under 300 lines. The three runs passed. `## Runs` holds no run of the Python tests, so whether they pass is not confirmed here.

## Findings

### f1 Important fix now: an iframe inside a frame the checker cannot run in gives no finding
- item: i15
- where: interfaces/scripts/axe_checker.py:69
r47 asks for an uncertain finding naming the path of any frame that is in another frame and that no accessibility checker runs in. The risk I checked was a nested frame that is itself an iframe, held by a frame axe-core gets no answer from.

`_put_in` decides by the frame's own element alone. For an `iframe` or `frame` it puts axe-core in and returns None, trusting axe-core's `frame-tested` to report a frame that gave no answer. But axe-core works from the page downwards. It never asks an `object` or `embed`, and a sandboxed iframe does not answer, so an iframe held by one of these is never reached and `frame-tested` does not name it either.

Reproduction, from reading the code and not run:

```
/     <object id="a" type="text/html" data="/mid"></object>
/mid  <iframe id="b" src="/bad"></iframe>
```

The only finding is `object#a`. Nothing names `object#a #b`, though no rule was run in it. The same happens with `<iframe id="a" sandbox src="/mid">` as the holder: `#a` is named and `#a #b` is not.

The new test `test_a_frame_is_named_by_its_path_in_a_frame_the_checker_cannot_run_in_too` expects a nested `object` to be named under both of these holders, so the result now depends on the kind of the inner element. No test has an iframe as the inner frame there.

Fix: also report the path of each frame that has an ancestor no checker runs in, whether that ancestor is not asked or is named by `frame-tested`, and give each path once. Add the two cases above to the tests.

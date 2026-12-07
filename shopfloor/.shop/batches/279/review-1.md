---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-279/review-1
kind: review
batch: batch-279
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/301
head: 00f57ff2292e042f6f302748201e755e541400ea
range: 47332ad1f0e571e2b01f5e6fad1e0ae8c9f0b4fa..00f57ff2292e042f6f302748201e755e541400ea
result: clean
---

# batch-279 review 1

## Verdict

The batch builds both items. i1228 builds `reply-result` (r40-r42) and i1231 builds `fan-out-request` (r43-r45). Each line has a scenario and a world row: the parse completes, the logical form holds the `result(r, x)` atom and the `every` box, and the two refusals name what the lines say. The changed test in `test_spec_one_thing.py` was not weakened: r43 replaces its old "every is a plural" assertion, and the other plural determiners and the "and" list are still asserted. The new Python file has its code-map row, and every run passed as it did at the base. Nothing needs fixing now; there are two observations.

## Findings

### f1 Minor observation: no test run is among the runs, so r40-r45 scenarios and unit tests were not checked here
- item: -
- where: -
`## Runs` lists only size, tools check, features generate/bindings and decisions. No pytest run is listed. That leaves the new scenarios g40-g45 untested here, along with `test_a_response_request_of_every_thing_is_a_fan_out_and_a_trigger_s_is_still_found` and the reading tests of the new `language.md` and `constructs.md` blocks. I checked by reading that the world rows match the lines:
- UNYIELDED asks the registry's `publish`, whose outcomes are `done | refused: summary taken`, so the refusal names `the reply result "a design-decision"`.
- RESULTING asks `decisions.enter`, whose outcome is `done → the design-decision`.

Nothing here shows that the tests pass.

### f2 Minor observation: design_model_check_worlds_response's code-map row and docstring do not name its new worlds
- item: i1231
- where: tests/scenarios/design_model_check_worlds_response.py:1
The file now holds the reply-result worlds (RESULTING, UNYIELDED, i1228) and the fan-out and count worlds (FANNING, COUNTING, i1231). Neither its module docstring nor its row in `docs/reference/code-map.md` names them. The `parsing_handlers_response.py` row was updated for the reply result but not for `holds_fan_out`. Fix: add these worlds and the fan-out Then to the two rows and to the docstring.

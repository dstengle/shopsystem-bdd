---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-298/review-2
kind: review
batch: batch-298
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/320
head: 44d18a32176ed32d534bff1efede7a15c3e620e0
range: 6223f413a9552a5012a83470d9c8989477227f33..44d18a32176ed32d534bff1efede7a15c3e620e0
result: clean
---

# batch-298 review 2

## Verdict

The fix is right. The langgraph target reads `--Mermaid-format` again, as it did before this batch, and only the gherkin target refuses an option it does not read, which is what graphs#r46 and graphs#r47 ask for. The CHANGELOG entry no longer mentions langgraph. The new test fails if `unread()` refuses the langgraph case. All runs pass, at the base too. There are no new findings that need fixing.

## Findings

### f4 Minor observation: the langgraph regression test sits in the gherkin compile test file and asserts only by not raising
- item: i1261
- where: tests/scripts/test_spec_compile_gherkin.py:50
The test `test_the_langgraph_target_takes_the_Mermaid_format_as_before` checks the langgraph target, but it lives in the gherkin target's test file. It shows that langgraph takes the option only because `unread()` returns without raising `shop_refused.Refused` (plugin/scripts/spec_graph_render.py:149-157). It has no explicit assertion. The check is correct, but a reader looking for the langgraph target's tests will not find it there. This does not hold the merge.

## Earlier findings
- f1: fixed

---
id: review/missingmass.io/shopsystem/interfaces/batch-12/review-1
kind: review
batch: batch-12
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/609
head: 98d546946fb566d76b5f17e80b8f75ff6d19a411
range: d610f89af5e916bb79f61c1ab5ff67affebc0576..98d546946fb566d76b5f17e80b8f75ff6d19a411
result: clean
---

# batch-12 review 1

## Verdict

The batch builds i24. The `[[waivers]]` table of `region` on the page `item` is gone from `rules/web.toml`, and nothing else changed. shopfloor's i1859 is `delivered` and its batch-553 `merged` in this tree. The registry reader takes a file with no `waivers` table. There is nothing to fix before the merge, and one observation.

## Findings

### f1 Minor observation: the docstring of test_web_rules.py still says a rule is waived on the item's page
- item: i24
- where: -
The risk I checked was text or code that still relies on the removed waiver. The module docstring of `tests/scripts/test_web_rules.py` (lines 3-4) says of the page of an item:

```
The page of an item of such a shop is served beside it, and holds each but the one waived on
it.
```

After this change no rule is waived on that page, so the sentence is out of date. No assertion depends on it: `test_the_work_page_has_no_waiver` looks only at the page `work`, and `test_each_waiver_is_of_a_rule_and_a_page_there_are` loops over whatever waivers there are, now none. The chore allows only `rules/web.toml` to be touched, so the batch could not mend it. Fix, in a later chore on that test file: say that the item's page holds each standing rule too.

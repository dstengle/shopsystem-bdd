---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-353/review-1
kind: review
batch: batch-353
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/374
head: fde8cbbd092dc8eaf158025d1c92d2abbeab9965
range: 501fad9914fd155fe8462d2206a0679c1bf79bac..fde8cbbd092dc8eaf158025d1c92d2abbeab9965
result: clean
---

# batch-353 review 1

## Verdict

The batch builds both items. b193's code-map row names `TIME_FIXTURE` and `context(..., fixture=)`, and only `docs/reference/code-map.md` changed for it. For b295, `spec_lf_compare.py` now takes the article from `spec_rgl_ops.article`, so the refusal says "the status of an item". The new scenario checks that through the parsing r55 handlers, and every run passed. Nothing needs fixing now. Two observations follow.

## Findings

### f1 Minor observation: the same "of a %s" mistake is still in other refusals of an attribute
- item: b295
- where: plugin/scripts/spec_lf_ordered.py:48
The item's title covers any refusal's noun phrase. Parsing r55 covers only the `value-compare` case, and only that case was fixed. These notes still put "a" before the kind's word whatever it is:
```
spec_lf_ordered.py:48  "the %s of a %s has no value order: ... nothing is ordered by it"
spec_lf_order.py:81    "%s is no value of the %s of a %s, which is %s"
spec_lf_values.py:36   "the list of the %s of a %s names %s twice"
```
Reproduction: parse a line that orders items by status ("... every item by its status ..."), where `status` has no value order. The refusal says "the status of a item". These cases are outside r55's `value-compare` condition, so they do not hold the merge. A follow-up item could cover the ordering and value refusals the same way.

### f2 Minor observation: the Thens of n1, w1 and i1 check only the given line, not the refusal
- item: b295
- where: tests/scenarios/parsing_handlers_article.py:312
The steps "the term t1 has the noun phrase n1", "the noun phrase n1 has the word w1" and "the indefinite article i1 agrees with the word w1" all assert against the scenario's own input line. They would pass whatever `spec parse` printed. Only the n2 Thens read the refusal. They do check that every "the status of <article> <noun>" in the refusal has the article its noun takes, and that "an item" is among them, so r55's observable behaviour is still checked. The three Thens are weak, but nothing is missing.

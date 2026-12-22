---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-547/review-3
kind: review
batch: batch-547
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/599
head: 5a12daaa02fa1a5d869f44c470b25cdf96db161d
range: 24dfddbf0feb8d01819cc34247260887cf9fc629..5a12daaa02fa1a5d869f44c470b25cdf96db161d
result: clean
---

# batch-547 review 3

## Verdict

The fix settles f7: the four endings now build or go to the judging agent as asked, and the cases of f1 keep their routes. There is one minor observation and nothing to fix.

## Findings

### f8 Minor observation: an offer to start the work in other words is still settled as decide
- item: i1871
- where: shopfloor/plugin/scripts/conversation_routes.py:77
The risk I checked was an offer to build whose wording neither `BUILDING` nor `UNTOLD` knows. The `decide` rule still takes it, so the judging agent never sees it. Read against the patterns (I ran nothing), "Yes" gives `decide` to each of these endings:

```
i7 is ready. Shall I just batch it?
Shall I kick off i7?
Shall I run the next batch?
Shall I get i7 started?
```

In the first, `UNTOLD` allows only `now`, `also` or `then` between the offer and `batch`. The others use no `start` or `batch` verb that the patterns read, and `decide` excludes only `a batch` or `a new batch`, not `the next batch`. The fix did not cause this: none of these gave `build` before it either, and f7 did not list them. A possible hardening is to let any adverb stand before `batch`, and to match no rule where an offer has `kick off`, `run`, `open` or `started` beside an item, a slice, an epic or the next batch, so the agent judges it.

## Earlier findings
- f7: fixed

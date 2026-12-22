---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-547/review-2
kind: review
batch: batch-547
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/599
head: 24dfddbf0feb8d01819cc34247260887cf9fc629
range: 47589932b376969bafa9f7cc132d56f2419ef66d..24dfddbf0feb8d01819cc34247260887cf9fc629
result: fix-now
---

# batch-547 review 2

## Verdict

The four earlier findings are fixed. The fix of f1 brings one new wrong route: a go-ahead to an offer to build that says "start them" or "batch i7" is now settled as `decide`.

## Findings

### f7 Important fix now: a go-ahead to "Shall I start them?" or "Shall I batch i7?" is now settled as decide
- item: i1871
- where: shopfloor/plugin/scripts/conversation_routes.py:78
The narrowed `BUILDING` knows only `build ...` and `start` followed by a batch, an item id, or a named slice or epic. The `decide` rule then takes every other offer, unless it says `a batch`. So offers to build in other common words are settled as `decide`. Read against the patterns (I ran nothing), "Yes" or "Go ahead" gives `decide` to each of these endings:

```
i7 and i8 are ready. Shall I start them?
i7 is ready. Shall I start it?
Shall I batch i7 and i8?
Shall I start on i7?
```

Before this fix each of them gave `build`, because `batch` and `start` matched anywhere. The module's own `RULES` still read "start them" and "batch i7" from the person as `build`, so the same words give two routes depending on who says them.

The vocabulary and decision 0221 give `build` to an assent to a proposal that names building. A rule matches here, so the judging agent never sees the message and cannot correct it. Once the build node exists, the person's go-ahead would start nothing.

Fix: let an offer to `batch` or `start` the things `WORK` names, `them` included, count as building. Where an offer's `start` or `batch` has an object the rules cannot tell, such as `it` or `on i7`, match no rule, so the agent judges it. Keep the four cases of f1 as they are, and add the endings above to the tests.

## Earlier findings
- f1: fixed
- f2: fixed
- f3: fixed
- f4: fixed

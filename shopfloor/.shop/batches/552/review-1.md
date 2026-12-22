---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-552/review-1
kind: review
batch: batch-552
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/604
head: 107d3188e398d4f4b01c156ab2b50df6a5434e51
range: 67ec3fbb3baa530bcd66728f8413b190ec96d892..107d3188e398d4f4b01c156ab2b50df6a5434e51
result: fix-now
---

# batch-552 review 1

## Verdict

The batch builds eight of its nine lines; aggregates#r16 is not met for an operation that accepts the linked element but not the element read, one finding to fix.

## Findings

### f1 Important fix now: a query that accepts only the linked element gives no `part` requirement
- item: i1884
- where: shopfloor/plugin/scripts/spec_derive_reads.py:79
aggregates#r16 names this state: a use case for an operation reads an element, and the element links to a different element that the operation accepts. It does not say that the operation also accepts the element read, and neither do the Givens of its generated scenario (`the use case u1 reads the element e1`, `the operation o1 accepts the element e2`, `the element e1 links to the element e2`).

The code yields `part` only under a further condition the line does not have:

```python
    if words.accepted(ident, case.element):
```

So with the fixture's note, which `carries → tag (many)`, this model is in the line's state and gives no `part`:

```
operation list(tag)  outcomes: returned → every note
use case notes.list: reads note
```

`accepted("notes.list", "note")` is empty, so the loop is skipped. `shop spec derive --use-case notes.list` then returns only the `whole` requirement ("... without a tag"), and nothing says what the request with a tag returns. This was read from the code, not run.

The scenario does not show it, because the handler's world for r16 uses `read(note, tag)`, which accepts both elements. No test in test_spec_derive_reads.py covers an operation that accepts only the linked one.

Fix: yield a `part` requirement for each accepted element the element read links to, whether or not the operation accepts the element read, with words that fit a request that names no such element. Add a case for `list(tag)` to test_spec_derive_reads.py. If no `part` is wanted there, the line is what is wrong: it needs a replacement under a new id that says the operation accepts the element read too.

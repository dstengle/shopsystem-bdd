---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-552/review-2
kind: review
batch: batch-552
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/604
head: 5d437305a225aba018f77d2c9c3515631f9d538b
range: 107d3188e398d4f4b01c156ab2b50df6a5434e51..5d437305a225aba018f77d2c9c3515631f9d538b
result: clean
---

# batch-552 review 2

## Verdict

The fix builds aggregates#r16 for the case f1 names: a query that accepts only the linked element now gives its `part` requirement, with a test for it. No finding holds the merge. There are three observations.

## Findings

### f2 Minor observation: a query that accepts only what is `of` the element read loses the thing it is asked for
- item: i1884
- where: shopfloor/plugin/scripts/spec_derive_reads.py:37
The risk checked was what the new `rel.phrase != "of"` filter does when the element read declares no relation back to the parameter. The fixture's note does declare one (`carries → tag`), so the tests do not show this case.

Take this model, where `note` declares no relation to `memo`:

```
object memo
  relations: of → note (one)
operation read(memo)  outcomes: returned → the note
use case notes.read: reads note
```

Before the fix, `_asked` gave `memo`, and the `whole` requirement returned the note of the memo. Now `_asked` gives None. The `part` loop skips `memo`, because `_relation(words, "note", "memo")` is None. The only requirement left is the `whole` one, which says the note is read "without a memo", and nothing says what the request with a memo returns.

No line is broken: r16 needs the element read to link to the other one, and a search of `spec/modules` found no `of →` relation in this context's own model. This was read from the code, not run. Fix, when wanted: leave the `of` thing out only when the element read itself links to it.

### f3 Minor observation: two elements that link to each other by verbs still give no `part`
- item: i1884
- where: shopfloor/plugin/scripts/spec_derive_reads.py:96
The risk checked was whether r16's state can still give no `part` after the fix. It can, when the only element accepted also has a relation other than `of` to the element read:

```
object note
  relations: carries → tag (many)
object tag
  relations: marks → note (many)
operation read(tag)  outcomes: returned → every note
use case notes.read: reads note
```

`_asked` gives `tag`, so the loop skips it as `asked`, and only the `whole` requirement is given. That requirement does say what the request with a tag returns, so no behaviour goes unsaid, but its basis is `whole` where r16 says `part`. No test covers it. This was read from the code, not run.

### f4 Minor observation: the vocabulary has two entries for `use case`
- item: -
- where: -
`spec/vocabulary/specification.md` has the entry `- **use case** (noun) → object use case.` at line 525 and again at line 701, both under `## Terms`. The two texts differ only near the end, where line 701 adds "its line naming the element it reads". `Words` in `spec_derive_words.py` keeps the first with `setdefault`, so the second is not used there. The range of this review does not change the file, and I did not check whether the batch or its base brought the second entry in. Fix: keep one entry.

## Earlier findings
- f1: fixed

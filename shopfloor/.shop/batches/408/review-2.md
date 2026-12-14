---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-408/review-2
kind: review
batch: batch-408
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/428
head: 2b3b07ea2b0706521072cc6d870afb38a8c7d422
range: 8b69c5cd9fc63cb4810ffed63cbca1639ce7412d..2b3b07ea2b0706521072cc6d870afb38a8c7d422
result: clean
---

# batch-408 review 2

## Verdict

The fix settles f1: a linked element is now said in the frame's own place, and a required one is left out of it. I found nothing wrong in the fix's own change, only two small observations.

The commit that rebuilt the specification took two rules out of `plugin/grammar/rules.md`. The merge after it put them back: both are in the tree at the head, and the range's net change does not touch that file.

## Findings

### f6 Minor observation: the frame is chosen without looking for the linked element's place
- item: i1599
- where: shopfloor/plugin/scripts/spec_derive.py:107
`asks` ranks a verb's frames by whether they have a place for the part, and by whether they have none for `without`. It does not rank them by whether they have a place for `other`. A verb whose short frame comes first therefore gets the "with" wording, even when a later frame has the linked element's own place. This context writes frames in that order, in spec/vocabulary/tracking.md:145:

```
Frame: <actor> suggests <term proposal>. Frame: <actor> suggests <term proposal> for <context request>.
```

A `reference` or `form` requirement over such a verb would say "suggests a term proposal with a context request that ...", not "for a context request that ...". The sentence does not contradict itself, so this is not f1 again. But a hand-written restatement using "for" may have another logical form, and `v_restates_derived` would then miss it.

The new two-frame test puts the two-slot frame first, so it does not show this. I traced it from the code and ran nothing.

Possible fix: add `bool(other and place(f, other))` to the key, and a test case with the two frames in the other order.

### f7 Minor observation: a cardinality requirement over a verb with only a two-slot frame is not shown to read
- item: i1599
- where: shopfloor/tests/scripts/test_spec_derive.py:120
With the single frame `<actor> pins <link> under <tag>`, the test asserts the text "If the person pins a link without a tag, ...". It asserts that only `reference/tag` reads in the grammar. The `board` case does the same, with only `form/board` asserted to read. The next test asserts that `cardinality/tag` reads, but only when the verb also has the short frame `<actor> pins <link>`.

If the sentence does not read without the short frame, `by_form` leaves it out silently. The docstring of `asks` names only the missing verb's object as a case that does not read. The text is right for the basis, and no requirement line says that every derived requirement reads, so this does not hold the merge.

I read the tests and `by_form`, and did not run the parser. Possible fix: assert in the test whether `cardinality/tag` and `cardinality/board` read there, and if they do not, say so in the docstring.

## Earlier findings
- f1: fixed

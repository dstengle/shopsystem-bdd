---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-413/review-1
kind: review
batch: batch-413
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/433
head: d94fb3e99f370a15b5dda6718fde5d8c6678cc64
range: 0ae9fc47105c983191a5ca185bfbe6776b75dd69..d94fb3e99f370a15b5dda6718fde5d8c6678cc64
result: clean
---

# batch-413 review 1

## Verdict

The batch builds r11, r12 and r13 of i1609. No finding holds the merge; one observation.

## Findings

### f1 Minor observation: the added part's own parameter counts as the other element when the part is a kind of it
- item: i1609
- where: shopfloor/plugin/scripts/spec_derive.py:200
The risk: `Words.accepted(op, target)` returns every parameter that is the linked element or a kind of it, and does not leave out the part being added. I read `_added`, `accepted` and `_of_kind`, and ran nothing. Where the part is itself a kind of the element it links to, the operation's parameter for the part is taken for the other element.

Reproduction, from reading the code, with a model such as:

```model
object citation kind of link
  relations: cites → link (one)
aggregate note
  holds: citation; link
use case notes.pin: adds citation
operation pin(citation)
```

`accepted("notes.pin", "link")` is `["citation"]`, so `other` is `citation`. The derived requirements then speak of "a citation with a citation that no note holds" and "a citation without a citation", though the operation has no parameter for a second element. With `pin(citation, article)`, both kinds of link, `taken[0]` is still `citation`, so the article is never named.

By the letter of the vocabulary's `accept` ("a parameter of the element, or of a kind of it") r11 and r12 are still met, and no use case declared today reaches this: the product's use cases add only a product actor and a job. It could matter when the product's aggregate grows (i1605), as the model declares kinds of its parts (need of job, holder and provider of bounded context, core subdomain of subdomain). Fix: where `target != part`, leave `part` out of `taken` before testing it and choosing `other`, with a test of a part that is a kind of what it links to.

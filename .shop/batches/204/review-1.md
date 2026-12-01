---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-204/review-1
kind: review
batch: batch-204
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/225
head: a7ff7fb12ade5e476298c7064a412ecf1d04facb
range: 621a5ea639875807fbde26f2aa7bb912fa42e843..a7ff7fb12ade5e476298c7064a412ecf1d04facb
result: clean
---

# batch-204 review 1

## Verdict

The change builds both requirement lines (reviews#r21 and product#r87) and both chores; nothing needs fixing before merge. I found two minor observations.

## Findings

### f1 Minor observation: a bounded context with an id out of form is refused without naming the id while the product has no id
- item: b978
- where: scripts/product_map.py:63
`identified(product)` runs before `conformed`, so `declare_context` with no product id and `example.org/notes` as the id names only the product file. The new parametrized case in tests/scripts/test_product_map.py asserts this. product#r37 ("If the person declares a bounded context with an id that does not conform to the context id form, then ... name the id") and product#r77 (no subdomain: name the bounded context) have no state on the product's id. In the overlap with r87 they are therefore not met to the letter. The item's notes ask for this order ("refused first"), and declare_actor already behaves this way for r74 and r72, so this is not a wrong build. The fix, if wanted, is a new line or successors to r37 and r77 that give the precedence (`While this product has an id`, as r78 has). Found by reading; I ran nothing.

### f2 Minor observation: the state of r19, r34 and r76 still overlaps r87
- item: b978
- where: spec/capabilities/product.md:276
r19, r34 and r76 say a bounded context declared with an id and a subdomain is kept, and none of them requires the product to have an id. With no product id, r87 refuses the same request. Read by text alone, the lines contradict each other in that state. The item's notes record the overlap with r19 and r34, and the code refused that state before this batch too, under another reason. The fix is successors to those lines conditioned on `While this product has an id`, with the old ids retired, as a separate item. Found by reading spec/capabilities/product.md.

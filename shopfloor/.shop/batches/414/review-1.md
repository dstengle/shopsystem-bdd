---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-414/review-1
kind: review
batch: batch-414
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/434
head: b03e4e9aaeba8a45c98369865e5e6788e958b230
range: 416b2743291ab16552c93dd3c5708cb55a71f7aa..b03e4e9aaeba8a45c98369865e5e6788e958b230
result: clean
---

# batch-414 review 1

## Verdict

The batch builds i1605: the aggregate holds its subdomains and bounded contexts, with a use case for declaring and dropping each. The eight requirements are retired and their derived ones generated. `assign`, `reassign` and `plays` go through `product_use_case` with the same order of refusals, and `product_drop` no longer reaches the store. Nothing needs fixing before the merge; there are two observations. The brief's runs hold no pytest run, so the new scenarios were checked by reading only.

## Findings

### f1 Minor observation: three derived requirements are not true while the product has no id
- item: i1605
- where: spec/adapters/cli.toml:1704
The retired r98, r99 and r101 each opened with "While this product has an id". The derived requirements that replace them have no such condition:

```
product/form/product.declare-subdomain/subdomain-type
product/reference/product.declare-subdomain/job
product/reference/product.declare-context/subdomain
```

Risk checked: `declare_subdomain` and `declare_context` in `plugin/scripts/product_map.py` both call `identified(product)` first. With no product id, that refuses naming the product file only.

Reproduction, by reading: in a repository whose product has no id, `shop spec subdomain x --type central` is refused naming the product file. It does not name the subdomain type, as the derived requirement says it shall. r87 and r88 say what really happens in that state.

The scenarios do not show this, because `held` in `tests/scenarios/product_handlers_map.py` always writes the product id `example.org`.

The item's notes accept the lost condition and keep behaviour as it is, so this does not hold the merge. A later item could let a derived requirement carry the condition, or have the refusal name both.

### f2 Minor observation: the aggregate product keeps its old holds line beside the new one
- item: i1605
- where: spec/modules/specification.md:860
The item gives one `holds:` line for the aggregate. The module now has two, the first wholly repeated by the second:

```
aggregate product
  holds: product actor; job
  holds: product actor; job; subdomain; bounded context
```

Risk checked: `member` in `plugin/scripts/domain_model_aggregates.py` adds only parts not already held, so no fact or derived requirement is doubled. The harm is to a later change: an item that takes a part out by restating the `holds:` line would leave the part held by the old line. The fix is to remove the first line, and to have laying an item's aggregate replace its `holds:` lines as it does an object's relations.

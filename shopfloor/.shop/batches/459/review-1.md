---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-459/review-1
kind: review
batch: batch-459
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/497
head: a54791b0e49356c62c3a85edd4d1fdaa8fddfa43
range: 28fe86e89f22d825eecd8bb5d392ae4454d155c9..a54791b0e49356c62c3a85edd4d1fdaa8fddfa43
result: fix-now
---

# batch-459 review 1

## Verdict

The batch builds all of i1687's lines except one: declaring a slice that already exists and is `marked` keeps it `marked`, but product#r122 says declaring sets the mark to `unmarked`. That is one finding to fix; the rest are observations. Every check in `## Runs` passed, as it did at the base. The deleted tests and handlers are the ones for the retired lines (product r105-r114, pages r54/r60/r63-r71, items r139-r143/r152, epics r42, batches r478-r484). Each changed batches handler now names its new group (g491-g497).

## Findings

### f1 Important fix now: a slice declared again keeps its mark, against product#r122
- item: i1687
- where: plugin/scripts/product_slice.py:34
product#r122 says that when the person declares a slice, the product service shall set the mark of the slice to `unmarked`. The line is unconditional. `declare_slice` does this instead:

```
mark = product.get("slices", {}).get(ident, {}).get("mark") or "unmarked"     # declared again, it keeps its mark
```

So `shop spec slice <id> ...` on a slice that is `marked` leaves it `marked`. In that state the line gets the wrong answer.

This "keep the mark" rule was carried over from product_feature's `declare_feature`, which cited decision 0213 for product features. That decision covers the retired product feature, and no line or decision of this batch gives the rule for slices. The rule is also written into the commands reference ("a slice declared again replaces the one of its id and keeps its mark") and into the code-map row of product_slice.py.

Fix: write `"mark": "unmarked"` on every declare, and correct the docstring, the commands.md entry and the code-map row. If keeping the mark is wanted, it needs a requirement line of its own first, not code.

### f2 Minor observation: the declare refusal of a bounded context outside the product has no requirement line
- item: i1687
- where: plugin/scripts/product_slice.py:31
`declare_slice` refuses a bounded context that the product does not hold, naming `--context`. Only the model's outcome list for `declare slice` (`refused: ... bounded context outside the product`) names this refusal. No line of the batch asks for it: r123 covers only the job outside the product. The refusal is sensible, and the item's own model declares it. A line like r123 for the bounded context would make it checkable.

### f3 Minor observation: dropping a job or a bounded context is refused while a slice refers to it, with no line naming slices
- item: i1687
- where: plugin/scripts/product_drop.py:66
`drop_job` now refuses while a slice is of the job, and `drop_context` (around line 111) refuses while a slice has the bounded context. Neither r92 nor r95 names slices. This matches the module's existing rule that nothing is dropped while something refers to it, as the product-feature refusal did before. It keeps a slice from pointing at a job or context that no longer exists, but these are observable refusals that no line asks for.

### f4 Minor observation: `product_slice.of_job` is never called
- item: i1687
- where: plugin/scripts/product_slice.py:48
I searched `plugin/` and `tests/`: nothing calls `of_job` (the only other `of_job` is an unrelated ASP predicate in model.lp). It is dead code. Remove it, or leave it to the slice-run item that will need it.

### f5 Minor observation: the 13 product features are still in the product file, and item files keep their `feature:` lines
- item: i1687
- where: -
The item's notes say the 13 features declared on 2026-12-16 are dropped from the product file. Yet `.shop/product/product.toml` in the Tree still holds the `[features."..."]` tables, from `see-the-current-batch` on. `product_store` now keeps them as a product detail. Ten backlog files still say `feature:` (for example i1618, i1621, i1624 and b1013). `backlog_items.parse` now ignores that key, and `render` drops it the next time the file is written. No requirement line asks for either clean-up, so nothing is held back. The product file is left with stale data, though, and those item files will lose the line one at a time as they are rewritten.

### f6 Minor observation: the change is over the size limit
- item: i1687
- where: -
`## Size` gives 79 files, +1197 -3183, against a limit of 1000 changed lines. Nearly all of it is i1687, the only item: retiring the product feature from five capabilities (deleted modules, pages and handlers) and the regenerated features and grammar corpus.

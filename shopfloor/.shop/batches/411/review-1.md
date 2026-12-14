---
id: review/missingmass.io/shopsystem/shopsystem-bdd/batch-411/review-1
kind: review
batch: batch-411
pull_request: https://github.com/dstengle/shopsystem-bdd/pull/431
head: d63381137655aa365ec3b64a3bc3b7759a24b6b0
range: ab78986df5d06c534b17e28879dc1c31274c6c33..d63381137655aa365ec3b64a3bc3b7759a24b6b0
result: clean
---

# batch-411 review 1

## Verdict

The batch builds i1545: the aggregate and its four use cases are in the model. The nine requirements are retired, and each has a derived scenario that runs. The self-dependency rule is in `spec/universal.md` as U23, and `product_cli` and `product_drop_cli` change the product only through `product_use_case`. No refusal changed what it names. Nothing to fix before the merge; four observations.

## Findings

### f1 Important observation: the derived actor-form line also applies while the product has no id, where the code names only the product file
- item: i1545
- where: spec/adapters/cli.toml:1666
The retired r103 began "While this product has an id". The derived `product/form/product.declare-actor/product-actor` has no such condition. In a product with no id, it and r74 therefore both hold for an actor out of its form: r74 says to name the product, and the derived line says to name the product actor.

`declare_actor` in `plugin/scripts/product_layer.py` calls `identified(product)` first. That refuses naming only the product file, so the derived line is not met in that state.

Item b987 retired r72 for this same overlap and wrote r103 in its place. Its notes say that two If lines on one trigger both hold. This change brings the overlap back.

The scenario does not show it. `tests/scenarios/product_handlers_unformed.py` writes the product file with the id `example.org` by default, and the scenario no longer has a Given that says so.

Reproduction, read from the code and not run: in a context with no product file, `shop spec actor writer` is refused naming `.shop/product/product.toml` and not `writer`.

This is not a fix now. The item's notes accept the broader sentence for r103, and they also say that what a refusal names stays as it is. The fix belongs to the model or the derivation: a way to say that a form refusal holds only once the product has an id, or that r74 comes first.

### f2 Minor observation: product_drop still reaches the store through model_product, and the new test cannot see it
- item: i1545
- where: tests/scripts/test_product_use_case.py:42
The risk checked was whether the aggregate's modules are free of the store, as decision 0208 and the item's notes ask ("read and write no file and import no store"). `plugin/scripts/product_drop.py` line 12 has `from model_product import name_of`, and `plugin/scripts/model_product.py` line 21 has `import product_store`. Importing the aggregate's drop module therefore still loads the store.

The test reads only each module's own import statements, so it passes. The new code-map row for `product_use_case.py`, which says these modules import no store, is true only of direct imports.

`name_of` is a pure function of one line. Moving it to `product_layer` would remove the dependency. An import-linter contract, or a test that follows imports, would then hold the rule.

### f3 Minor observation: assign, reassign and plays still load and save the product in the command line file
- item: i1545
- where: plugin/scripts/product_use_case.py:1
Decision 0208 sends every request that changes something through a use case. `plugin/scripts/product_assign_cli.py` still calls `product_store.read` and `product_store.kept` itself in all three of its commands (lines 13-14, 20-21 and 27-29).

The item names only `product_cli` and `product_drop_cli`, so this is outside what it asked for. It does leave two paths that write the product file. `product_use_case.change` already has the shape these three commands need, so a follow-up item could move them.

### f4 Minor observation: the new test file has no code-map row
- item: i1545
- where: tests/scripts/test_product_use_case.py:1
`CLAUDE.md` describes the code map as holding each Python file of `plugin/scripts/` and `tests/` with its concern. `docs/reference/code-map.md` gained a row for `product_use_case.py` but none for `tests/scripts/test_product_use_case.py`.

The other `tests/scripts/test_product_*.py` files have no row either, so this follows existing practice. One row would settle it.

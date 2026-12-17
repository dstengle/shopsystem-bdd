"""product_slice's declare_slice (i1687, product r122): a slice declared is set to `unmarked`, a slice declared again
that was marked too."""
import product_slice
import product_store

CONTEXT = "bounded-context/example.org/one"


def _product():
    return {**product_store.empty(), "id": "example.org", "actors": ["the cook"],
            "jobs": {"cook": {"actors": ["the cook"], "statement": "When hungry, the cook wants soup, so they can eat.",
                              "needs": []}},
            "contexts": {CONTEXT: {"addresses": []}}}


def _declared(product):
    return product_slice.declare_slice(product, "make-soup", "cook", "kitchen.cook", CONTEXT)


def test_a_slice_declared_is_unmarked():
    assert _declared(_product())["slices"]["make-soup"]["mark"] == "unmarked"


def test_a_marked_slice_declared_again_is_unmarked():
    marked = product_slice.mark_slice(_declared(_product()), "make-soup", "marked")
    assert _declared(marked)["slices"]["make-soup"]["mark"] == "unmarked"

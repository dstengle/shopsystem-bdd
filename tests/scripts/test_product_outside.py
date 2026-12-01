"""A job outside the product: its unassignment is refused with the reason `job outside the product`, its name compared
(b842, product r90)."""
import product_drop
import product_store
import pytest
from plumbing.shop_refused import Refused

CONTEXT = "bounded-context/example.org/notes"


def _product(jobs):
    return {**product_store.empty(), "id": "example.org", "purpose": "a product",
            "jobs": {j: {"actors": [], "statement": "", "needs": []} for j in jobs},
            "contexts": {CONTEXT: {"addresses": []}}}


def _reason(product, job):
    with pytest.raises(Refused) as refused:
        product_drop.unassign(product, job, CONTEXT)
    assert refused.value.names == ["parameter:job"] and job in str(refused.value)
    return refused.value.reason


@pytest.mark.parametrize("job", ["nojob", "job/example.org/nojob"])
def test_an_unassigned_job_outside_the_product_is_refused_as_such(job):
    assert _reason(_product(["keep-notes"]), job) == "job outside the product"


@pytest.mark.parametrize("held,job", [("keep-notes", "keep-notes"), ("keep-notes", "job/example.org/keep-notes"),
                                      ("job/example.org/keep-notes", "keep-notes")])
def test_a_job_of_the_product_by_its_name_is_not_outside_it(held, job):
    assert _reason(_product([held]), job) == "job not assigned to the bounded context"

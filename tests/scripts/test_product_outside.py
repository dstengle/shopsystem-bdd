"""A job outside the product: unassigned from a bounded context that does not hold it, it is refused with the reason
`job outside the product`, its name compared (product r97); one the bounded context holds is unassigned, an id out of
the job id form among them (b988, r96). Its trace is refused so while no requirement group serves it,
not one an item's group serves (r91)."""
from pathlib import Path

import product_drop
import product_store
import product_trace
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


@pytest.mark.parametrize("job", ["Take_Repair", "undeclared", "job/example.org/undeclared"])
def test_a_job_outside_the_product_that_the_bounded_context_holds_is_unassigned(job):
    product = _product(["keep-notes"])
    product["contexts"][CONTEXT]["jobs"] = ["Take_Repair", "undeclared", "job/example.org/undeclared", "keep-notes"]
    kept = product_drop.unassign(product, job, CONTEXT)
    left = [j for j in product["contexts"][CONTEXT]["jobs"] if j != job]
    assert kept == {**product, "contexts": {CONTEXT: {"addresses": [], "jobs": left}}}


def test_a_bounded_context_is_dropped_once_the_undeclared_jobs_it_holds_are_unassigned():
    product = _product([])
    product["contexts"][CONTEXT]["jobs"] = ["Take_Repair", "undeclared"]
    with pytest.raises(Refused) as refused:
        product_drop.drop_context(product, CONTEXT)
    for name in refused.value.names:
        product = product_drop.unassign(product, name.removeprefix("job:"), CONTEXT)
    assert product_drop.drop_context(product, CONTEXT)["contexts"] == {}


@pytest.fixture
def traced(tmp_path, monkeypatch):
    """(reason, names) of the refused trace of a job no capability's group serves, in a folder holding `product`, the
    open items `items` each serving it."""
    monkeypatch.setattr(product_trace.spec_context, "load", lambda _root: None)
    monkeypatch.setattr(product_trace, "serving", lambda _ctx, job: [])

    def run(product, job, items=()):
        monkeypatch.setattr(product_trace, "holders", lambda _root, j: list(items))
        if product:
            path = Path(tmp_path) / product_store.REL
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(product_store.render(product))
        with pytest.raises(Refused) as refused:
            product_trace.trace(tmp_path, job)
        assert job in str(refused.value)
        return refused.value.reason, refused.value.names
    return run


def test_a_trace_of_an_unserved_job_says_whether_the_product_holds_it(traced):
    product = _product(["keep-notes"])
    assert traced(product, "nojob") == ("job outside the product", ["parameter:job"])
    assert traced(product, "job/example.org/keep-notes")[0] == "job that no requirement group serves"
    assert traced(product, "nojob", ["b1"]) == ("job that no requirement group serves", ["parameter:job", "item:b1"])


def test_a_trace_of_an_unserved_job_with_no_product_file_is_refused_as_outside_the_product(traced):
    assert traced(None, "nojob") == ("job outside the product", ["parameter:job"])

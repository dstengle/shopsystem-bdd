"""product_assign's reassign (b677, product r79-r86): a job moved keeps each bounded context that held it, in order, one
that came back listed again, in the product file's `earlier`; the job declared again keeps it, the job dropped takes it
along and a bounded context it names is dropped as any other; an unassign keeps none; an `earlier` that is no list of
texts is not of the product form; each refusal's reason, in order; and this repository's own CLI contract gives `spec
reassign` the arguments its argparse has."""
import pathlib

import adapter_cli_check
import product_assign
import product_drop
import product_layer
import product_store
import pytest
from plumbing.shop_refused import Refused

ONE, TWO, THREE = ("bounded-context/example.org/%s" % name for name in ("one", "two", "three"))
REPO = pathlib.Path(__file__).resolve().parents[2]
STATEMENT = "When hungry, the cook wants soup, so they can eat."


def _product():
    product = {**product_store.empty(), "id": "example.org", "actors": ["the cook"],
               "jobs": {job: {"actors": ["the cook"], "statement": STATEMENT, "needs": []} for job in ("cook", "wash")},
               "contexts": {ident: {"addresses": []} for ident in (ONE, TWO, THREE)}}
    return product_assign.assign(product_assign.assign(product, "wash", ONE), "cook", ONE)


def _moved(product, *contexts):
    for context in contexts:
        product = product_assign.reassign(product, "cook", context)
    return product


def test_each_holder_is_kept_in_order_and_one_that_came_back_again():
    product = _moved(_product(), TWO, ONE, THREE)
    assert product["jobs"]["cook"]["earlier"] == [ONE, TWO, ONE]
    assert [product["contexts"][c].get("jobs") for c in (ONE, TWO, THREE)] == [["wash"], None, ["cook"]]
    assert "earlier" not in product["jobs"]["wash"]


def test_the_earlier_assignments_read_back_from_the_product_file(tmp_path):
    path = tmp_path / product_store.REL
    path.parent.mkdir(parents=True)
    product = _moved(_product(), TWO, THREE)
    path.write_text(product_store.render(product))
    assert 'earlier = ["%s", "%s"]' % (ONE, TWO) in path.read_text()
    assert product_store.read(tmp_path)["jobs"] == product["jobs"]
    path.write_text(path.read_text().replace('earlier = ["%s", "%s"]' % (ONE, TWO), 'earlier = "%s"' % ONE))
    with pytest.raises(Refused) as refused:
        product_store.read(tmp_path)
    assert refused.value.reason == "product not in the product form"


def test_a_job_declared_again_keeps_them_and_one_dropped_takes_them_along():
    product = _moved(_product(), TWO)
    again = product_layer.declare_job(product, "cook", ["the cook"], STATEMENT, ["wash"])
    assert again["jobs"]["cook"]["earlier"] == [ONE] and again["jobs"]["cook"]["needs"] == ["wash"]
    dropped = product_drop.drop_job(product_drop.unassign(product, "cook", TWO), "cook")
    assert "cook" not in dropped["jobs"]


def test_a_bounded_context_an_earlier_assignment_names_is_dropped_and_an_unassign_keeps_none():
    product = product_drop.unassign(_moved(_product(), TWO), "wash", ONE)
    product = product_drop.drop_context(product, ONE)
    assert ONE not in product["contexts"] and product["jobs"]["cook"]["earlier"] == [ONE]
    product = product_drop.unassign(product, "cook", TWO)
    assert product["jobs"]["cook"]["earlier"] == [ONE]


@pytest.mark.parametrize("job,context,reason", [
    ("bake", "example.org/one", "id not in the context id form"),
    ("bake", "bounded-context/example.org/four", "bounded context outside the product"),
    ("bake", ONE, "job outside the product"), ("cook", ONE, "job assigned already")])
def test_a_reassignment_is_refused_with_its_reason(job, context, reason):
    with pytest.raises(Refused) as refused:
        product_assign.reassign(_product(), job, context)
    assert refused.value.reason == reason


def test_a_job_held_by_none_is_refused_and_one_held_already_names_spec_reassign():
    product = product_drop.unassign(_product(), "cook", ONE)
    with pytest.raises(Refused) as refused:
        product_assign.reassign(product, "cook", TWO)
    assert refused.value.reason == "job not assigned"
    with pytest.raises(Refused) as refused:
        product_assign.assign(_product(), "cook", TWO)
    assert "spec reassign" in str(refused.value)


def test_the_contract_of_this_repository_names_the_arguments_spec_reassign_takes():
    found = [p for p in adapter_cli_check.problems(REPO) if p[1].startswith(("spec reassign", "product.reassign"))]
    assert found == []

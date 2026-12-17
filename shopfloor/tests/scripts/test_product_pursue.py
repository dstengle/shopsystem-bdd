"""product_slice's order_slice and waits_for, and product_pursue's goal run (i1696, product r142-r147): an earlier slice
kept and read back from the product file, one making a ring or of another job refused, a slice waiting while an
earlier slice is open, and a goal run that never runs a slice after one whose run ended open, naming that one."""
import tomllib

import product_pursue
import product_slice
import product_store
import pytest
from plumbing.shop_refused import Refused

CONTEXT = "bounded-context/example.org/one"
STATEMENT = "When hungry, the cook wants soup, so they can eat."


def _product(**slices):
    jobs = {job: {"actors": ["the cook"], "statement": STATEMENT, "needs": []} for job in ("cook", "shop")}
    return {**product_store.empty(), "id": "example.org", "actors": ["the cook"], "jobs": jobs,
            "contexts": {CONTEXT: {"addresses": []}},
            "slices": {s: {"job": job, "use_case": "kitchen.cook", "context": CONTEXT, "mark": "unmarked",
                           "status": "open"} for s, job in slices.items()}}


def test_an_earlier_slice_is_kept_and_read_back():
    ordered = product_slice.order_slice(_product(boil="cook", serve="cook"), "serve", "boil")
    assert tomllib.loads(product_store.render(ordered))["slices"]["serve"]["after"] == ["boil"]


def test_an_earlier_slice_that_comes_after_the_slice_is_refused():
    ordered = product_slice.order_slice(_product(boil="cook", serve="cook"), "serve", "boil")
    with pytest.raises(Refused) as refused:
        product_slice.order_slice(ordered, "boil", "serve")
    assert refused.value.names == ["parameter:earlier slice"]


def test_an_earlier_slice_of_another_job_is_refused():
    with pytest.raises(Refused, match="of the job shop"):
        product_slice.order_slice(_product(boil="shop", serve="cook"), "serve", "boil")


def test_a_slice_waits_for_its_open_earlier_slice_only():
    ordered = product_slice.order_slice(_product(boil="cook", serve="cook"), "serve", "boil")
    assert product_slice.waits_for(ordered, "serve") == ["boil"]
    assert product_slice.waits_for(ordered, "serve", closed={"boil"}) == []


def test_a_goal_run_never_runs_a_slice_after_one_that_ended_open(tmp_path, monkeypatch):
    product = product_slice.order_slice(_product(boil="cook", serve="cook", wash="cook"), "serve", "boil")
    monkeypatch.setattr(product_store, "read", lambda root: product)
    monkeypatch.setattr(product_pursue, "change", lambda *given: None)     # the mode kept: no repository here
    ran = []

    def run(root, ident):
        ran.append(ident)
        if ident == "boil":
            raise Refused("{names}: countered", reason="transaction countered", names=["slice:boil"])
        return ident

    with pytest.raises(Refused) as refused:
        product_pursue.pursue(tmp_path, "cook", run=run, said=lambda _: None)
    assert sorted(ran) == ["boil", "wash"] and refused.value.names == ["slice:boil"]

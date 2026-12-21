"""The first surface kept, shopfloor's work page: it passes against shopfloor's own domain model, and one fault of each
kind planted in it is found."""
import dataclasses
import pathlib

import pytest
import surface_check
import surface_file
from shop_models import ShopModels

ROOT = pathlib.Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def surface():
    return surface_file.read(ROOT, "work-page")


@pytest.fixture(scope="module")
def model(surface):
    return ShopModels(ROOT).read(surface.context)


def planted(surface, kind, **change):
    """The surface with its state of the kind changed, or taken out when nothing is given."""
    states = [dataclasses.replace(s, **change) if s.kind == kind else s for s in surface.states
              if change or s.kind != kind]
    return dataclasses.replace(surface, states=tuple(states))


def test_the_work_page_passes(surface, model):
    assert surface_check.faults(surface, model) == []


@pytest.mark.parametrize("kind, change, fault", [
    ("filled", {"shows": ("bach",)}, "the object `bach` is not in the domain model of `shopfloor`"),
    ("filled", {"shows": ("batch.colour",)}, "the attribute `batch.colour` is not in the domain model of `shopfloor`"),
    ("empty", {"offers": ("pages.shut",)}, "the operation `pages.shut` is not in the domain model of `shopfloor`"),
    ("empty", {}, "the surface state `empty` is not said"),
    ("refused", {}, "the operation `pages.open` can be refused and no surface state `refused` concerns it"),
    ("refused", {"reason": ""}, "the surface state `refused` of the operation `pages.open` is said not to apply with no"),
])
def test_a_planted_fault_is_found(surface, model, kind, change, fault):
    found = surface_check.faults(planted(surface, kind, **change), model)
    assert len(found) == 1 and found[0].startswith(fault), found


def test_an_absent_operation_only_concerned_is_no_fault(surface, model):
    """No requirement line makes a fault of it: only an operation offered is held to the model."""
    refused = surface_file.State("refused", (), (), "pages.shut")
    assert "pages.shut" not in model.operations
    assert surface_check.faults(dataclasses.replace(surface, states=(*surface.states, refused)), model) == []


def test_a_filled_state_left_out_is_found(surface, model):
    assert surface_check.faults(planted(surface, "filled"), model) == ["the surface state `filled` is not said"]

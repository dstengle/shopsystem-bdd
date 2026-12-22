"""The program's modules and the tests' shared world, importable by every test, and the domain models of this shop's own
contexts, each read once a run."""
import functools
import pathlib
import sys

import pytest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "scripts"), str(HERE / "scenarios")]


@pytest.fixture(scope="session")
def real_model():
    """`real_model(context)`: the domain model of a context of this shop, as the shop program reads it; the program
    takes many seconds over a real one, so each is read once for every test of the run."""
    from shop_models import ShopModels
    return functools.cache(ShopModels(HERE.parent).read)

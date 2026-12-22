"""features/specification-reading.feature, generated from spec/capabilities/specification-reading.md: every scenario, bound by world_four's `bind`. Its steps are re-keyed for the CLI adapter by requested.py; their handlers are specification_reading_handlers'. An id still in the capability's `unbuilt:` runs as an expected failure."""
from pytest_bdd import scenarios

from .conftest import ROOT
from .world_four import bind

bind(globals(), ROOT)

scenarios("specification-reading.feature")

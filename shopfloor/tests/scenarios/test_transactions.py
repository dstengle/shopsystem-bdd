"""features/transactions.feature, generated from spec/capabilities/transactions.md: every scenario, bound by world_four's `bind` (the chains of the capability each scenario's group moved from first). Its steps are re-keyed for the CLI adapter by requested.py; their handlers are transactions_handlers' (the port asked in the test's process, its operations unexposed). An id still in the capability's `unbuilt:` runs as an expected failure."""
from pytest_bdd import scenarios

from .conftest import ROOT
from .world_four import bind

bind(globals(), ROOT)

scenarios("transactions.feature")

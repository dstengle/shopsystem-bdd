"""features/context-runs.feature, generated from spec/capabilities/context-runs.md: every scenario, bound by world_four's `bind`. Its steps are re-keyed for the CLI adapter by requested.py; their handlers are context_runs_handlers' (the run asked in the test's process over stand-in ports, its operations unexposed). An id still in the capability's `unbuilt:` runs as an expected failure."""
from pytest_bdd import scenarios

from .conftest import ROOT
from .world_four import bind

bind(globals(), ROOT)

scenarios("context-runs.feature")

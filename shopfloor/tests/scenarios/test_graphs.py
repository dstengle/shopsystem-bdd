"""features/graphs.feature, generated from spec/capabilities/graphs.md: every scenario, bound by work_queue_world's
`bind_all`. Its steps are re-keyed for the CLI adapter by requested.py; their handlers are graphs_handlers'. An id
still in the capability's `unbuilt:` runs as an expected failure."""
from pytest_bdd import scenarios

from .conftest import ROOT
from .work_queue_world import bind_all

bind_all(globals(), ROOT)

scenarios("graphs.feature")

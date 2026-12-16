"""features/work-structure.feature, generated from spec/capabilities/work-structure.md: every scenario, bound by work_queue_world's `bind_all`. Its handlers are work_structure_handlers.py's. An id still in the capability's `unbuilt:` runs as an expected failure."""
from pytest_bdd import scenarios

from .conftest import ROOT
from .work_queue_world import bind_all

bind_all(globals(), ROOT)

scenarios("work-structure.feature")

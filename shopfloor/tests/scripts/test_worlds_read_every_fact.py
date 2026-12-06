"""A scenario whose world leaves one of its Givens unread fails (b880): design_model_check_worlds.build matches a row
by the facts it needs, and a fact of the scenario that row neither needs, reads besides, nor every world holds fails
the scenario through scenario_unread, naming its node id and the unread fact, in place of passing on a broader
row."""
import importlib.util
import sys
from types import SimpleNamespace

import plugin_found
import pytest
from plumbing import layout

SCENARIOS = layout.located(plugin_found.CONTEXT).scenarios
sys.path.insert(0, str(SCENARIOS))
BASE = "no thing violate rule"     # the base world's fact: its row builds nothing
STRAY = "item holds stray fact"     # a fact no row reads


def worlds():
    name = "shop_design_model_check_worlds"
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, SCENARIOS / "design_model_check_worlds.py")
        sys.modules[name] = module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return sys.modules[name]


def step(*facts):
    node = SimpleNamespace(nodeid="tests/scenarios/test_x.py::test_stray")
    return SimpleNamespace(context={"facts": list(facts)}, request=SimpleNamespace(node=node))


def test_a_fact_its_world_does_not_read_fails_the_scenario_naming_it():
    with pytest.raises(AssertionError) as failed:
        worlds().build(step(BASE, STRAY))
    message = str(failed.value)
    assert "test_x.py::test_stray" in message
    assert STRAY in message
    assert "no test world reads" in message


def test_a_fact_its_world_reads_builds_the_world():
    worlds().build(step(BASE))


def test_every_row_is_a_needed_facts_builder_aliases_and_what_it_reads_besides():
    for row in worlds().TABLE:
        assert len(row) in (3, 4), row
        assert isinstance(row[0], tuple) and callable(row[1]) and isinstance(row[2], dict), row
        assert len(row) == 3 or isinstance(row[3], tuple), row

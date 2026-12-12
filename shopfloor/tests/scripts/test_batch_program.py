"""batch_program (batches r405-r409, i1470): what an ended program's run is read as, its errors; the response of a batch
the program has nothing to do on, and of one where LangGraph is missing. graph_library: LangGraph looked for by its own
graph module, and the version the plugin pins, the one the LangGraph adapter's provider contract is kept at."""
import json
import sys
import types

import batch_plan
import batch_program
import graph_library
import pytest
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused


def ended(stdout, stderr="", returncode=0):
    return types.SimpleNamespace(stdout=stdout, stderr=stderr, returncode=returncode)


@pytest.mark.parametrize("stdout", ["", "a line", "[]", '{"outcome": null}'])
def test_a_program_that_prints_no_outcome_is_broken_with_what_it_said_last(stdout):
    final = batch_program.read(ended(stdout, "Traceback\nImportError: no graph\n", 1))
    assert final["outcome"] == "broken"
    assert batch_program.errors(final) == [{"reason": batch_program.ENDLESS, "names": ["ImportError: no graph"]}]


def test_a_killed_program_is_broken_naming_its_exit():
    assert batch_program.read(ended("", "", -9))["errors"][0]["names"] == ["exit -9"]


def test_a_refused_run_s_errors_are_its_own_else_its_exit_node_s():
    own = {"outcome": "refused", "errors": [{"reason": "r", "names": ["a"], "message": "r: a"}]}
    assert batch_program.errors(batch_program.read(ended(json.dumps(own)))) == [{"reason": "r", "names": ["a"]}]
    ends = {"outcome": "refused", "reason": "r", "names": ["task:t1"]}
    exited = {"outcome": "refused", "reason": "r", "exits": ["n2"],
              "runs": [{"id": "n1", "ends": None}, {"id": "n2", "ends": ends}]}
    assert batch_program.errors(exited) == [{"reason": "r", "names": ["task:t1"]}]
    assert batch_program.errors({"outcome": "done", "reason": None}) == []


@pytest.fixture
def batch(monkeypatch):
    """A batch whose status a test sets, and no program compiled: a compile fails the test."""
    held = batch_plan.Batch("batch-1", "batch/x/batch-1", "building", "main", "0" * 40, "batch-1", None)
    monkeypatch.setattr(batch_plan, "find", lambda _root, _name: held)
    monkeypatch.setattr(batch_program, "compiled", lambda *_: pytest.fail("compiled"))
    return held


@pytest.mark.parametrize("status", ["awaiting-merge", "merged", "abandoned"])
def test_a_batch_the_program_has_nothing_to_do_on_runs_none(batch, monkeypatch, status):
    monkeypatch.setattr(graph_library, "installed", lambda: True)
    batch.status = status
    assert batch_program.driven(".", "batch-1") is None


def test_a_missing_library_refuses_every_batch_but_one_awaiting_its_merge(batch, monkeypatch):
    monkeypatch.setattr(graph_library, "installed", lambda: False)
    for status in ("building", "in-review", "abandoned"):
        batch.status = status
        with pytest.raises(Refused) as refused:
            batch_program.driven(".", "batch-1")
        assert refused.value.names == list(graph_library.NAMES)
    batch.status = "awaiting-merge"
    assert batch_program.driven(".", "batch-1") is None


def test_a_package_that_only_shares_langgraph_s_name_is_not_it(tmp_path, monkeypatch):
    """LangGraph's checkpoints and prebuilt agents put modules under `langgraph` with no graph of their own."""
    (tmp_path / "langgraph" / "checkpoint").mkdir(parents=True)
    monkeypatch.setattr(sys, "path", [str(tmp_path)])
    for name in [n for n in sys.modules if n.split(".")[0] == "langgraph"]:
        monkeypatch.delitem(sys.modules, name)
    assert not graph_library.installed()


def test_the_pinned_version_is_the_provider_contract_s():
    held = list((layout.located(plugin_home.PLACE).adapters / graph_library.NAME).glob(
        "provider/**/%s/*/contract.toml" % graph_library.NAME))
    assert [p.parent.name for p in held] == [graph_library.VERSION]

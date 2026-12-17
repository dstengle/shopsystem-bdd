"""product_check (product r136-r141, i1697): a slice checked end to end through its entry use case. The context folder of
the shop whose index gives the bounded context found, none else; the scenarios of the ids the delivered transaction's
resolution names run there, each item serving the transaction for its own ids, refused naming the first item whose
scenarios fail, the slice alone where ids no item serves fail or the run could not run."""
import types

import backlog_items
import product_check
import pytest
from plumbing import layout, plugin_home, shop_files
from plumbing.shop_refused import Refused

T = {"id": "s1-1", "status": "delivered", "resolution": "context-runs#r1 context-runs#r2 context-runs#r3 at 1.4.0"}


def item(name, lines, serves="s1-1"):
    return types.SimpleNamespace(name=name, serves=serves, sections={"Requirements": lines})


def scenario_runs(failing=(), said="failed"):
    """A run of `shop features test` (decision 0156): `said` where its `-m` names an id in `failing`, else passed."""
    calls = []

    def run(args, **_kw):
        calls.append(args)
        word = said if set(failing) & set(args[-1].split(" or ")) else "passed"
        return types.SimpleNamespace(returncode=1 if word == "broken" else 0, stdout="", stderr="outcome: %s\n" % word)
    return run, calls


@pytest.fixture
def served(monkeypatch):
    monkeypatch.setattr(product_check, "entry_folder", lambda root, ident: plugin_home.PLACE)
    monkeypatch.setattr(backlog_items, "items", lambda root: [
        item("i1", "### context-runs\n\n- [r1] When ...\n- [r9] When ...\n"),
        item("i2", "### context-runs\n\n- [r3] When ...\n"), item("i3", "### context-runs\n\n- [r2] When ...\n", "s9-9")])


@pytest.mark.usefixtures("served")
def test_a_slice_whose_named_scenarios_pass_passes_its_check():
    run, calls = scenario_runs()
    assert product_check.check(plugin_home.PLACE, "s1", T, run) == "s1"
    assert [c[-1] for c in calls] == ["r1", "r3", "r2"]


@pytest.mark.usefixtures("served")
def test_a_check_whose_item_s_scenarios_fail_is_refused_naming_the_item():
    run, _ = scenario_runs(failing=["r3"])
    with pytest.raises(Refused) as why:
        product_check.check(plugin_home.PLACE, "s1", T, run)
    assert why.value.names == ["item:i2", "slice:s1"]


@pytest.mark.usefixtures("served")
def test_a_check_whose_unserved_ids_fail_is_refused_naming_the_slice_alone():
    run, _ = scenario_runs(failing=["r2"])
    with pytest.raises(Refused) as why:
        product_check.check(plugin_home.PLACE, "s1", T, run)
    assert why.value.names == ["slice:s1"]


@pytest.mark.usefixtures("served")
def test_a_check_that_could_not_run_is_refused_naming_the_slice_alone():
    run, _ = scenario_runs(failing=["r1"], said="broken")
    with pytest.raises(Refused) as why:
        product_check.check(plugin_home.PLACE, "s1", T, run)
    assert why.value.names == ["slice:s1"] and "could not run" in str(why.value)


def test_the_folder_is_the_context_folder_whose_index_gives_the_bounded_context(tmp_path):
    index = layout.default(tmp_path).index
    index.parent.mkdir(parents=True)
    index.write_text("---\nid: bounded-context/example.org/notes\n---\n# notes\n")
    assert shop_files.context_path(tmp_path) == "example.org/notes"
    assert product_check.folder(tmp_path, "bounded-context/example.org/notes") == tmp_path
    assert product_check.folder(tmp_path, "bounded-context/example.org/other") is None

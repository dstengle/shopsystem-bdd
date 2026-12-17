"""context_integration (context-runs r29-r39, i1693): the default adapters a context run builds against its upstreams
and integrates with. A port stubbed by the transaction's accepted state; a transaction integrated once each item's
scenarios pass, refused naming the first item whose scenarios fail; a defect report refused naming the item; a remedy
read off the shaper's last line, each new item written serving the transaction the delivered item serves, and a reply
without it failed naming the delivered item."""
import json
import types

import backlog_items
import context_integration
import context_ports
import langgraph_target
import pytest
import transactions_port
from plumbing import plugin_home
from plumbing.shop_refused import Refused

T = {"id": "s1-1"}


def item(name, serves="s1-1", lines="### context-runs\n\n- [r1] When ...\n- [r2] If ...\n"):
    return types.SimpleNamespace(name=name, serves=serves, sections={"Requirements": lines})


def scenario_runs(failing=(), said="failed"):
    """A run of `shop features test` as the command gives it (decision 0156): its outcome `said` (failed, or broken
    with exit 1) where its `-m` names an id in `failing`, passed else, exit 0 but for broken; each call kept."""
    calls = []

    def run(args, **_kw):
        calls.append(args)
        word = said if set(failing) & set(args[-1].split(" or ")) else "passed"
        return types.SimpleNamespace(returncode=1 if word == "broken" else 0, stdout="",
                                     stderr="outcome: %s\n" % word)
    return run, calls


def test_a_port_is_stubbed_by_the_accepted_contract_of_the_transaction(monkeypatch, tmp_path):
    monkeypatch.setattr(transactions_port, "read_state", lambda root, ident: {"id": ident, "status": "accepted"})
    assert context_integration.stub(tmp_path, "s2-1") == {"transaction": "s2-1",
                                                          "contract": {"id": "s2-1", "status": "accepted"}}


@pytest.fixture
def served(monkeypatch):
    monkeypatch.setattr(backlog_items, "items", lambda root: [item("i1"), item("i2", lines="### context-runs\n\n- [r3] "
                                                                                    "When ...\n"), item("i3", "s9-9")])


@pytest.mark.usefixtures("served")
def test_a_transaction_whose_items_scenarios_pass_is_integrated():
    run, calls = scenario_runs()
    assert context_integration.integrate(plugin_home.PLACE, T, run) == T
    assert [c[-1] for c in calls] == ["r1 or r2", "r3"]
    assert calls[0][calls[0].index("-q") + 1].endswith("test_context_runs.py")


@pytest.mark.usefixtures("served")
def test_an_integration_whose_scenarios_fail_is_refused_naming_the_item():
    run, _ = scenario_runs(failing=["r3"])
    with pytest.raises(Refused) as why:
        context_integration.integrate(plugin_home.PLACE, T, run)
    assert why.value.names == ["item:i2", "transaction:s1-1"]


@pytest.mark.usefixtures("served")
def test_an_integration_that_could_not_run_is_refused_naming_the_transaction_alone():
    run, _ = scenario_runs(failing=["r3"], said="broken")
    with pytest.raises(Refused) as why:
        context_integration.integrate(plugin_home.PLACE, T, run)
    assert why.value.names == ["transaction:s1-1"] and "could not run" in str(why.value)


def test_a_defect_report_refused_names_the_item(monkeypatch, tmp_path):
    import measure_defect

    def refusing(root, name, says):
        raise Refused("%s is in no batch" % name)
    monkeypatch.setattr(measure_defect, "record", refusing)
    with pytest.raises(Refused) as why:
        context_integration.report(tmp_path, "i1", "its scenario fails")
    assert why.value.names == ["item:i1"]


def replying(text):
    def run(args, **_kw):
        return types.SimpleNamespace(stdout=json.dumps({"result": text, "is_error": False}), stderr="", returncode=0)
    return run


@pytest.fixture
def remedied(monkeypatch):
    monkeypatch.setattr(langgraph_target, "contract", lambda root: {"nodes": {"shapers.remedy": {"agent": "a"}}})
    found = {"i1": item("i1"), "i9": item("i9", serves=None)}
    monkeypatch.setattr(backlog_items, "find", lambda root, name: found[name])
    committed = []
    monkeypatch.setattr(backlog_items, "commit", lambda *args: committed.append((args[1].name, args[1].serves)))
    return committed


def test_a_remedy_writes_each_new_item_serving_the_transaction(remedied, tmp_path):
    assert context_integration.remedy(tmp_path, "i1", replying("done\nitems: i9\n")) == ["i9"]
    assert remedied == [("i9", "s1-1")]


@pytest.mark.usefixtures("remedied")
def test_a_remedy_without_its_last_line_fails_naming_the_item(tmp_path):
    with pytest.raises(Refused) as why:
        context_integration.remedy(tmp_path, "i1", replying("I could not."))
    assert why.value.names == ["item:i1"] and context_ports.REMEDY in str(why.value)


def test_the_bound_remedy_brief_says_what_the_prompt_asks_for():
    agent = langgraph_target.contract(plugin_home.PLACE)["nodes"]["shapers.remedy"]["agent"]
    brief = (plugin_home.AGENTS / ("%s.md" % agent)).read_text(encoding="utf-8")
    for said in ("A remedy", "Leave the delivered item as it is", "`items: <item>, ...`"):
        assert said in brief, said

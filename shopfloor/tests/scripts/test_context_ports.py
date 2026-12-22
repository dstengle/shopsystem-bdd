"""context_ports (context-runs, i1688): the default adapters of a context run. An agent port's reply read off its last
line, and a run without it, in error or of no bound agent failed naming the transaction; a batch run ending refused
refused naming the batch; the items that serve a transaction and its resolution, their requirement ids at the
repository's newest tag, `unreleased` without one; the upstream use cases a design-decision names, found by its
number, file name, path or id (i1692), each once, and a design-decision that is not there failed naming the
transaction."""
import json
import subprocess
import types

import backlog_items
import batch_graph_run
import context_ports
import langgraph_target
import pytest
from plumbing import layout, plugin_home
from plumbing.shop_refused import Refused

T = {"id": "s1-1", "use_case": "backlog.idea", "asker": "example.org"}
BOUND = {"nodes": {"designers.design": {"agent": "transaction-designer", "permission_mode": "dontAsk",
                                        "allowed_tools": ["Read"]},
                   "shapers.shape": {"agent": "item-shaper"}}}
REQUIREMENTS = "### notes\n\n#### [g1] A note\n- [r1] When ...\n- [r2] If ...\n\n### notes model\n\n- [r9] no line\n"


def replying(text, code=0, error=False, calls=None):
    """A stand-in of subprocess.run in which each agent replies `text`; git, which finds the lock of a write, runs."""
    real = subprocess.run

    def run(args, **kw):
        if args[0] == "git":
            return real(args, **kw)
        if calls is not None:
            calls.append(args)
        return types.SimpleNamespace(stdout=json.dumps({"result": text, "is_error": error}), stderr="", returncode=code)
    return run


@pytest.fixture
def bound(monkeypatch):
    monkeypatch.setattr(langgraph_target, "contract", lambda root: BOUND)


@pytest.mark.usefixtures("bound")
def test_a_designer_reply_gives_the_design_decision_of_its_last_line(tmp_path):
    calls = []
    found = context_ports.dispatched(tmp_path, "designers.design", "s1-1", "design it",
                                     replying("I decided.\ndesign-decision: 0301\n", calls=calls))
    assert found == "0301"
    args = calls[0]
    assert args[args.index("--agent") + 1] == "transaction-designer"
    assert args[args.index("--permission-mode") + 1] == "dontAsk" and "Read" in args


@pytest.mark.usefixtures("bound")
def test_a_shaper_reply_gives_each_item_it_names(tmp_path, monkeypatch):
    monkeypatch.setattr(context_ports.subprocess, "run", replying("done\nitems: i1, i2\n"))
    monkeypatch.setattr(backlog_items, "find", lambda root, name: types.SimpleNamespace(name=name, serves="s1-1"))
    assert context_ports.shape(tmp_path, T, "0301") == ["i1", "i2"]


def test_the_bound_shaper_brief_writes_and_readies_the_items_the_prompt_asks_for():
    agent = langgraph_target.contract(plugin_home.PLACE)["nodes"]["shapers.shape"]["agent"]
    brief = (plugin_home.AGENTS / ("%s.md" % agent)).read_text(encoding="utf-8")
    for said in ("shop work idea", "shop work refine", "shop work shape", "shop work ready", "`items: <item>, ...`"):
        assert said in brief, said
    assert "Touch your own item only" not in brief


@pytest.mark.usefixtures("bound")
def test_a_shaped_item_is_written_serving_the_transaction(tmp_path, monkeypatch):
    held = {"i1": types.SimpleNamespace(name="i1", serves=None), "i2": types.SimpleNamespace(name="i2", serves="s1-1")}
    kept = []
    monkeypatch.setattr(context_ports.subprocess, "run", replying("items: i1, i2"))
    monkeypatch.setattr(backlog_items, "find", lambda root, name: held[name])
    monkeypatch.setattr(backlog_items, "commit", lambda root, item, _message: kept.append((item.name, item.serves)))
    assert context_ports.shape(tmp_path, T, "0301") == ["i1", "i2"]
    assert held["i1"].serves == "s1-1" and kept == [("i1", "s1-1")]


@pytest.mark.usefixtures("bound")
def test_an_item_the_shaper_names_that_is_not_there_fails_naming_the_transaction(tmp_path, monkeypatch):
    monkeypatch.setattr(context_ports.subprocess, "run", replying("items: i9"))
    monkeypatch.setattr(backlog_items, "find", lambda root, name: (_ for _ in ()).throw(Refused("there is no item i9")))
    with pytest.raises(Refused, match="no item i9") as why:
        context_ports.shape(tmp_path, T, "0301")
    assert why.value.names == ["transaction:s1-1"] and why.value.reason == "shapers.shape failed"


@pytest.mark.parametrize("run", [replying("no last line"), replying("design-decision: 0301", code=1),
                                 replying("design-decision: 0301", error=True)])
@pytest.mark.usefixtures("bound")
def test_a_reply_without_its_last_line_or_in_error_fails_naming_the_transaction(tmp_path, run):
    with pytest.raises(Refused) as why:
        context_ports.dispatched(tmp_path, "designers.design", "s1-1", "design it", run)
    assert why.value.names == ["transaction:s1-1"] and why.value.reason == "designers.design failed"


def test_an_operation_no_agent_is_bound_to_fails(tmp_path, monkeypatch):
    monkeypatch.setattr(langgraph_target, "contract", lambda root: {"nodes": {}})
    with pytest.raises(Refused, match="no plugin agent"):
        context_ports.dispatched(tmp_path, "shapers.shape", "s1-1", "shape it", replying("items: i1"))


def test_a_batch_run_ending_refused_is_refused_naming_the_batch(tmp_path, monkeypatch):
    ended = types.SimpleNamespace(outcome="refused", errors=[{"reason": "batch abandoned", "names": []}])
    monkeypatch.setattr(batch_graph_run, "driven", lambda root, name: ended)
    with pytest.raises(Refused, match="batch abandoned") as why:
        context_ports.run_batch(tmp_path, "batch-7")
    assert why.value.names == ["batch:batch-7"]
    monkeypatch.setattr(batch_graph_run, "driven", lambda root, name: types.SimpleNamespace(outcome="done"))
    assert context_ports.run_batch(tmp_path, "batch-7").outcome == "done"


def test_the_items_serving_a_transaction_and_its_resolution(tmp_path, monkeypatch):
    held = [types.SimpleNamespace(name="i1", status="delivered", serves="s1-1", sections={"Requirements": REQUIREMENTS}),
            types.SimpleNamespace(name="i2", status="ready", serves="s2-1", sections={})]
    monkeypatch.setattr(backlog_items, "items", lambda root: held)
    assert context_ports.serving(tmp_path, "s1-1") == [{"name": "i1", "status": "delivered"}]
    assert context_ports.resolution(tmp_path, "s1-1") == "notes#r1 notes#r2 at unreleased"


def test_the_upstream_use_cases_are_found_in_the_design_decision(tmp_path):
    folder = layout.located(tmp_path).decisions
    folder.mkdir(parents=True)
    (folder / "0301-notes-are-kept.md").write_text(
        "# 0301. Notes are kept\n\nIt needs upstream use case `store.keep` of `store` and upstream use case `auth.check`"
        " of `auth`, and upstream use case `store.keep` of `store` once more.\n", encoding="utf-8")
    (folder / "0302-nothing-upstream.md").write_text("# 0302. Nothing upstream\n", encoding="utf-8")
    wanted = [{"use_case": "store.keep", "context": "store"}, {"use_case": "auth.check", "context": "auth"}]
    path = layout.located(tmp_path).relative(folder / "0301-notes-are-kept.md")
    for decision in ("0301", "0301-notes-are-kept.md", path, "design-decision/example.org/notes-are-kept"):
        assert context_ports.find(tmp_path, T, decision) == wanted, decision
    assert context_ports.find(tmp_path, T, "302") == []
    with pytest.raises(Refused, match="no design-decision 0399") as why:
        context_ports.find(tmp_path, T, "0399")
    assert why.value.names == ["transaction:s1-1"]

"""The SessionStart names scenarios' handlers (b1130), run against today's hook: conversation_handlers' `names_hook`
writes an item with the status its Givens gave it (shaped when none), and the negated Then of an item
(conversation_handlers_counter's `names_not_printed`) finds it by its names-table row, so a delivered item the hook
names fails the Then, and a shaped one passes the positive Then (`names_printed`)."""
import pathlib
import sys
from types import SimpleNamespace

import plugin_found
import pytest
from plumbing import layout

SCENARIOS = layout.located(plugin_found.CONTEXT).scenarios
sys.path.insert(0, str(SCENARIOS.parent))
sys.path.insert(0, str(SCENARIOS))
import shop_run
import vocab
from plumbing import plugin_home

GIVEN_DELIVERED = "the status of the item i1 is `delivered`"
NOT_NOTIFIED = "`work` does not notify the session s1 of the item i1"
PRINTS = "`work` prints the item i1"


def module(file):
    """The handler module of tests/scenarios/<file>, loaded as the scenarios load it."""
    vocab.load_handlers(SCENARIOS)
    return next(m for m in list(sys.modules.values()) if getattr(m, "__file__", None)
                and pathlib.Path(m.__file__).resolve() == (SCENARIOS / file).resolve())


def scenario(tmp_path, request, monkeypatch, texts):
    """A step factory over one scenario's context and repository, whose steps are `texts`."""
    handlers = module("conversation_handlers.py")
    monkeypatch.setattr(handlers.W, "scenario_texts", lambda step: texts)
    repo, context = tmp_path / "repo", {}
    repo.mkdir()

    def run(script, *args, **kwargs):
        return shop_run.run(plugin_home.SCRIPTS / script, *args, cwd=repo, **kwargs)

    def step(text, **fields):
        base = {"template": None, "kind": None, "term": "`work`", "attribute": None, "text": text, "subject": "",
                "nps": [], "names": [], "values": [], "context": context, "repo": repo, "run": run,
                "request": SimpleNamespace(getfixturevalue=request.getfixturevalue, node=None)}
        base.update(fields)
        return SimpleNamespace(**base)
    return handlers, step


def started(handlers, step, given=None):
    """The Givens of the item i1 (an item; `given`, a status line, when there is one), then the session's start."""
    backlog = module("backlog_handlers.py")
    backlog.given_item(step("an item i1", template="GivenK", kind="item", term="item", names=["i1"]))
    if given:
        backlog.given_item_is(step(given, template="GivenK_A", term="item", attribute="status", names=["i1"],
                                   values=["`delivered`"], nps=["the status of the item i1"]))
    handlers.names_hook(step("the session s1 starts"))


def test_a_delivered_item_the_hook_names_fails_the_negated_then(tmp_path, request, monkeypatch):
    handlers, step = scenario(tmp_path, request, monkeypatch, [GIVEN_DELIVERED, NOT_NOTIFIED])
    started(handlers, step, GIVEN_DELIVERED)
    # the hook names no delivered item since b1121 (items r80): `work names`, which names every item, stands for one
    # that does
    step("").context["result"] = step("").run("shop", "work", "names")
    assert "| b1 | Fix the parser | delivered |" in step("").context["result"].stdout
    counter = module("conversation_handlers_counter.py")
    with pytest.raises(AssertionError):
        counter.names_not_printed(step(NOT_NOTIFIED, names=["i1"], nps=["the item i1"]))


def test_a_shaped_item_the_hook_names_passes_the_then(tmp_path, request, monkeypatch):
    handlers, step = scenario(tmp_path, request, monkeypatch, [PRINTS])
    started(handlers, step)
    assert "| b1 | Fix the parser | shaped |" in step("").context["result"].stdout
    assert handlers.names_printed(step(PRINTS, names=["i1"], nps=["the item i1"])) is None
